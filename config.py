
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SECRET_KEY = os.environ.get("SECRET_KEY", "resiliscope-dev-key")

DATABASE = BASE_DIR / "instance" / "resiliscope.db"

DEBUG = True
