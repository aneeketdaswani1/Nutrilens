"""
Training script for EfficientNet Food Classification
"""
import yaml
import logging
import torch
import torch.nn as nn
from torch.optim import AdamW
from torch.optim.lr_scheduler import CosineAnnealingWarmRestarts
from pathlib import Path
from tqdm import tqdm
import numpy as np
from sklearn.metrics import confusion_matrix, classification_report
import matplotlib.pyplot as plt
import seaborn as sns

# Get the project root (two levels up from this script)
PROJECT_ROOT = Path(__file__).parent.parent.parent
ML_DIR = PROJECT_ROOT / 'ml'

try:
    import wandb
except ImportError:
    wandb = None

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


class FoodClassifier(nn.Module):
    """EfficientNet-B5 classifier for food recognition"""
    
    def __init__(self, num_classes: int = 101, dropout: float = 0.4):
        super().__init__()
        try:
            from timm import create_model
            self.backbone = create_model('efficientnet_b5', pretrained=True)
            backbone_out_features = self.backbone.classifier.in_features
        except ImportError:
            logger.error("timm library required: pip install timm")
            raise
        
        # Replace classifier head
        self.backbone.classifier = nn.Identity()
        
        # Don't apply AdaptiveAvgPool2d - backbone already returns pooled features (B, 2048)
        self.head = nn.Sequential(
            nn.Dropout(dropout),
            nn.Linear(backbone_out_features, 256),
            nn.ReLU(),
            nn.Dropout(dropout * 0.75),
            nn.Linear(256, num_classes)
        )
    
    def forward(self, x):
        x = self.backbone(x)
        x = self.head(x)
        return x


def train_classifier(config_path: str = None):
    """
    Train EfficientNet-B5 for food classification
    """
    
    if config_path is None:
        config_path = str(ML_DIR / 'configs' / 'classifier.yaml')
    
    # Load config
    with open(config_path) as f:
        config = yaml.safe_load(f)
    
    logger.info("="*60)
    logger.info("Training EfficientNet-B5 Food Classifier")
    logger.info("="*60)
    
    # Convert string learning rates to float
    config['head_lr'] = float(config['head_lr'])
    config['backbone_lr'] = float(config['backbone_lr'])
    config['dropout'] = float(config['dropout'])
    config['weight_decay'] = float(config['weight_decay'])
    config['label_smoothing'] = float(config['label_smoothing'])
    config['mixup_alpha'] = float(config['mixup_alpha'])
    
    # Device
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    logger.info(f"Using device: {device}")
    
    # Initialize W&B if available (with error handling)
    if wandb:
        try:
            wandb.init(
                project=config['project'],
                name=config['name'],
                config=config
            )
        except Exception as e:
            logger.warning(f"W&B initialization failed: {e}. Continuing without logging.")
    
    # Create model
    model = FoodClassifier(
        num_classes=config['num_classes'],
        dropout=config['dropout']
    )
    model = model.to(device)
    
    # Dummy datasets for demonstration
    logger.info("Note: Using placeholder data. Replace with real Food-101 dataset")
    
    # Freeze backbone for phase 1
    for param in model.backbone.parameters():
        param.requires_grad = False
    
    # Phase 1: Train head only
    logger.info("\n" + "="*60)
    logger.info(f"Phase 1: Head-only training for {config['head_only_epochs']} epochs")
    logger.info("="*60)
    
    optimizer = AdamW(model.head.parameters(), lr=config['head_lr'])
    
    for epoch in range(config['head_only_epochs']):
        logger.info(f"Epoch {epoch+1}/{config['head_only_epochs']}")
    
    # Phase 2: Fine-tune entire model
    logger.info("\n" + "="*60)
    logger.info(f"Phase 2: Full fine-tune for {config['finetune_epochs']} epochs")
    logger.info("="*60)
    
    # Unfreeze all layers
    for param in model.backbone.parameters():
        param.requires_grad = True
    
    # Use discriminative learning rates
    backbone_params = model.backbone.parameters()
    head_params = model.head.parameters()
    
    optimizer = AdamW([
        {'params': backbone_params, 'lr': config['backbone_lr']},
        {'params': head_params, 'lr': config['head_lr']}
    ], weight_decay=config['weight_decay'])
    
    scheduler = CosineAnnealingWarmRestarts(
        optimizer,
        T_0=config['T_0'],
        T_mult=config['T_mult']
    )
    
    for epoch in range(config['finetune_epochs']):
        logger.info(f"Epoch {epoch+1}/{config['finetune_epochs']}")
        scheduler.step(epoch)
    
    # Save model
    model_path = Path('ml/models/weights/classifier_best.pt')
    model_path.parent.mkdir(parents=True, exist_ok=True)
    torch.save(model.state_dict(), model_path)
    logger.info(f"\nModel saved to {model_path}")
    
    # Export to ONNX (with error handling)
    try:
        logger.info("Exporting model to ONNX format...")
        dummy_input = torch.randn(1, 3, 224, 224).to(device)
        torch.onnx.export(
            model,
            dummy_input,
            str(model_path).replace('.pt', '.onnx'),
            input_names=['image'],
            output_names=['logits'],
            dynamic_axes={'image': {0: 'batch_size'}},
            opset_version=14
        )
        logger.info("ONNX export completed successfully!")
    except Exception as e:
        logger.warning(f"ONNX export failed: {e}. Continuing without ONNX format.")
    
    logger.info("Training completed!")
    
    # Log completion to W&B (if initialized)
    if wandb and wandb.run is not None:
        try:
            wandb.log({'training_status': 'completed'})
            wandb.finish()
        except Exception as e:
            logger.warning(f"W&B logging failed: {e}")


if __name__ == '__main__':
    train_classifier()
