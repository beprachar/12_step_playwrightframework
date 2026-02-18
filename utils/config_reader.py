"""
Config Reader - Now supports multiple environments!
"""

import os
from pathlib import Path

import yaml


class ConfigReader:
    """
    Reads configuration from environment-specific YAML file.
    
    Usage:
        config = ConfigReader()           # Uses ENV variable or default
        config = ConfigReader("staging")  # Explicit environment
        
        url = config.get("base_url")
    """
    
    def __init__(self, env: str = None):
        """
        Load config for specified environment.
        
        Args:
            env: Environment name (dev, staging, prod)
                 If not provided, uses ENV variable or defaults to "dev"
        """
        # Priority: parameter > ENV variable > default "dev"
        if env is None:
            env = os.environ.get("TEST_ENV", "dev")
        
        self.env = env
        
        # Find the config file
        project_root = Path(__file__).parent.parent
        config_path = project_root / "data" / "environments" / f"{env}.yaml"
        
        # Check if file exists
        if not config_path.exists():
            raise FileNotFoundError(f"Config file not found: {config_path}")
        
        # Read the YAML file
        with open(config_path, "r") as file:
            self._config = yaml.safe_load(file)
    
    def get(self, key: str, default=None):
        """
        Get a config value using dot notation.
        
        Examples:
            config.get("base_url")       → "https://..."
            config.get("browser.headless") → true/false
        """
        keys = key.split(".")
        value = self._config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def get_environment(self) -> str:
        """Return current environment name."""
        return self.env


config = ConfigReader("dev")
# Reads: data/environments/dev.yaml

config = ConfigReader("staging")
# Reads: data/environments/staging.yaml

# config = ConfigReader()
# print(config.get("base_url"))       # "https://..."
# print(config.get("browser.type"))   # "chromium"