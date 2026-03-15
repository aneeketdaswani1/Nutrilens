"""
Download Food-101 dataset and organize for training
"""
import os
import logging
from pathlib import Path
import pandas as pd
from datasets import load_dataset
from tqdm import tqdm
import shutil

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def download_and_organize_food101(output_dir: str = "ml/data/raw"):
    """
    Download Food-101 dataset from HuggingFace and organize into directory structure
    
    Args:
        output_dir: Base directory to store the dataset
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    logger.info("Downloading Food-101 dataset from HuggingFace...")
    dataset = load_dataset('ethz/food101')
    
    # Create directory structure
    food_dir = output_dir / "food101"
    food_dir.mkdir(exist_ok=True)
    
    # Get training split
    train_data = dataset['train']
    test_data = dataset['test']
    
    train_size = len(train_data)
    test_size = len(test_data)
    
    logger.info(f"Train samples: {train_size}, Test samples: {test_size}")
    
    # Process training data
    logger.info("Organizing training images...")
    records = []
    
    for idx in tqdm(range(len(train_data)), desc="Processing train set"):
        item = train_data[idx]
        image = item['image']
        label = item['label']
        label_name = train_data.features['label'].names[label]
        
        # Create class directory
        class_dir = food_dir / label_name
        class_dir.mkdir(exist_ok=True)
        
        # Save image
        image_path = class_dir / f"{label_name}_{idx}.jpg"
        if isinstance(image, str):
            # If it's already a path, copy it
            shutil.copy(image, image_path)
        else:
            # Otherwise save PIL Image
            image.save(image_path)
        
        records.append({
            'image_path': str(image_path),
            'food_class': label_name,
            'split': 'train'
        })
    
    # Process test data
    logger.info("Organizing test images...")
    for idx in tqdm(range(len(test_data)), desc="Processing test set"):
        item = test_data[idx]
        image = item['image']
        label = item['label']
        label_name = test_data.features['label'].names[label]
        
        class_dir = food_dir / label_name
        class_dir.mkdir(exist_ok=True)
        
        image_path = class_dir / f"{label_name}_test_{idx}.jpg"
        if isinstance(image, str):
            shutil.copy(image, image_path)
        else:
            image.save(image_path)
        
        # Use test set as 15% test, 15% validation split
        split = 'test' if idx % 2 == 0 else 'val'
        records.append({
            'image_path': str(image_path),
            'food_class': label_name,
            'split': split
        })
    
    # Save CSV labels
    df = pd.DataFrame(records)
    csv_path = output_dir / "processed" / "food_labels.csv"
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(csv_path, index=False)
    
    # Print statistics
    logger.info("\n" + "="*60)
    logger.info("Dataset Statistics")
    logger.info("="*60)
    logger.info(f"Total images: {len(df)}")
    logger.info(f"Number of classes: {df['food_class'].nunique()}")
    logger.info(f"\nSplit distribution:")
    logger.info(df['split'].value_counts())
    logger.info(f"\nImages per class (first 10):")
    logger.info(df['food_class'].value_counts().head(10))
    logger.info(f"Labels saved to: {csv_path}")


def download_usda_fooddata():
    """
    Download USDA FoodData Central CSV data
    Note: Manual download recommended from https://fdc.nal.usda.gov/download-datasets.html
    """
    logger.info("""
    USDA FoodData Central dataset requires manual download:
    1. Visit https://fdc.nal.usda.gov/download-datasets.html
    2. Download "FoodData Central: All Published Data Types" CSV
    3. Save to ml/data/raw/usda_fooddata_central.csv
    """)


if __name__ == "__main__":
    download_and_organize_food101()
    download_usda_fooddata()
