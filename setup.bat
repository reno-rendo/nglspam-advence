@echo off
echo Installing dependencies for NGSPAM...

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH. Please install Python first.
    pause
    exit /b 1
)

REM Install required packages
echo Installing required packages...
pip install -r requirements.txt

if errorlevel 1 (
    echo Failed to install required packages.
    pause
    exit /b 1
)

echo Dependencies installed successfully!
echo.
echo To run NGSPAM, execute: run_ngl.bat
pause