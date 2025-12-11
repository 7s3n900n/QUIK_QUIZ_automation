#!/bin/bash

# Configuration
LIMIT=1000
OUTPUT_DIR="met_1000_images"

mkdir -p "$OUTPUT_DIR"
cd "$OUTPUT_DIR"

echo "🎨 Searching The Met API for Public Domain Paintings..."

# 1. Search for IDs of "Paintings" that are "Public Domain"
# We query for query "paint", medium "Paintings", and flag hasImages=true
SEARCH_URL="https://collectionapi.metmuseum.org/public/collection/v1/search?q=paint&medium=Paintings&hasImages=true&isPublicDomain=true"

# Get the list of IDs using curl and jq
# We slice the array to get only the top $LIMIT IDs
# Note: This step fetches the list quickly
OBJECT_IDS=$(curl -s "$SEARCH_URL" | jq -r ".objectIDs[0:$LIMIT] | .[]")

count=1

echo "✅ Found list of art. Starting download of $LIMIT images..."
echo "--------------------------------------------------------"

# 2. Loop through each ID
for id in $OBJECT_IDS; do
    # Fetch object details
    DETAILS_URL="https://collectionapi.metmuseum.org/public/collection/v1/objects/$id"
    JSON_DATA=$(curl -s "$DETAILS_URL")

    # Extract Title and Image URL
    # We use 'primaryImage' (high res) or 'primaryImageSmall' as backup
    IMG_URL=$(echo "$JSON_DATA" | jq -r '.primaryImage')
    
    # If no high-res image, try small
    if [ "$IMG_URL" == "null" ] || [ -z "$IMG_URL" ]; then
        IMG_URL=$(echo "$JSON_DATA" | jq -r '.primaryImageSmall')
    fi

    # Extract Title for filename
    TITLE=$(echo "$JSON_DATA" | jq -r '.title')
    
    # Skip if URL is still empty
    if [ "$IMG_URL" == "null" ] || [ -z "$IMG_URL" ]; then
        echo "[$count/$LIMIT] ⚠️  No image for ID $id ($TITLE). Skipping."
        continue
    fi

    # 3. Sanitize Filename
    # Replace spaces with underscores, remove weird characters
    SAFE_TITLE=$(echo "$TITLE" | tr ' ' '_' | tr -cd '[:alnum:]_')
    FILENAME="${SAFE_TITLE}.jpg"

    # Check if we already have it
    if [ -f "$FILENAME" ]; then
        echo "[$count/$LIMIT] ⏭️  Exists: $FILENAME"
    else
        # 4. Download
        echo "[$count/$LIMIT] ⬇️  Downloading: $TITLE"
        wget -q -O "$FILENAME" "$IMG_URL"
    fi

    ((count++))
    
    # Be nice to the API (Optional, Met is generous but safe to wait 0.1s)
    sleep 0.1

done

echo "🎉 Done! Check the '$OUTPUT_DIR' folder."
