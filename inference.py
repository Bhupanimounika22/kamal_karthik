import torch
import torch.nn.functional as F
from torchvision import transforms
from PIL import Image
import numpy as np
import os
from model import CCTVDeblurModel

class CCTVDeblurInference:
    """
    Inference class for CCTV image deblurring.
    Processes single images to remove motion blur.
    """
    
    def __init__(self, model_path=None, device=None):
        """
        Initialize the inference class.
        
        Args:
            model_path (str): Path to the trained model checkpoint
            device (str): Device to run inference on ('cuda' or 'cpu')
        """
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.model = CCTVDeblurModel().to(self.device)
        
        # Load model if path provided
        if model_path and os.path.exists(model_path):
            self.load_model(model_path)
        else:
            print("Warning: No model loaded. Using random weights.")
        
        # Image preprocessing transforms
        self.transform = transforms.Compose([
            transforms.ToTensor(),
        ])
        
        # Image postprocessing transforms
        self.inverse_transform = transforms.Compose([
            transforms.ToPILImage(),
        ])
        
        self.model.eval()
    
    def load_model(self, model_path):
        """Load a trained model from checkpoint."""
        try:
            checkpoint = torch.load(model_path, map_location=self.device)
            
            # Handle different checkpoint formats
            if 'model_state_dict' in checkpoint:
                self.model.load_state_dict(checkpoint['model_state_dict'])
            else:
                self.model.load_state_dict(checkpoint)
            
            print(f"Model loaded successfully from {model_path}")
        except Exception as e:
            print(f"Error loading model: {e}")
            print("Using random weights instead.")
    
    def preprocess_image(self, image):
        """
        Preprocess input image for inference.
        
        Args:
            image: PIL Image or numpy array
            
        Returns:
            torch.Tensor: Preprocessed image tensor
        """
        if isinstance(image, np.ndarray):
            image = Image.fromarray(image)
        
        # Convert to RGB if needed
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Apply transforms
        tensor = self.transform(image)
        
        # Add batch dimension
        tensor = tensor.unsqueeze(0)
        
        return tensor.to(self.device)
    
    def postprocess_image(self, tensor):
        """
        Postprocess output tensor to PIL Image.
        
        Args:
            tensor: Output tensor from model
            
        Returns:
            PIL.Image: Processed image
        """
        # Remove batch dimension and move to CPU
        tensor = tensor.squeeze(0).cpu()
        
        # Clamp values to [0, 1]
        tensor = torch.clamp(tensor, 0, 1)
        
        # Convert to PIL Image
        image = self.inverse_transform(tensor)
        
        return image
    
    def deblur_image(self, input_image, output_path=None):
        """
        Remove blur from a single image.
        
        Args:
            input_image: PIL Image, numpy array, or file path
            output_path (str): Optional path to save the result
            
        Returns:
            PIL.Image: Deblurred image
        """
        # Load image if path provided
        if isinstance(input_image, str):
            input_image = Image.open(input_image)
        
        # Preprocess
        input_tensor = self.preprocess_image(input_image)
        
        # Run inference
        with torch.no_grad():
            output_tensor = self.model(input_tensor)
        
        # Postprocess
        output_image = self.postprocess_image(output_tensor)
        
        # Save if path provided
        if output_path:
            output_image.save(output_path)
            print(f"Deblurred image saved to: {output_path}")
        
        return output_image
    
    def deblur_batch(self, input_images, output_dir=None):
        """
        Process multiple images in batch.
        
        Args:
            input_images: List of PIL Images, numpy arrays, or file paths
            output_dir (str): Optional directory to save results
            
        Returns:
            List[PIL.Image]: List of deblurred images
        """
        results = []
        
        for i, input_image in enumerate(input_images):
            output_path = None
            if output_dir:
                os.makedirs(output_dir, exist_ok=True)
                output_path = os.path.join(output_dir, f"deblurred_{i:04d}.jpg")
            
            result = self.deblur_image(input_image, output_path)
            results.append(result)
        
        return results

def main():
    """Example usage of the inference class."""
    # Initialize inference
    inference = CCTVDeblurInference()
    
    # Example: Process a single image
    input_path = "input_blurred.jpg"  # Replace with your image path
    output_path = "output_deblurred.jpg"
    
    if os.path.exists(input_path):
        result = inference.deblur_image(input_path, output_path)
        print("Image processing completed!")
    else:
        print(f"Input image not found: {input_path}")
        print("Please provide a valid image path.")

if __name__ == "__main__":
    main()
