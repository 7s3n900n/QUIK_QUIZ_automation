#!/bin/bash

echo "🚀 STARTING ENVIRONMENT SETUP (Garuda/Arch Linux)"

# --- 1. SYSTEM DEPENDENCIES (Pacman) ---
# We need ffmpeg for video rendering and wget for downloading images.
# We also install standard fonts so the script doesn't default to the ugly one.
echo "📦 Installing system tools (ffmpeg, wget, fonts)..."
sudo pacman -Syu --noconfirm ffmpeg wget ttf-dejavu ttf-liberation gnu-free-fonts

# --- 2. PYTHON VIRTUAL ENVIRONMENT ---
ENV_NAME="python_autolib"

if [ -d "$ENV_NAME" ]; then
    echo "✅ Virtual environment '$ENV_NAME' already exists."
else
    echo "🐍 Creating Python virtual environment..."
    python -m venv $ENV_NAME
fi

# Activate the environment
source $ENV_NAME/bin/activate
echo "✅ Environment activated."

# --- 3. PYTHON PACKAGES ---
echo "⬇️  Installing Python libraries..."

# Upgrade pip first to avoid errors
pip install --upgrade pip

# INSTALL PILLOW & NUMPY
# Standard image handling and math
pip install pillow numpy

# INSTALL MOVIEPY v2.0 (PRE-RELEASE)
# We specifically need v2.0 to support Python 3.13 and avoid the "ANTIALIAS" crash.
# standard 'pip install moviepy' installs v1.0.3 which is broken for you.
pip install "moviepy>=2.0.0.dev2"

# --- 4. PROJECT FOLDERS ---
echo "asd Creating project folders..."
mkdir -p images
mkdir -p render_output

echo ""
echo "🎉 SETUP COMPLETE!"
echo "To start working, run:"
echo "source $ENV_NAME/bin/activate"
