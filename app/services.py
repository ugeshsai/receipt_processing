import os
from sqlalchemy.orm import Session
from config.settings import UPLOAD_FOLDER
from . import models
from ocr.ocr_service import extract_text_from_pdf, parse_receipt_text

def save_uploaded_file(file, db: Session):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    with open(file_path, "wb") as buffer:
        buffer.write(file.file.read())

    receipt_file = models.ReceiptFile(file_name=file.filename, file_path=file_path)
    db.add(receipt_file)
    db.commit()
    db.refresh(receipt_file)
    return receipt_file

def validate_pdf(receipt_file: models.ReceiptFile, db: Session):
    if receipt_file.file_path.endswith(".pdf"):
        receipt_file.is_valid = True
        receipt_file.invalid_reason = None
    else:
        receipt_file.is_valid = False
        receipt_file.invalid_reason = "Not a PDF"
    db.commit()
    db.refresh(receipt_file)
    return receipt_file

def process_receipt(receipt_file: models.ReceiptFile, db: Session):
    text = extract_text_from_pdf(receipt_file.file_path)
    data = parse_receipt_text(text)

    receipt = models.Receipt(
        purchased_at=data["purchased_at"],
        merchant_name=data["merchant_name"],
        total_amount=data["total_amount"],
        file_path=receipt_file.file_path
    )
    db.add(receipt)
    receipt_file.is_processed = True
    db.commit()
    db.refresh(receipt)
    return receipt
