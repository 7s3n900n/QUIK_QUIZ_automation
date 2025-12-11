import sys
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# --- MOVIEPY v2.0 IMPORTS ---
from moviepy import *
from moviepy.video.fx import FadeIn, SlideIn
from moviepy.audio.fx import AudioFadeOut

# --- CONFIGURATION ---
VIDEO_SIZE = (1080, 1920)     # Vertical 9:16
DUR_TRANSITION = 4.0          # Phase 1: Focus time
DUR_PAUSE = 5.0               # Phase 2: Timer time
DUR_REVEAL = 3.0              # Phase 3: Reveal time
PX_START = 150                # Start block size (Giant)
PX_MID = 25                   # Middle block size (Recognizable)
BG_COLOR = (20, 20, 20)       # Dark Grey
TEXT_COLOR = (255, 255, 255)  # White
TIMER_COLOR = (231, 76, 60)   # Red
ANSWER_COLOR = (46, 204, 113) # Green

# --- HELPER FUNCTIONS (PIL) ---
def get_font(size):
    """Loads a font safe for Linux/Arch."""
    fonts = ["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf", "FreeSansBold.ttf", "arial.ttf"]
    for font_name in fonts:
        try:
            return ImageFont.truetype(font_name, size)
        except OSError:
            continue
    return ImageFont.load_default()

def create_text_img(text, fontsize, color, img_size=(1080, 200), bg_transparent=True):
    """Creates a text image using PIL to avoid ImageMagick issues."""
    bg_color = (0,0,0,0) if bg_transparent else BG_COLOR
    img = Image.new('RGBA', img_size, bg_color)
    draw = ImageDraw.Draw(img)
    font = get_font(fontsize)
    
    # Center text
    left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
    text_w, text_h = right - left, bottom - top
    x = (img_size[0] - text_w) // 2
    y = (img_size[1] - text_h) // 2
    
    draw.text((x, y), text, font=font, fill=color)
    return np.array(img)

def resize_image_pil(image_path, width=900):
    """Resizes image cleanly using PIL."""
    img = Image.open(image_path).convert("RGB")
    w_percent = (width / float(img.size[0]))
    h_size = int((float(img.size[1]) * float(w_percent)))
    img_resized = img.resize((width, h_size), Image.LANCZOS)
    return np.array(img_resized)

def create_static_pixelated(image_path, target_px, width=900):
    """Creates a static pixelated frame for the pause phase."""
    img = Image.open(image_path).convert("RGB")
    w_percent = (width / float(img.size[0]))
    h = int((float(img.size[1]) * float(w_percent)))
    img_base = img.resize((width, h), Image.LANCZOS)
    
    small_dims = (max(1, width // target_px), max(1, h // target_px))
    img_small = img_base.resize(small_dims, Image.NEAREST)
    img_final = img_small.resize((width, h), Image.NEAREST)
    return np.array(img_final)

# --- ANIMATION CLASSES ---
class PixelTransition:
    def __init__(self, image_path, duration, start_px, end_px, width=900):
        self.img_pil = Image.open(image_path).convert("RGB")
        self.duration = duration
        self.start_px = start_px
        self.end_px = end_px
        
        w_percent = (width / float(self.img_pil.size[0]))
        self.h = int((float(self.img_pil.size[1]) * float(w_percent)))
        self.w = width
        self.img_base = self.img_pil.resize((self.w, self.h), Image.LANCZOS)

    def make_frame(self, t):
        progress = min(t / self.duration, 1.0)
        current_px = int(self.start_px - ((self.start_px - self.end_px) * progress))
        current_px = max(1, current_px)
        
        small_dims = (max(1, self.w // current_px), max(1, self.h // current_px))
        img_small = self.img_base.resize(small_dims, Image.NEAREST)
        img_final = img_small.resize((self.w, self.h), Image.NEAREST)
        return np.array(img_final)

class CountDownTimer:
    def __init__(self, duration):
        self.duration = duration

    def make_frame(self, t):
        remaining = int(self.duration - t) + 1
        remaining = max(1, remaining)
        text = str(remaining)
        return create_text_img(text, 200, TIMER_COLOR, img_size=(400, 300))

# --- MAIN GENERATOR ---
def generate_quiz_video(image_path, correct_answer, output_filename="quiz_audio.mp4"):
    print(f"🎬 Processing: {correct_answer}")

    # 1. SETUP VISUAL ASSETS
    # Backgrounds
    bg_trans = ColorClip(size=VIDEO_SIZE, color=BG_COLOR).with_duration(DUR_TRANSITION)
    bg_pause = ColorClip(size=VIDEO_SIZE, color=BG_COLOR).with_duration(DUR_PAUSE)
    bg_reveal = ColorClip(size=VIDEO_SIZE, color=BG_COLOR).with_duration(DUR_REVEAL)

    # Phase 1: Intro Text & Pixel Transition
    arr_intro = create_text_img("GUESS THE ART", 80, TEXT_COLOR)
    txt_intro = ImageClip(arr_intro).with_position(('center', 200)).with_duration(DUR_TRANSITION)

    trans_logic = PixelTransition(image_path, DUR_TRANSITION, PX_START, PX_MID)
    clip_trans = VideoClip(trans_logic.make_frame).with_duration(DUR_TRANSITION).with_position("center")

    # Phase 2: "Time's Running Out", Static Pixel, Timer
    arr_header_p2 = create_text_img("TIME'S RUNNING OUT!", 60, TEXT_COLOR, img_size=(1080,150))
    clip_header_p2 = ImageClip(arr_header_p2).with_position(('center', 200)).with_duration(DUR_PAUSE)

    arr_mid_static = create_static_pixelated(image_path, PX_MID)
    clip_pause = ImageClip(arr_mid_static).with_duration(DUR_PAUSE).with_position("center")

    timer_logic = CountDownTimer(DUR_PAUSE)
    clip_timer = VideoClip(timer_logic.make_frame).with_duration(DUR_PAUSE).with_position(('center', 1400))

    # Phase 3: Clear Image & Animated Text
    arr_clear = resize_image_pil(image_path)
    clip_reveal = ImageClip(arr_clear).with_duration(DUR_REVEAL).with_position("center")

    arr_answer = create_text_img(correct_answer, 90, ANSWER_COLOR, img_size=(1080, 300))
    txt_answer = ImageClip(arr_answer).with_duration(DUR_REVEAL).with_position(('center', 1350))
    
    txt_answer_anim = txt_answer.with_effects([
        FadeIn(duration=0.5),
        SlideIn(duration=0.7, side="bottom")
    ])

    # 2. COMPOSITE PHASES
    video_phase1 = CompositeVideoClip([bg_trans, txt_intro, clip_trans]).with_duration(DUR_TRANSITION)
    video_phase2 = CompositeVideoClip([bg_pause, clip_header_p2, clip_pause, clip_timer]).with_duration(DUR_PAUSE)
    video_phase3 = CompositeVideoClip([bg_reveal, clip_reveal, txt_answer_anim]).with_duration(DUR_REVEAL)

    final_video = concatenate_videoclips([video_phase1, video_phase2, video_phase3])

    # 3. AUDIO PROCESSING (Safe Looping)
    audio_tracks = []
    reveal_start_time = DUR_TRANSITION + DUR_PAUSE 

    # Track A: Suspense
    if os.path.exists("suspense.mp3"):
        print("🎵 Adding suspense music...")
        music_suspense = AudioFileClip("suspense.mp3")
        
        # Loop audio if it's shorter than the segment
        if music_suspense.duration < reveal_start_time:
            n_loops = int(reveal_start_time / music_suspense.duration) + 1
            music_suspense = concatenate_audioclips([music_suspense] * n_loops)
        
        music_suspense = music_suspense.subclipped(0, reveal_start_time)
        music_suspense = music_suspense.with_effects([AudioFadeOut(duration=0.5)])
        audio_tracks.append(music_suspense)
    else:
        print("⚠️ 'suspense.mp3' not found. Skipping.")

    # Track B: Reveal SFX
    if os.path.exists("tada.mp3"):
        print("🎵 Adding reveal sound...")
        sfx_reveal = AudioFileClip("tada.mp3")
        sfx_reveal = sfx_reveal.with_start(reveal_start_time)
        audio_tracks.append(sfx_reveal)
    else:
        print("⚠️ 'tada.mp3' not found. Skipping.")

    if audio_tracks:
        final_video.audio = CompositeAudioClip(audio_tracks)

    # 4. EXPORT
    final_video.write_videofile(output_filename, fps=24, threads=4, preset='ultrafast')
    print(f"✅ Video saved to {output_filename}")

if __name__ == "__main__":
    




    if len(sys.argv) < 3:
        print("Usage: python quiz_master_audio.py <image_path> <answer>")
        sys.exit(1)
    
    img = sys.argv[1]
    ans = " ".join(sys.argv[2:])
    
    if not os.path.exists(img):
        print("File not found.")
        sys.exit(1)

    generate_quiz_video(img, ans)
