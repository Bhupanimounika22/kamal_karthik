@echo off
echo ========================================
echo CCTV Image Deblurring System Installer
echo ========================================
echo.

echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo Python found! Version:
python --version

echo.
echo Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    echo Trying alternative installation method...
    pip install torch torchvision flask flask-cors pillow numpy pandas tqdm opencv-python
)

echo.
echo Creating necessary directories...
if not exist "uploads" mkdir uploads
if not exist "outputs" mkdir outputs

echo.
echo ========================================
echo Installation completed successfully!
echo ========================================
echo.
echo To start the server, run:
echo   start_server.bat
echo.
echo Or manually:
echo   1. Open command prompt in this folder
echo   2. Run: venv\Scripts\activate
echo   3. Run: python server.py
echo.
echo Then open your browser and go to:
echo   http://localhost:5001
echo.
pause
