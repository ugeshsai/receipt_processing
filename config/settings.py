import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(os.path.dirname(BASE_DIR), "receipts")
DB_URL = "sqlite:///./receipts.db"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
