#!/bin/bash

# GitHub Repository Setup Script
# This script will create the repository and push all code

echo "🚀 AI Code Review Agent - GitHub Setup"
echo "======================================"
echo ""

# Check if we're in the right directory
if [ ! -f "main.py" ]; then
    echo "❌ Error: Please run this script from the ai-code-review-agent directory"
    exit 1
fi

echo "📍 Current directory: $(pwd)"
echo ""

# Repository details
GITHUB_USERNAME="chakrabortydisha841-tech"
REPO_NAME="ai-code-review-agent"
REPO_URL="https://github.com/${GITHUB_USERNAME}/${REPO_NAME}.git"

echo "📦 Repository: ${REPO_URL}"
echo ""

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "🔧 Initializing git repository..."
    git init
    git add .
    git commit -m "Initial commit: AI Code Review Agent System"
fi

# Check if remote exists
if git remote | grep -q "origin"; then
    echo "✅ Remote 'origin' already exists"
else
    echo "🔗 Adding remote origin..."
    git remote add origin ${REPO_URL}
fi

# Ensure we're on main branch
echo "🌿 Ensuring main branch..."
git branch -M main

echo ""
echo "======================================"
echo "⚠️  MANUAL STEP REQUIRED"
echo "======================================"
echo ""
echo "Please follow these steps:"
echo ""
echo "1. Go to: https://github.com/new"
echo ""
echo "2. Create repository with these settings:"
echo "   - Repository name: ai-code-review-agent"
echo "   - Description: Multi-agent AI system for intelligent code review"
echo "   - Public repository"
echo "   - DO NOT initialize with README, .gitignore, or license"
echo ""
echo "3. After creating the repository, run:"
echo "   git push -u origin main"
echo ""
echo "Or if you have GitHub CLI installed:"
echo "   gh repo create ai-code-review-agent --public --source=. --push"
echo ""
echo "======================================"
echo ""

# Try to push automatically
echo "Attempting to push to GitHub..."
echo ""

if git push -u origin main 2>/dev/null; then
    echo ""
    echo "✅ SUCCESS! Repository pushed to GitHub"
    echo "🌐 View at: https://github.com/${GITHUB_USERNAME}/${REPO_NAME}"
    echo ""
else
    echo ""
    echo "⚠️  Push failed - repository may not exist yet or authentication required"
    echo ""
    echo "Please create the repository on GitHub first, then run:"
    echo "  git push -u origin main"
    echo ""
fi

echo "📋 Repository is ready at: $(pwd)"
echo "🎉 All files committed and ready to push!"
