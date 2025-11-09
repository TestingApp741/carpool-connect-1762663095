import os
import json
from typing import Any, Dict

class Config:
    """Base configuration."""
    SECRET_KEY: str = os.environ.get('SECRET_KEY', 'your_default_secret_key')
    DEBUG: bool = os.environ.get('DEBUG', 'False').lower() in ('true', '1', 't')
    DATABASE_URI: str = os.environ.get('DATABASE_URI', 'sqlite:///default.db')
    JSON_SORT_KEYS: bool = False

class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG: bool = True
    DATABASE_URI: str = os.environ.get('DEV_DATABASE_URI', 'sqlite:///dev.db')

class TestingConfig(Config):
    """Testing configuration."""
    TESTING: bool = True
    DATABASE_URI: str = os.environ.get('TEST_DATABASE_URI', 'sqlite:///test.db')

class ProductionConfig(Config):
    """Production configuration."""
    DATABASE_URI: str = os.environ.get('PROD_DATABASE_URI', 'sqlite:///prod.db')

CONFIG_MAP: Dict[str, Any] = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
}

def load_config(env: str) -> Config:
    """Load the configuration based on the environment."""
    config_class = CONFIG_MAP.get(env, Config)
    return config_class()

def save_config_to_file(config: Config, filename: str = 'config.json') -> None:
    """Save the current configuration to a JSON file."""
    config_data = {key: value for key, value in vars(config).items() if not key.startswith('__')}
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'w') as config_file:
        json.dump(config_data, config_file, indent=4)

def load_config_from_file(filename: str = 'config.json') -> Config:
    """Load configuration from a JSON file."""
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Configuration file '{filename}' not found.")
    
    with open(filename, 'r') as config_file:
        config_data = json.load(config_file)
    
    return Config(**config_data)

def validate_config(config: Config) -> None:
    """Validate the configuration settings."""
    if not config.SECRET_KEY:
        raise ValueError("SECRET_KEY must be set.")
    if not config.DATABASE_URI:
        raise ValueError("DATABASE_URI must be set.")

def get_server_config() -> Dict[str, Any]:
    """Determine the host and port to run the Flask server on."""
    host = os.environ.get('HOST', '0.0.0.0')
    port = os.environ.get('PORT', '5000')
    return {'host': host, 'port': int(port)}