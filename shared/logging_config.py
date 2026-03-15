"""
Common logging configuration
"""
import logging
import logging.config
from pathlib import Path

# Create logs directory if it doesn't exist
logs_dir = Path("logs")
logs_dir.mkdir(exist_ok=True)


def setup_logging(name: str = "nutrilens", level: int = logging.INFO):
    """Setup logging configuration"""
    
    config = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "default": {
                "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            },
            "detailed": {
                "format": "%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s"
            },
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "level": level,
                "formatter": "default",
            },
            "file": {
                "class": "logging.FileHandler",
                "level": level,
                "formatter": "detailed",
                "filename": f"logs/{name}.log",
            },
        },
        "root": {
            "level": level,
            "handlers": ["console", "file"],
        },
    }
    
    logging.config.dictConfig(config)
    return logging.getLogger(name)
