"""
Nutrition Mapping: Lookup Table + MLP Ensemble
"""
import yaml
import logging
import json
from pathlib import Path
import torch
import torch.nn as nn
from torch.optim import AdamW
from torch.optim.lr_scheduler import CosineAnnealingLR
# Get the project root (two levels up from this script)
PROJECT_ROOT = Path(__file__).parent.parent.parent
ML_DIR = PROJECT_ROOT / 'ml'
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


class NutritionMapper(nn.Module):
    """MLP for nutrition prediction (correction factor)"""
    
    def __init__(self, config: dict):
        super().__init__()
        
        input_features = config['mlp_model']['input_features']
        hidden_layers = config['mlp_model']['hidden_layers']
        output_features = config['mlp_model']['output_features']
        dropout = config['mlp_model']['dropout']
        
        layers = []
        in_features = input_features
        
        # Hidden layers
        for hidden_features in hidden_layers:
            layers.append(nn.Linear(in_features, hidden_features))
            layers.append(nn.ReLU())
            layers.append(nn.Dropout(dropout))
            in_features = hidden_features
        
        # Output layer: 7 nutrients
        layers.append(nn.Linear(in_features, output_features))
        
        self.mlp = nn.Sequential(*layers)
    
    def forward(self, food_embedding, estimated_grams, image_embedding):
        """
        Args:
            food_embedding: (B, 64) food class embedding
            estimated_grams: (B, 1) estimated weight
            image_embedding: (B, 128) image features from classifier
        
        Returns:
            nutrition: (B, 7) [calories, protein, carbs, fat, fiber, sugar, sodium]
        """
        # Concatenate all features
        combined = torch.cat([food_embedding, estimated_grams, image_embedding], dim=1)
        nutrition = self.mlp(combined)
        
        # Ensure non-negative outputs
        nutrition = torch.relu(nutrition)
        
        return nutrition


def train_nutrition_mapper(config_path: str = None):
    """
    Train nutrition mapping (hybrid approach)
    """
    
    if config_path is None:
        config_path = str(ML_DIR / 'configs' / 'nutrition.yaml')
    
    # Load config
    with open(config_path) as f:
        config = yaml.safe_load(f)
    
    logger.info("="*60)
    logger.info("Training Nutrition Mapper")
    logger.info("="*60)
    
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    logger.info(f"Using device: {device}")
    
    # Approach 1: Load lookup table
    if config['lookup_table']['enabled']:
        logger.info("\nLoading lookup table...")
        nutrition_db_path = config['lookup_table']['source']
        with open(nutrition_db_path) as f:
            lookup_table = json.load(f)
        logger.info(f"Loaded nutrition data for {len(lookup_table)} food items")
    
    # Approach 2: Create and train MLP model
    if config['mlp_model']['enabled']:
        logger.info("\nTraining MLP correction model...")
        
        model = NutritionMapper(config)
        model = model.to(device)
        
        # Loss with per-nutrient weighting
        loss_weights = config['mlp_model']['loss_weights']
        weight_tensor = torch.tensor(list(loss_weights.values()), device=device)
        
        def weighted_mse_loss(pred, target):
            mse = (pred - target) ** 2
            weighted_mse = mse * weight_tensor.view(1, -1)
            return weighted_mse.mean()
        
        # Optimizer
        optimizer = AdamW(model.parameters(), lr=config['optimizer']['lr'])
        scheduler = CosineAnnealingLR(optimizer, T_max=config['scheduler']['T_max'])
        
        logger.info("Note: Using placeholder data. Replace with real Nutrition5K dataset")
        logger.info("Target: Calorie MAPE < 15%, Macro MAPE < 20%")
        
        # Training loop placeholder
        for epoch in range(10):  # Placeholder
            logger.info(f"Epoch {epoch+1}/10")
        
        # Save model
        model_path = Path('ml/models/weights/nutrition_mapper_best.pt')
        model_path.parent.mkdir(parents=True, exist_ok=True)
        torch.save(model.state_dict(), model_path)
        logger.info(f"Model saved to {model_path}")
        
        # Export to ONNX (with error handling)
        try:
            logger.info("Exporting model to ONNX format...")
            dummy_food_emb = torch.randn(1, 64).to(device)
            dummy_grams = torch.tensor([[100.0]]).to(device)
            dummy_image_emb = torch.randn(1, 128).to(device)
            
            torch.onnx.export(
                model,
                (dummy_food_emb, dummy_grams, dummy_image_emb),
                str(model_path).replace('.pt', '.onnx'),
                input_names=['food_embedding', 'estimated_grams', 'image_embedding'],
                output_names=['nutrition'],
                dynamic_axes={'food_embedding': {0: 'batch_size'}},
                opset_version=14
            )
            logger.info("ONNX export completed successfully!")
        except Exception as e:
            logger.warning(f"ONNX export failed: {e}. Continuing without ONNX format.")
    
    logger.info("\n" + "="*60)
    logger.info("Training completed!")
    logger.info("="*60)
    logger.info("\nEnsemble strategy:")
    logger.info("1. Use lookup table as baseline (fast, deterministic)")
    logger.info("2. Use MLP as correction factor (for complex dishes)")
    logger.info("3. Combine with configurable weights")


if __name__ == '__main__':
    train_nutrition_mapper()
