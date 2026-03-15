"""
Training script for YOLOv8 Food Detection
"""
import yaml
import logging
from pathlib import Path
from ultralytics import YOLO
import os
import numpy as np
from PIL import Image

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

# Get the project root (two levels up from this script)
PROJECT_ROOT = Path(__file__).parent.parent.parent
ML_DIR = PROJECT_ROOT / 'ml'


def create_mock_dataset(dataset_root: Path, num_images: int = 10):
    """Create mock dataset for testing if real data doesn't exist"""
    logger.info(f"Creating mock dataset with {num_images} sample images...")
    
    dataset_root = Path(dataset_root)
    
    # Create directory structure
    for split in ['train', 'val', 'test']:
        images_dir = dataset_root / 'images' / split
        labels_dir = dataset_root / 'labels' / split
        images_dir.mkdir(parents=True, exist_ok=True)
        labels_dir.mkdir(parents=True, exist_ok=True)
        
        # Create dummy images and labels
        for i in range(num_images):
            # Create random image
            img_array = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
            img = Image.fromarray(img_array)
            img.save(images_dir / f'image_{i}.jpg')
            
            # Create dummy YOLO label (class center_x center_y width height)
            # Format: <class_id> <x_center> <y_center> <width> <height> (normalized 0-1)
            label_content = "0 0.5 0.5 0.3 0.4\n"  # Single food_item detection
            with open(labels_dir / f'image_{i}.txt', 'w') as f:
                f.write(label_content)
    
    logger.info(f"Mock dataset created at {dataset_root}")


def create_data_yaml(data_config_path: str):
    """Create data.yaml for YOLO training"""
    data_yaml = {
        'path': str(ML_DIR / 'data' / 'raw' / 'food101'),
        'train': 'images/train',
        'val': 'images/val',
        'test': 'images/test',
        'nc': 1,  # Single food_item class for detection
        'names': ['food_item']
    }
    
    Path(data_config_path).parent.mkdir(parents=True, exist_ok=True)
    with open(data_config_path, 'w') as f:
        yaml.dump(data_yaml, f)
    
    return data_yaml


def train_detector(config_path: str = None):
    """
    Train YOLOv8 medium for food detection
    """
    
    if config_path is None:
        config_path = str(ML_DIR / 'configs' / 'detector.yaml')
    
    # Load config
    with open(config_path) as f:
        config = yaml.safe_load(f)
    
    # Convert numeric values to proper types
    config['epochs'] = int(config['epochs'])
    config['imgsz'] = int(config['imgsz'])
    config['batch'] = int(config['batch'])
    config['patience'] = int(config['patience'])
    config['lr0'] = float(config['lr0'])
    config['mosaic'] = float(config['mosaic'])
    config['mixup'] = float(config['mixup'])
    config['degrees'] = float(config['degrees'])
    config['translate'] = float(config['translate'])
    config['scale'] = float(config['scale'])
    config['fliplr'] = float(config['fliplr'])
    config['hsv_h'] = float(config['hsv_h'])
    config['hsv_s'] = float(config['hsv_s'])
    config['hsv_v'] = float(config['hsv_v'])
    config['conf'] = float(config['conf'])
    config['save_period'] = int(config['save_period'])
    
    logger.info("="*60)
    logger.info("Training YOLOv8 Food Detector")
    logger.info("="*60)
    
    # Create data.yaml
    data_yaml_path = str(ML_DIR / 'configs' / 'food_detection_data.yaml')
    data_yaml = create_data_yaml(data_yaml_path)
    
    # Check if dataset exists, create mock data if it doesn't
    dataset_root = ML_DIR / 'data' / 'raw' / 'food101'
    if not (dataset_root / 'images' / 'val').exists():
        logger.warning(f"Dataset not found at {dataset_root}")
        create_mock_dataset(dataset_root, num_images=10)
    
    # Load YOLOv8 model
    model = YOLO(config['model'])
    
    # Train
    results = model.train(
        data=data_yaml_path,
        epochs=config['epochs'],
        imgsz=config['imgsz'],
        batch=config['batch'],
        patience=config['patience'],
        device=config['device'],
        project=config['project'],
        name=config['name'],
        lr0=config['lr0'],
        augment=True,
        mosaic=config['mosaic'],
        mixup=config['mixup'],
        degrees=config['degrees'],
        translate=config['translate'],
        scale=config['scale'],
        fliplr=config['fliplr'],
        hsv_h=config['hsv_h'],
        hsv_s=config['hsv_s'],
        hsv_v=config['hsv_v'],
        save=True,
        save_period=config['save_period'],
        val=True,
        conf=config['conf'],
    )
    
    logger.info(f"Training results saved to {results.save_dir}")
    
    # Save best model
    best_model_path = ML_DIR / 'models' / 'weights' / 'food_detector_best.pt'
    best_model_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Copy best model from training results
    import shutil
    best_training_model = Path(results.save_dir) / 'weights' / 'best.pt'
    if best_training_model.exists():
        shutil.copy(best_training_model, best_model_path)
        logger.info(f"Best model saved to {best_model_path}")
    
    # Export to ONNX
    logger.info("Exporting model to ONNX format...")
    model = YOLO(best_model_path)
    model.export(format='onnx')
    
    logger.info("Training completed!")
    return results


if __name__ == '__main__':
    train_detector()
