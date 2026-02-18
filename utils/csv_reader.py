"""
CSV Reader - Reads test data from CSV files.
"""

import csv
from pathlib import Path


class CSVReader:
    """
    Reads test data from CSV file.
    
    Usage:
        reader = CSVReader("login_test_data.csv")
        test_cases = reader.get_all_rows()
    """
    
    def __init__(self, filename: str):
        """
        Load a CSV file.
        
        Args:
            filename: Name of CSV file in data folder
        """
        project_root = Path(__file__).parent.parent
        self.filepath = project_root / "data" / filename
    
    def get_all_rows(self) -> list[dict]:
        """
        Get all rows as list of dictionaries.
        
        Returns:
            List where each item is a row as dictionary
            
        Example:
            [
                {"username": "tom", "password": "pass1"},
                {"username": "jane", "password": "pass2"}
            ]
        """
        with open(self.filepath, "r") as file:
            reader = csv.DictReader(file)
            return list(reader)


# CSV file:
# ─────────────────
# username,password
# tom,pass1
# jane,pass2
# 
# Python:
# ─────────────────
# reader = CSVReader("login_test_data.csv")
# rows = reader.get_all_rows()
# 
# rows = [
#     {"username": "tom", "password": "pass1"},
#     {"username": "jane", "password": "pass2"}
# ]