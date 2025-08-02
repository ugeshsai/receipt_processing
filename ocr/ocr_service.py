import pytesseract
from pdf2image import convert_from_path
import os
import re
from config.settings import UPLOAD_FOLDER

# Update correct paths
POPPLER_PATH = r"C:\poppler\Library\bin"
pytesseract.pytesseract.tesseract_cmd = r"C:\Tesseract-OCR\tesseract.exe"
os.environ['TESSDATA_PREFIX'] = r"C:\Tesseract-OCR\tessdata"

def extract_text_from_pdf(pdf_path: str) -> str:
    print(f"Converting PDF: {pdf_path}")
    images = convert_from_path(pdf_path, poppler_path=POPPLER_PATH)
    text = ""
    for img in images:
        text += pytesseract.image_to_string(img)
    print("=== OCR Extracted Text ===")
    print(text)
    return text

def parse_receipt_text(text: str):
    # Extract date (dd/mm/yyyy or mm/dd/yyyy)
    date_match = re.search(r'(\d{1,2}/\d{1,2}/\d{2,4})', text)
    date = date_match.group(1) if date_match else ""

    # Merchant: first line (fallback)
    merchant = text.splitlines()[0].strip() if text else "Unknown"

    # Total amount
    amount_match = re.findall(r'(\d+\.\d{2})', text)
    total = float(amount_match[-1]) if amount_match else 0.0

    return {
        "purchased_at": date,
        "merchant_name": merchant,
        "total_amount": total
    }
