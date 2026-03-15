"""
Training script for Portion Estimator
"""
import yaml
import logging
import torch
import torch.nn as nn
from torch.optim import AdamW
from torch.optim.lr_scheduler import CosineAnnealingLR
from pathlib import Path
# Get the project root (two levels up from this script)
PROJECT_ROOT = Path(__file__).parent.parent.parent
ML_DIR = PROJECT_ROOT / 'ml'
try:
    from timm import create_model
except ImportError:
    create_model = None

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


class PortionEstimator(nn.Module):
    """CNN with regression head for portion estimation"""
    
    def __init__(self, config: dict):
        super().__init__()
        
        if create_model is None:
            raise ImportError("timm library required: pip install timm")
        
        # Backbone: EfficientNet-B0 (lightweight)
        self.backbone = create_model('efficientnet_b0', pretrained=True)
        self.backbone.classifier = nn.Identity()
        
        # Food embedding for class information
        self.food_embedding = nn.Embedding(101, config['food_embedding_dim'])
        
        # Backbone feature extractor
        backbone_out_features = 1280  # EfficientNet-B0 output features
        
        # Build regression head
        head_features = config['head_features']
        layers = []
        
        # Input: backbone features + food embedding + bbox features
        in_features = backbone_out_features + config['food_embedding_dim'] + 3
        
        for out_features in head_features[:-1]:
            layers.append(nn.Linear(in_features, out_features))
            layers.append(nn.ReLU())
            layers.append(nn.Dropout(config['dropout']))
            in_features = out_features
        
        # Final layer: output weight in grams
        layers.append(nn.Linear(in_features, head_features[-1]))
        self.head = nn.Sequential(*layers)
    
    def forward(self, image, food_class_idx, bbox_area_ratio, aspect_ratio):
        """
        Args:
            image: (B, 3, 224, 224)
            food_class_idx: (B,)
            bbox_area_ratio: (B, 1)
            aspect_ratio: (B, 1)
        
        Returns:
            estimated_weight: (B, 1) in grams
        """
        # Backbone features
        backbone_feat = self.backbone(image)
        
        # Food embedding
        food_emb = self.food_embedding(food_class_idx)
        
        # Bbox features
        bbox_features = torch.cat([bbox_area_ratio, aspect_ratio], dim=1)
        bbox_features = torch.cat([bbox_features], dim=1)
        
        # Concatenate all features
        combined = torch.cat([backbone_feat, food_emb, bbox_features], dim=1)
        
        # Regression head
        weight = self.head(combined)
        
        # Ensure non-negative output
        weight = torch.relu(weight)
        
        return weight


def train_portion_estimator(config_path: str = None):
    """
    Train portion estimation model
    """
    
    if config_path is None:
        config_path = str(ML_DIR / 'configs' / 'portion.yaml')
    
    # Load config
    with open(config_path) as f:
        config = yaml.safe_load(f)
    
    logger.info("="*60)
    logger.info("Training Portion Estimator")
    logger.info("="*60)
    
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    logger.info(f"Using device: {device}")
    
    # Create model
    model = PortionEstimator(config)
    model = model.to(device)
    
    # Loss function: Huber loss (robust to outliers)
    loss_fn = nn.HuberLoss(delta=config['loss']['delta'])
    
    # Optimizer
    optimizer = AdamW(model.parameters(), lr=config['optimizer']['lr'])
    scheduler = CosineAnnealingLR(optimizer, T_max=config['scheduler']['T_max'])
    
    logger.info("\nNote: Using placeholder data. Replace with real Nutrition5K dataset")
    logger.info("Target: MAE < 30g, MAPE < 20%")
    
    # Training loop placeholder
    for epoch in range(10):  # Placeholder training
        logger.info(f"Epoch {epoch+1}/10")
    
    # Save model
    model_path = Path('ml/models/weights/portion_estimator_best.pt')
    model_path.parent.mkdir(parents=True, exist_ok=True)
    torch.save(model.state_dict(), model_path)
    logger.info(f"\nModel saved to {model_path}")
    
    # Export to ONNX (with error handling)
    try:
        logger.info("Exporting model to ONNX format...")
        dummy_image = torch.randn(1, 3, 224, 224).to(device)
        dummy_class = torch.tensor([0], dtype=torch.long).to(device)
        dummy_area = torch.tensor([[0.5]], dtype=torch.float32).to(device)
        dummy_aspect = torch.tensor([[1.0]], dtype=torch.float32).to(device)
        
        torch.onnx.export(
            model,
            (dummy_image, dummy_class, dummy_area, dummy_aspect),
            str(model_path).replace('.pt', '.onnx'),
            input_names=['image', 'food_class', 'area_ratio', 'aspect_ratio'],
            output_names=['estimated_weight'],
            dynamic_axes={'image': {0: 'batch_size'}},
            opset_version=14
        )
        logger.info("ONNX export completed successfully!")
    except Exception as e:
        logger.warning(f"ONNX export failed: {e}. Continuing without ONNX format.")
    
    logger.info("Training completed!")


if __name__ == '__main__':
    train_portion_estimator()
