#!/bin/bash

echo "========================================"
echo "Starting CCTV Image Deblurring System"
echo "========================================"
echo

echo "Activating virtual environment..."
source venv/bin/activate

echo
echo "Starting Flask server..."
echo
echo "The system will be available at:"
echo "  http://localhost:5001"
echo
echo "Press Ctrl+C to stop the server"
echo

python server.py

echo
echo "Server stopped."
