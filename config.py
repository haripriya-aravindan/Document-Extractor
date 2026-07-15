import os
from dotenv import load_dotenv

load_dotenv()   # reads .env and load it

# UPLOAD_FOLDER = 'uploads'  #stores uploads
ALLOWED_EXTENSIONS = {"csv", "xlsx", "pdf"}
# OUTPUT_FOLDER = "output"

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
OUTPUT_FOLDER = os.path.join(BASE_DIR, "output")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY') #read API key from .env