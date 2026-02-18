"""
Data Reader - Reads test data from JSON files.
"""

import json
from pathlib import Path


class DataReader:
    """
    Reads test data from JSON file.
    
    Usage:
        data = DataReader()
        username = data.get("login.valid_user.username")
    """
    
    def __init__(self):
        """Load the test data file."""
        project_root = Path(__file__).parent.parent
        data_path = project_root / "data" / "test_data.json"
        
        with open(data_path, "r") as file:
            self._data = json.load(file)
    
    def get(self, key: str):
        """
        Get test data using dot notation.
        
        Examples:
            data.get("login.valid_user.username")  → "tomsmith"
            data.get("homepage.title")             → "The Internet"
        """
        keys = key.split(".")
        value = self._data
        
        for k in keys:
            value = value[k]
        
        return value


data = DataReader()
data.get("login.valid_user.username")  # → "tomsmith"