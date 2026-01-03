#!/bin/bash
# Script to copy profile photo

SOURCE="data/resume/Screenshot 2026-01-03 at 10.24.21 PM.png"
DEST="frontend/public/profile-photo.png"

if [ -f "$SOURCE" ]; then
    cp "$SOURCE" "$DEST"
    echo "✅ Photo copied successfully to $DEST"
    ls -lh "$DEST"
else
    echo "❌ Source file not found: $SOURCE"
    echo "Please check the file path"
fi

