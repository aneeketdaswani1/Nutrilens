"""
Common utilities and helpers for ML
"""
import logging
from pathlib import Path
from typing import Dict, List, Any
import yaml
import json

logger = logging.getLogger(__name__)


def load_yaml_config(config_path: str) -> Dict[str, Any]:
    """Load YAML configuration file"""
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    return config


def load_json_config(config_path: str) -> Dict[str, Any]:
    """Load JSON configuration file"""
    with open(config_path, 'r') as f:
        config = json.load(f)
    return config


def save_json(data: Any, path: str):
    """Save data to JSON file"""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'w') as f:
        json.dump(data, f, indent=2)


def get_device() -> str:
    """Get device (cuda or cpu)"""
    try:
        import torch
        return "cuda" if torch.cuda.is_available() else "cpu"
    except ImportError:
        return "cpu"
