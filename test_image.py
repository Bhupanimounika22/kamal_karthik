from PIL import Image, ImageDraw, ImageFont
import numpy as np

def create_test_image():
    """Create a simple test image with some blur effect."""
    # Create a 400x300 image
    img = Image.new('RGB', (400, 300), color='white')
    draw = ImageDraw.Draw(img)
    
    # Draw some shapes and text
    # Rectangle
    draw.rectangle([50, 50, 150, 100], fill='red', outline='black', width=2)
    
    # Circle
    draw.ellipse([200, 50, 300, 150], fill='blue', outline='black', width=2)
    
    # Text
    try:
        # Try to use a default font
        font = ImageFont.load_default()
    except:
        font = None
    
    draw.text((50, 200), "CCTV Test Image", fill='black', font=font)
    draw.text((50, 220), "This is a test image", fill='gray', font=font)
    
    # Add some noise to simulate blur
    img_array = np.array(img)
    
    # Apply a simple blur effect
    from scipy import ndimage
    try:
        # Apply Gaussian blur
        blurred = ndimage.gaussian_filter(img_array, sigma=1.0)
        img = Image.fromarray(blurred.astype('uint8'))
    except ImportError:
        # If scipy is not available, just return the original
        pass
    
    return img

if __name__ == "__main__":
    test_img = create_test_image()
    test_img.save("test_blurred.jpg")
    print("Test image created: test_blurred.jpg")
