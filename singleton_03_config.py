"""
Singleton Pattern - Configuration Manager
==========================================

This module demonstrates a Configuration Manager singleton that:
- Loads configuration from various sources (files, environment, defaults)
- Provides type-safe access to configuration values
- Supports configuration validation
- Handles configuration updates and reloading
- Thread-safe operations

A configuration manager is ideal for the Singleton pattern because:
- Application should have one source of truth for configuration
- Configuration needs to be accessible from anywhere in the application
- Prevents inconsistent configuration states
"""

import json
import os
import threading
from typing import Any, Dict, Optional, Union
from pathlib import Path
from enum import Enum


class ConfigFormat(Enum):
    """Supported configuration file formats."""
    JSON = "json"
    ENV = "env"


class ConfigurationError(Exception):
    """Custom exception for configuration errors."""
    pass


class ConfigManager:
    """
    Thread-safe Singleton Configuration Manager.

    Features:
    - Load from JSON files
    - Load from environment variables
    - Default values
    - Type conversion
    - Validation
    - Thread-safe access
    - Hot reload capability
    """

    _instance: Optional['ConfigManager'] = None
    _lock: threading.Lock = threading.Lock()
    _initialized: bool = False

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """Initialize configuration manager (only once)."""
        if not ConfigManager._initialized:
            with ConfigManager._lock:
                if not ConfigManager._initialized:
                    self._config: Dict[str, Any] = {}
                    self._defaults: Dict[str, Any] = {}
                    self._config_file: Optional[str] = None
                    self._access_lock = threading.RLock()
                    self._validators: Dict[str, callable] = {}
                    ConfigManager._initialized = True

    def load_from_file(self, file_path: str, format: ConfigFormat = ConfigFormat.JSON):
        """
        Load configuration from a file.

        Args:
            file_path: Path to configuration file
            format: Configuration file format

        Raises:
            ConfigurationError: If file cannot be loaded
        """
        with self._access_lock:
            if not os.path.exists(file_path):
                raise ConfigurationError(f"Configuration file not found: {file_path}")

            try:
                if format == ConfigFormat.JSON:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        loaded_config = json.load(f)
                        self._config.update(loaded_config)
                        self._config_file = file_path
                elif format == ConfigFormat.ENV:
                    self._load_env_file(file_path)
                    self._config_file = file_path
            except Exception as e:
                raise ConfigurationError(f"Error loading configuration: {e}")

    def _load_env_file(self, file_path: str):
        """Load configuration from .env file."""
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    if '=' in line:
                        key, value = line.split('=', 1)
                        self._config[key.strip()] = value.strip()

    def load_from_env(self, prefix: str = "APP_"):
        """
        Load configuration from environment variables.

        Args:
            prefix: Prefix for environment variables to load
        """
        with self._access_lock:
            for key, value in os.environ.items():
                if key.startswith(prefix):
                    # Remove prefix and convert to lowercase
                    config_key = key[len(prefix):].lower()
                    self._config[config_key] = value

    def set_defaults(self, defaults: Dict[str, Any]):
        """
        Set default configuration values.

        Args:
            defaults: Dictionary of default values
        """
        with self._access_lock:
            self._defaults.update(defaults)

    def get(self, key: str, default: Any = None, required: bool = False) -> Any:
        """
        Get a configuration value.

        Args:
            key: Configuration key (supports dot notation for nested values)
            default: Default value if key not found
            required: If True, raises error if key not found

        Returns:
            Configuration value

        Raises:
            ConfigurationError: If required key is not found
        """
        with self._access_lock:
            # Support dot notation for nested keys
            keys = key.split('.')
            value = self._config

            for k in keys:
                if isinstance(value, dict):
                    value = value.get(k)
                    if value is None:
                        break
                else:
                    value = None
                    break

            # If not found in config, try defaults
            if value is None:
                value = self._defaults.get(key, default)

            if value is None and required:
                raise ConfigurationError(f"Required configuration key not found: {key}")

            return value

    def get_int(self, key: str, default: int = 0) -> int:
        """Get configuration value as integer."""
        value = self.get(key, default)
        try:
            return int(value)
        except (ValueError, TypeError):
            return default

    def get_float(self, key: str, default: float = 0.0) -> float:
        """Get configuration value as float."""
        value = self.get(key, default)
        try:
            return float(value)
        except (ValueError, TypeError):
            return default

    def get_bool(self, key: str, default: bool = False) -> bool:
        """Get configuration value as boolean."""
        value = self.get(key, default)
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            return value.lower() in ('true', '1', 'yes', 'on')
        return bool(value)

    def get_str(self, key: str, default: str = "") -> str:
        """Get configuration value as string."""
        value = self.get(key, default)
        return str(value) if value is not None else default

    def set(self, key: str, value: Any):
        """
        Set a configuration value.

        Args:
            key: Configuration key
            value: Configuration value
        """
        with self._access_lock:
            # Validate if validator exists
            if key in self._validators:
                validator = self._validators[key]
                if not validator(value):
                    raise ConfigurationError(
                        f"Validation failed for key '{key}' with value '{value}'"
                    )

            # Support dot notation for nested keys
            keys = key.split('.')
            if len(keys) == 1:
                self._config[key] = value
            else:
                current = self._config
                for k in keys[:-1]:
                    if k not in current:
                        current[k] = {}
                    current = current[k]
                current[keys[-1]] = value

    def add_validator(self, key: str, validator: callable):
        """
        Add a validator function for a configuration key.

        Args:
            key: Configuration key
            validator: Function that takes a value and returns True if valid
        """
        with self._access_lock:
            self._validators[key] = validator

    def reload(self):
        """
        Reload configuration from the original file.

        Raises:
            ConfigurationError: If no configuration file was loaded
        """
        if self._config_file is None:
            raise ConfigurationError("No configuration file to reload")

        with self._access_lock:
            # Determine format from file extension
            ext = os.path.splitext(self._config_file)[1].lower()
            format = ConfigFormat.JSON if ext == '.json' else ConfigFormat.ENV

            # Clear current config and reload
            old_config = self._config.copy()
            self._config.clear()
            try:
                self.load_from_file(self._config_file, format)
            except Exception as e:
                # Restore old config on error
                self._config = old_config
                raise ConfigurationError(f"Error reloading configuration: {e}")

    def get_all(self) -> Dict[str, Any]:
        """Get all configuration values."""
        with self._access_lock:
            return self._config.copy()

    def has(self, key: str) -> bool:
        """Check if a configuration key exists."""
        with self._access_lock:
            keys = key.split('.')
            value = self._config

            for k in keys:
                if isinstance(value, dict) and k in value:
                    value = value[k]
                else:
                    return False
            return True

    def clear(self):
        """Clear all configuration values."""
        with self._access_lock:
            self._config.clear()
            self._config_file = None

    def save_to_file(self, file_path: Optional[str] = None):
        """
        Save current configuration to a JSON file.

        Args:
            file_path: Path to save configuration (uses loaded file if None)
        """
        save_path = file_path or self._config_file
        if save_path is None:
            raise ConfigurationError("No file path specified for saving")

        with self._access_lock:
            try:
                os.makedirs(os.path.dirname(save_path), exist_ok=True)
                with open(save_path, 'w', encoding='utf-8') as f:
                    json.dump(self._config, f, indent=2)
            except Exception as e:
                raise ConfigurationError(f"Error saving configuration: {e}")


def demonstrate_config_manager():
    """Demonstrate the ConfigManager singleton."""
    print("=" * 70)
    print("CONFIGURATION MANAGER SINGLETON DEMONSTRATION")
    print("=" * 70)

    # Get config manager instance
    config = ConfigManager()

    # Test that it's a singleton
    config2 = ConfigManager()
    print(f"\nConfigManager is singleton: {config is config2}")
    print(f"config id: {id(config)}, config2 id: {id(config2)}\n")

    # Set default values
    print("Setting default values...")
    config.set_defaults({
        "app_name": "MyApplication",
        "version": "1.0.0",
        "debug": False,
        "max_connections": 100,
        "timeout": 30.0,
        "database": {
            "host": "localhost",
            "port": 5432
        }
    })

    # Access configuration values
    print("\nAccessing configuration values:")
    print(f"  app_name: {config.get_str('app_name')}")
    print(f"  version: {config.get_str('version')}")
    print(f"  debug: {config.get_bool('debug')}")
    print(f"  max_connections: {config.get_int('max_connections')}")
    print(f"  timeout: {config.get_float('timeout')}")

    # Set new values
    print("\nUpdating configuration values...")
    config.set("debug", True)
    config.set("max_connections", 200)
    config.set("api_key", "secret-key-12345")

    print(f"  debug (updated): {config.get_bool('debug')}")
    print(f"  max_connections (updated): {config.get_int('max_connections')}")
    print(f"  api_key (new): {config.get_str('api_key')}")

    # Nested configuration access
    print("\nAccessing nested configuration:")
    print(f"  database.host: {config.get('database.host')}")
    print(f"  database.port: {config.get_int('database.port')}")

    # Add validator
    print("\nAdding validator for max_connections (must be > 0)...")
    config.add_validator(
        "max_connections",
        lambda x: isinstance(x, int) and x > 0
    )

    try:
        config.set("max_connections", -10)
        print("  ERROR: Validation should have failed!")
    except ConfigurationError as e:
        print(f"  SUCCESS: Validation caught invalid value: {e}")

    # Check if key exists
    print("\nChecking key existence:")
    print(f"  has('app_name'): {config.has('app_name')}")
    print(f"  has('nonexistent'): {config.has('nonexistent')}")


def demonstrate_file_operations():
    """Demonstrate loading and saving configuration files."""
    print("\n" + "=" * 70)
    print("FILE OPERATIONS DEMONSTRATION")
    print("=" * 70)

    config = ConfigManager()
    config.clear()  # Clear previous config

    # Create a sample config file
    config_dir = os.path.join(os.path.dirname(__file__), "config")
    config_file = os.path.join(config_dir, "app_config.json")

    print(f"\nCreating sample configuration file: {config_file}")

    sample_config = {
        "app_name": "DemoApp",
        "version": "2.0.0",
        "debug": True,
        "server": {
            "host": "0.0.0.0",
            "port": 8080,
            "workers": 4
        },
        "database": {
            "host": "localhost",
            "port": 5432,
            "name": "mydb",
            "user": "admin"
        },
        "features": {
            "enable_cache": True,
            "enable_logging": True,
            "cache_ttl": 3600
        }
    }

    # Create directory and save file
    os.makedirs(config_dir, exist_ok=True)
    with open(config_file, 'w') as f:
        json.dump(sample_config, f, indent=2)

    print("Configuration file created successfully!")

    # Load configuration from file
    print(f"\nLoading configuration from: {config_file}")
    config.load_from_file(config_file)

    print("\nLoaded configuration values:")
    print(f"  app_name: {config.get_str('app_name')}")
    print(f"  server.port: {config.get_int('server.port')}")
    print(f"  database.name: {config.get_str('database.name')}")
    print(f"  features.enable_cache: {config.get_bool('features.enable_cache')}")

    # Modify and save
    print("\nModifying configuration...")
    config.set("server.port", 9000)
    config.set("debug", False)

    modified_file = os.path.join(config_dir, "app_config_modified.json")
    config.save_to_file(modified_file)
    print(f"Saved modified configuration to: {modified_file}")


def test_thread_safety():
    """Test thread safety of ConfigManager."""
    print("\n" + "=" * 70)
    print("THREAD SAFETY TEST")
    print("=" * 70)

    config = ConfigManager()
    config.clear()
    config.set("counter", 0)

    results = []
    lock = threading.Lock()

    def worker(worker_id: int, iterations: int):
        """Worker that increments counter."""
        local_config = ConfigManager()  # Gets same singleton
        for _ in range(iterations):
            current = local_config.get_int("counter")
            local_config.set("counter", current + 1)

        with lock:
            results.append(worker_id)

    # Create threads
    threads = []
    num_threads = 10
    iterations_per_thread = 10

    for i in range(num_threads):
        thread = threading.Thread(target=worker, args=(i, iterations_per_thread))
        threads.append(thread)
        thread.start()

    # Wait for completion
    for thread in threads:
        thread.join()

    final_count = config.get_int("counter")
    expected_count = num_threads * iterations_per_thread

    print(f"\nThreads completed: {len(results)}/{num_threads}")
    print(f"Final counter value: {final_count}")
    print(f"Expected value: {expected_count}")
    print(f"Thread-safe: {final_count == expected_count}")


if __name__ == "__main__":
    demonstrate_config_manager()
    demonstrate_file_operations()
    test_thread_safety()

    # Cleanup
    config = ConfigManager()
    print("\n" + "=" * 70)
    print("All configuration values:")
    print("=" * 70)
    for key, value in config.get_all().items():
        print(f"  {key}: {value}")
