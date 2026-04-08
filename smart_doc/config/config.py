import json
import os


class ConfigLoader:
    """
    Loads configuration for pipeline setup.
    """

    def __init__(self, config_path="config/config_.json"):
        self.config_path = config_path
        self.config = self._load_config()

    def _load_config(self):
        if not os.path.exists(self.config_path):
            raise FileNotFoundError(f"Config file not found: {self.config_path}")

        with open(self.config_path, "r") as f:
            return json.load(f)

    def get(self, key, default=None):
        return self.config.get(key, default)

    def get_all(self):
        return self.config