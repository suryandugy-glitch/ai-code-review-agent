@echo off
REM GitHub Repository Setup Script for Windows
REM This script will help setup and push to GitHub

echo ========================================
echo AI Code Review Agent - GitHub Setup
echo ========================================
echo.

cd /d "%~dp0"

REM Check if we're in the right directory
if not exist "main.py" (
    echo Error: Please run this script from the ai-code-review-agent directory
    exit /b 1
)

echo Current directory: %CD%
echo.

REM Repository details
set GITHUB_USERNAME=chakrabortydisha841-tech
set REPO_NAME=ai-code-review-agent
set REPO_URL=https://github.com/%GITHUB_USERNAME%/%REPO_NAME%.git

echo Repository: %REPO_URL%
echo.

REM Check if git is initialized
if not exist ".git" (
    echo Initializing git repository...
    git init
    git add .
    git commit -m "Initial commit: AI Code Review Agent System"
)

REM Check if remote exists
git remote | findstr "origin" >nul
if errorlevel 1 (
    echo Adding remote origin...
    git remote add origin %REPO_URL%
) else (
    echo Remote 'origin' already exists
)

REM Ensure we're on main branch
echo Ensuring main branch...
git branch -M main

echo.
echo ========================================
echo NEXT STEPS
echo ========================================
echo.
echo Your code is ready to push to GitHub!
echo.
echo Option 1: Create repo manually
echo   1. Go to: https://github.com/new
echo   2. Repository name: ai-code-review-agent
echo   3. Make it Public
echo   4. Don't initialize with anything
echo   5. Click "Create repository"
echo   6. Then run: git push -u origin main
echo.
echo Option 2: Use GitHub CLI (if installed)
echo   gh repo create ai-code-review-agent --public --source=. --push
echo.
echo ========================================
echo.

pause
