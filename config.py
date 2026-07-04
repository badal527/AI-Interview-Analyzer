import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Gemini API Key yahan dalein (Ya toh environment variable use karein)
GEMINI_API_KEY = "GEMINI_API_KEY"