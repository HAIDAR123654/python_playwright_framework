import json
import os

class Config:
    def __init__(self, env=None):
        print("passed env from cmd as pytest CLI - ", env)
        self.env = env or os.getenv("ENV", "qa")

        # 1. Get the absolute path of the directory containing this config.py file
        current_dir = os.path.dirname(os.path.abspath(__file__))

        # 2. Build the absolute path to your JSON file (moving up one directory to project root)
        config_path = os.path.join(current_dir, "..", "config", "env_config.json")

        with open(config_path) as f:
            data = json.load(f)

        self.data = data[self.env]

    @property
    def base_url(self):
        return self.data["base_url"]
    @property
    def api_url(self):
        return self.data["api_url"]
    @property
    def username(self):
        return self.data["username"]
    @property
    def password(self):
        return self.data["password"]