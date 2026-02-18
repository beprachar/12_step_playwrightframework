"""
Logger - Centralized logging for all tests.
"""

import logging
from pathlib import Path
from datetime import datetime


def setup_logger(name: str = "test") -> logging.Logger:
    """
    Create a logger that writes to console AND file.
    
    Args:
        name: Logger name (usually test name)
    
    Returns:
        Logger ready to use
    
    Usage:
        logger = setup_logger("login_test")
        logger.info("Starting test...")
        logger.error("Something went wrong!")
    """
    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    # Don't add handlers if already exists
    if logger.handlers:
        return logger
    
    # Create logs folder
    logs_dir = Path(__file__).parent.parent / "logs"
    logs_dir.mkdir(exist_ok=True)
    
    # Log file name with date
    today = datetime.now().strftime("%Y-%m-%d")
    log_file = logs_dir / f"test_{today}.log"
    
    # Format: timestamp - level - message
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    
    # Handler 1: Write to file
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    
    # Handler 2: Print to console
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    
    # Add handlers to logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger