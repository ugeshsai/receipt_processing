from fastapi import APIRouter, UploadFile, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import SessionLocal
from . import services, models, schemas

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/upload", response_model=schemas.ReceiptFileSchema)
def upload(file: UploadFile, db: Session = Depends(get_db)):
    return services.save_uploaded_file(file, db)


@router.post("/validate/{file_id}", response_model=schemas.ReceiptFileSchema)
def validate(file_id: int, db: Session = Depends(get_db)):
    rf = db.query(models.ReceiptFile).get(file_id)
    if not rf:
        raise HTTPException(status_code=404, detail="File not found")
    return services.validate_pdf(rf, db)


@router.post("/process/{file_id}", response_model=schemas.ReceiptSchema)
def process(file_id: int, db: Session = Depends(get_db)):
    rf = db.query(models.ReceiptFile).get(file_id)
    if not rf:
        raise HTTPException(status_code=404, detail="File not found")
    return services.process_receipt(rf, db)


@router.get("/receipts", response_model=list[schemas.ReceiptSchema])
def list_receipts(db: Session = Depends(get_db)):
    return db.query(models.Receipt).all()


@router.get("/receipts/{id}", response_model=schemas.ReceiptSchema)
def get_receipt(id: int, db: Session = Depends(get_db)):
    receipt = db.query(models.Receipt).get(id)
    if not receipt:
        raise HTTPException(status_code=404, detail="Receipt not found")
    return receipt

