import os
import json
import io
from flask import Flask, request, jsonify, send_from_directory, abort, render_template, send_file
from flask_cors import CORS
from PIL import Image
import torch
from inference import CCTVDeblurInference

# === Configuration ===
MODEL_PATH = "cctv_deblur_model.pth"  # Path to trained model
UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

app = Flask(__name__, template_folder='templates')
CORS(app)

# Initialize inference model
inference_model = None

def initialize_model():
    """Initialize the deblurring model."""
    global inference_model
    try:
        inference_model = CCTVDeblurInference(model_path=MODEL_PATH)
        print("Model initialized successfully")
    except Exception as e:
        print(f"Error initializing model: {e}")
        print("Using model with random weights")

# Create necessary directories
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


@app.route('/process_image', methods=['POST'])
def process_image():
    """Process a single CCTV image to remove blur."""
    if 'image' not in request.files:
        return jsonify({"ok": False, "message": "No image file provided"}), 400
    
    file = request.files['image']
    if file.filename == '':
        return jsonify({"ok": False, "message": "No image selected"}), 400
    
    try:
        # Read and validate image
        image = Image.open(file.stream)
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Process image
        if inference_model is None:
            return jsonify({"ok": False, "message": "Model not initialized"}), 500
        
        # Run deblurring
        deblurred_image = inference_model.deblur_image(image)
        
        # Convert to bytes for response
        img_io = io.BytesIO()
        deblurred_image.save(img_io, format='JPEG', quality=95)
        img_io.seek(0)
        
        return send_file(img_io, mimetype='image/jpeg', as_attachment=False)
        
    except Exception as e:
        return jsonify({"ok": False, "message": f"Error processing image: {str(e)}"}), 500


@app.route('/status', methods=['GET'])
def get_status():
    """Get system status."""
    model_status = "Ready" if inference_model is not None else "Not initialized"
    return jsonify({
        "status": "ready",
        "message": "CCTV deblurring system ready",
        "model_status": model_status
    })


@app.route('/model_info', methods=['GET'])
def get_model_info():
    """Get model information."""
    return jsonify({
        "model_type": "CNN-based Deblurring Network",
        "purpose": "Remove motion blur from CCTV images",
        "input_format": "JPG, PNG, JPEG",
        "output_format": "JPEG",
        "device": "cuda" if torch.cuda.is_available() else "cpu"
    })


@app.route('/', methods=['GET'])
def index():
    """Serve the main dashboard UI."""
    return render_template('index.html')


if __name__ == '__main__':
    # Initialize the model
    initialize_model()
    
    print("CCTV Image Deblurring System")
    print("=" * 40)
    print(f"Model: {'Loaded' if inference_model else 'Not loaded'}")
    print(f"Device: {'cuda' if torch.cuda.is_available() else 'cpu'}")
    print("=" * 40)
    
    app.run(host='0.0.0.0', port=5001, debug=True)
