#!/bin/bash

# 1. Create a folder to store the finished videos
mkdir -p render_output

# 2. Loop through all JPGs in the images folder
for img in met_1000_images/*.jpg; do
    
    # Check if files actually exist to avoid errors
    [ -e "$img" ] || continue

    # Extract filename (e.g., "Mona Lisa.jpg")
    filename=$(basename "$img")
    
    # Extract answer by removing extension (e.g., "Mona Lisa")
    answer="${filename%.*}"
    
    echo "=========================================="
    echo "🎬 Generating video for: $answer"
    echo "=========================================="

    # 3. Run the Python script
    python last_quiz_v100.py "$img" "$answer"

    # 4. RENAME the output file
    # The python script always saves to "quiz_audio.mp4".
    # We move it to the output folder with a unique name immediately.
    
    # Create a safe filename (replace spaces with underscores)
    safe_name=$(echo "$answer" | tr ' ' '_')
    
    mv "quiz_audio.mp4" "render_output/quiz_${safe_name}.mp4"

done

echo ""
echo "✅ All done! Check the 'render_output' folder."
