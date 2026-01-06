import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    NANOBANANA_API_KEY = os.getenv("NANOBANANA_API_KEY", "")
    NANOBANANA_BASE_URL = os.getenv("NANOBANANA_BASE_URL", "https://api.nanobanana.com/v1")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

config = Config()
