import os
from dotenv import load_dotenv


current_dir = os.path.dirname(os.path.abspath(__file__))
# 2. Build the absolute path to your JSON file (moving up one directory to project root)
env_path = os.path.join(current_dir, "..", "env", ".env.prod")

load_dotenv(env_path)
BASE_URL = os.getenv("BASE_URL")
USERNAME_ = os.getenv("USERNAME_")
PASSWORD = os.getenv("PASSWORD")
BROWSER = os.getenv("BROWSER")