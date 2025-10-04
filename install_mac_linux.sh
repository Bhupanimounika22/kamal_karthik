#!/bin/bash

echo "========================================"
echo "CCTV Image Deblurring System Installer"
echo "========================================"
echo

echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 is not installed"
    echo "Please install Python3 first:"
    echo "  macOS: brew install python3"
    echo "  Ubuntu/Debian: sudo apt install python3 python3-pip python3-venv"
    exit 1
fi

echo "Python3 found! Version:"
python3 --version

echo
echo "Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    exit 1
fi

echo
echo "Activating virtual environment..."
source venv/bin/activate

echo
echo "Upgrading pip..."
python -m pip install --upgrade pip

echo
echo "Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    echo "Trying alternative installation method..."
    pip install torch torchvision flask flask-cors pillow numpy pandas tqdm opencv-python
fi

echo
echo "Creating necessary directories..."
mkdir -p uploads outputs

echo
echo "========================================"
echo "Installation completed successfully!"
echo "========================================"
echo
echo "To start the server, run:"
echo "  ./start_server.sh"
echo
echo "Or manually:"
echo "  1. source venv/bin/activate"
echo "  2. python server.py"
echo
echo "Then open your browser and go to:"
echo "  http://localhost:5001"
echo
