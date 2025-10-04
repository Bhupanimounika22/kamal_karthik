# 📹 CCTV Image Deblurring System

A web-based AI system for removing motion blur from CCTV images using deep learning.

## 🚀 Features

- **Real-time Image Processing**: Upload and process CCTV images instantly
- **AI-Powered Deblurring**: CNN-based model for motion blur removal
- **Modern Web Interface**: Responsive design with drag-and-drop upload
- **Cross-Platform**: Works on Windows, macOS, and Linux

## 📋 Requirements

### System Requirements
- **Python**: 3.8 or higher
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 2GB free space
- **GPU**: Optional (CUDA-compatible for faster processing)

### Software Dependencies
- Python 3.8+
- pip (Python package installer)
- Git (optional, for cloning)

## 🛠️ Installation Guide

### Step 1: Install Python

#### Windows:
1. Download Python from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. **IMPORTANT**: Check "Add Python to PATH" during installation
4. Verify installation:
   ```cmd
   python --version
   pip --version
   ```

#### macOS:
```bash
# Using Homebrew (recommended)
brew install python

# Or download from python.org
```

#### Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

### Step 2: Clone or Download Project

#### Option A: Download ZIP
1. Download the project ZIP file
2. Extract to your desired location
3. Open terminal/command prompt in the project folder

#### Option B: Using Git
```bash
git clone <repository-url>
cd cctv-deblur-system
```

### Step 3: Create Virtual Environment

#### Windows:
```cmd
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Verify activation (you should see (venv) in prompt)
```

#### macOS/Linux:
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Verify activation (you should see (venv) in prompt)
```

### Step 4: Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt

# Or install individually
pip install torch torchvision flask flask-cors pillow numpy pandas tqdm opencv-python
```

### Step 5: Verify Installation

```bash
# Test Python imports
python -c "import torch, flask, PIL; print('All packages installed successfully!')"
```

## 🚀 Running the Application

### Step 1: Start the Server

#### Windows:
```cmd
# Make sure virtual environment is activated
venv\Scripts\activate

# Start the server
python server.py
```

#### macOS/Linux:
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Start the server
python server.py
```

### Step 2: Access the Web Interface

1. Open your web browser
2. Navigate to: `http://localhost:5001`
3. You should see the CCTV Image Deblurring System interface

### Step 3: Use the System

1. **Upload Image**: Click or drag-and-drop a blurred CCTV image
2. **Process**: Click "Remove Blur" button
3. **Download**: Download the processed sharp image
4. **Reset**: Click "Process Another" to upload a new image

## 🔧 Troubleshooting

### Common Issues

#### 1. Python not found
```bash
# Windows: Add Python to PATH
# Or use full path
C:\Python39\python.exe server.py

# macOS/Linux: Use python3
python3 server.py
```

#### 2. Package installation fails
```bash
# Upgrade pip first
pip install --upgrade pip

# Install with user flag
pip install --user -r requirements.txt

# Or use conda
conda install pytorch torchvision flask pillow numpy pandas
```

#### 3. Port already in use
```bash
# Change port in server.py
app.run(host='0.0.0.0', port=5002, debug=True)
```

#### 4. CUDA/GPU issues
```bash
# Install CPU-only version
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

#### 5. Permission errors (Linux/macOS)
```bash
# Use sudo for system-wide installation
sudo pip install -r requirements.txt

# Or use virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Performance Optimization

#### For Better Performance:
1. **Use GPU**: Install CUDA-compatible PyTorch
2. **Increase RAM**: More RAM = faster processing
3. **SSD Storage**: Faster image loading/saving

#### For Lower Resource Usage:
1. **Use CPU-only**: Install CPU version of PyTorch
2. **Reduce image size**: Process smaller images
3. **Close other applications**: Free up system resources

## 📁 Project Structure

```
cctv-deblur-system/
├── server.py              # Flask web server
├── model.py               # CNN deblurring model
├── inference.py           # Image processing logic
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/
│   └── index.html        # Web interface
├── uploads/              # Uploaded images (auto-created)
├── outputs/              # Processed images (auto-created)
└── venv/                 # Virtual environment (after setup)
```

## 🌐 API Endpoints

- `GET /` - Main web interface
- `POST /process_image` - Process uploaded image
- `GET /status` - System status
- `GET /model_info` - Model information

## 🔒 Security Notes

- This is a development server, not for production use
- Images are processed locally and not stored permanently
- Use HTTPS in production environments
- Implement proper authentication for production use

## 📞 Support

If you encounter issues:

1. Check the troubleshooting section above
2. Verify all dependencies are installed correctly
3. Check system requirements
4. Review error messages in the terminal

## 🎯 Usage Tips

1. **Image Formats**: Supports JPG, PNG, JPEG
2. **Image Size**: Larger images take longer to process
3. **Quality**: Higher quality images produce better results
4. **Blur Type**: Works best with motion blur from CCTV cameras

## 🔄 Updates

To update the system:

1. Stop the server (Ctrl+C)
2. Update dependencies: `pip install -r requirements.txt --upgrade`
3. Restart the server: `python server.py`

---

**Enjoy using the CCTV Image Deblurring System!** 🎉
