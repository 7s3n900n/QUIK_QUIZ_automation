#!/bin/bash

# 1. Create a directory for the images
mkdir -p images
cd images

echo "🎨 Downloading Masterpieces..."

# 2. Download specific famous paintings (Public Domain / Wikimedia)

# Mona Lisa - Da Vinci
echo "Downloading: Mona Lisa..."
wget -O "Mona Lisa.jpg" -q --show-progress "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ec/Mona_Lisa%2C_by_Leonardo_da_Vinci%2C_from_C2RMF_retouched.jpg/800px-Mona_Lisa%2C_by_Leonardo_da_Vinci%2C_from_C2RMF_retouched.jpg"

# Starry Night - Van Gogh
echo "Downloading: Starry Night..."
wget -O "The Starry Night.jpg" -q --show-progress "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ea/Van_Gogh_-_Starry_Night_-_Google_Art_Project.jpg/1024px-Van_Gogh_-_Starry_Night_-_Google_Art_Project.jpg"

# The Scream - Munch
echo "Downloading: The Scream..."
wget -O "The Scream.jpg" -q --show-progress "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c5/Edvard_Munch%2C_1893%2C_The_Scream%2C_oil%2C_tempera_and_pastel_on_cardboard%2C_91_x_73_cm%2C_National_Gallery_of_Norway.jpg/800px-Edvard_Munch%2C_1893%2C_The_Scream%2C_oil%2C_tempera_and_pastel_on_cardboard%2C_91_x_73_cm%2C_National_Gallery_of_Norway.jpg"

# Girl with a Pearl Earring - Vermeer
echo "Downloading: Girl with a Pearl Earring..."
wget -O "Girl with a Pearl Earring.jpg" -q --show-progress "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0f/1665_Girl_with_a_Pearl_Earring.jpg/800px-1665_Girl_with_a_Pearl_Earring.jpg"

# The Great Wave - Hokusai
echo "Downloading: The Great Wave..."
wget -O "The Great Wave.jpg" -q --show-progress "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0d/Great_Wave_off_Kanagawa2.jpg/1024px-Great_Wave_off_Kanagawa2.jpg"

# American Gothic - Grant Wood
echo "Downloading: American Gothic..."
wget -O "American Gothic.jpg" -q --show-progress "https://upload.wikimedia.org/wikipedia/commons/thumb/c/cc/Grant_Wood_-_American_Gothic_-_Google_Art_Project.jpg/800px-Grant_Wood_-_American_Gothic_-_Google_Art_Project.jpg"

# 3. List the files (The 'ls' part you asked for)
echo ""
echo "✅ Download Complete! Here is your collection:"
echo "---------------------------------------------"
ls -lh
