import os
from dotenv import load_dotenv

load_dotenv()   # reads .env and load it

UPLOAD_FOLDER = 'uploads'  #stores uploads
ALLOWED_EXTENSIONS = {"csv", "xlsx", "pdf"}
OUTPUT_FOLDER = "output"

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY') #read API key from .env