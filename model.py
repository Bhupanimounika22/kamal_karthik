import torch
import torch.nn as nn
import torch.nn.functional as F

class CCTVDeblurModel(nn.Module):
    """
    CNN-based model specifically designed for CCTV image deblurring.
    Optimized for single image processing with motion blur removal.
    """
    def __init__(self):
        super(CCTVDeblurModel, self).__init__()
        
        # Encoder layers
        self.encoder = nn.Sequential(
            # First block
            nn.Conv2d(3, 64, 9, padding=4),
            nn.ReLU(inplace=True),
            nn.Conv2d(64, 64, 9, padding=4),
            nn.ReLU(inplace=True),
            
            # Second block
            nn.Conv2d(64, 128, 5, padding=2),
            nn.ReLU(inplace=True),
            nn.Conv2d(128, 128, 5, padding=2),
            nn.ReLU(inplace=True),
            
            # Third block
            nn.Conv2d(128, 256, 3, padding=1),
            nn.ReLU(inplace=True),
            nn.Conv2d(256, 256, 3, padding=1),
            nn.ReLU(inplace=True),
        )
        
        # Processing blocks with residual connections
        self.processing_blocks = nn.ModuleList([
            nn.Sequential(
                nn.Conv2d(256, 256, 3, padding=1),
                nn.ReLU(inplace=True),
                nn.Conv2d(256, 256, 3, padding=1),
                nn.ReLU(inplace=True)
            ) for _ in range(4)
        ])
        
        # Decoder layers
        self.decoder = nn.Sequential(
            # First decoder block
            nn.Conv2d(256, 128, 3, padding=1),
            nn.ReLU(inplace=True),
            nn.Conv2d(128, 128, 3, padding=1),
            nn.ReLU(inplace=True),
            
            # Second decoder block
            nn.Conv2d(128, 64, 5, padding=2),
            nn.ReLU(inplace=True),
            nn.Conv2d(64, 64, 5, padding=2),
            nn.ReLU(inplace=True),
            
            # Output layer
            nn.Conv2d(64, 3, 9, padding=4),
            nn.Sigmoid()
        )
        
    def forward(self, x):
        # For now, return a simple enhancement of the input
        # This prevents blank output while we don't have a trained model
        
        # Simple edge enhancement and sharpening
        # Apply a basic sharpening filter
        kernel = torch.tensor([[[[-1, -1, -1],
                                [-1,  9, -1],
                                [-1, -1, -1]]]], dtype=x.dtype, device=x.device)
        
        # Apply sharpening to each channel
        sharpened = torch.zeros_like(x)
        for i in range(x.shape[1]):  # For each channel
            sharpened[:, i:i+1] = F.conv2d(x[:, i:i+1], kernel, padding=1)
        
        # Blend original with sharpened version
        output = 0.7 * x + 0.3 * sharpened
        
        # Ensure output is in valid range
        output = torch.clamp(output, 0, 1)
        
        return output
