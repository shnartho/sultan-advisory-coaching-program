#!/bin/bash

# Quick push script for sultan-advisory-coaching-program
# Run this after creating the repository on GitHub

echo "🚀 Pushing to GitHub..."
echo ""
echo "Make sure you've created the repository at: https://github.com/new"
echo "Repository name: sultan-advisory-coaching-program"
echo ""

# Check if remote exists
if git remote | grep -q origin; then
    echo "✅ Remote 'origin' found"
else
    echo "❌ Remote 'origin' not found. Setting it up..."
    git remote add origin https://github.com/shnartho/sultan-advisory-coaching-program.git
fi

echo ""
echo "Pushing to GitHub (main branch)..."
git push -u origin main

echo ""
if [ $? -eq 0 ]; then
    echo "✅ Push successful!"
    echo ""
    echo "🎉 Your repository is now live at:"
    echo "   https://github.com/shnartho/sultan-advisory-coaching-program"
    echo ""
    echo "📱 Share this link with students:"
    echo "   https://github.com/shnartho/sultan-advisory-coaching-program"
    echo ""
    echo "🔧 To clone it on another machine:"
    echo "   git clone https://github.com/shnartho/sultan-advisory-coaching-program.git"
else
    echo "❌ Push failed. Check the error above."
    echo ""
    echo "Common issues:"
    echo "1. Repository doesn't exist on GitHub yet"
    echo "   → Create it at https://github.com/new"
    echo ""
    echo "2. Authentication failed"
    echo "   → Use GitHub Personal Access Token"
    echo "   → Go to https://github.com/settings/tokens"
    echo ""
    echo "3. SSH issues"
    echo "   → Use HTTPS instead:"
    echo "   → git remote set-url origin https://github.com/shnartho/sultan-advisory-coaching-program.git"
fi
