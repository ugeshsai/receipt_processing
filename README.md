Receipt Processing API:

This project is a completed solution developed for the Automate Accounts Developer Hiring Assessment, fully tested and ready for evaluation.

It processes uploaded PDF receipts, extracts details using OCR (Tesseract), stores them in an SQLite database, and provides REST APIs to retrieve the results.

Features:

-> Upload receipt PDFs

-> Validate uploaded files

-> Process receipts using OCR

Extracted fields:

-> Merchant name

-> Purchase date

-> Total amount

Store extracted data in SQLite

Retrieve processed receipts through APIs

Tech Stack:

-> Python 3.13

-> FastAPI

-> SQLite with SQLAlchemy ORM

-> pdf2image (Poppler)

-> Tesseract OCR

Installation & Setup:

1. Install dependencies:
pip install -r requirements.txt

2. External tools:
Tesseract OCR
Install from https://github.com/UB-Mannheim/tesseract/wiki.
Path used: C:\Tesseract-OCR\tesseract.exe

Poppler
Install from https://github.com/oschwartz10612/poppler-windows/releases/.
Path used: C:\poppler\Library\bin

These paths are already configured in ocr_service.py.

3. Run the project

uvicorn app.main:app --reload

Open: http://127.0.0.1:8000/docs
Swagger UI can be used to test the endpoints.

API Endpoints:

1. Upload a receipt
POST /upload

Uploads a PDF file.

2. Validate a receipt
POST /validate/{file_id}

Validates the uploaded file.

3. Process a receipt
POST /process/{file_id}

Performs OCR, extracts data, and saves it.

4. List all receipts
GET /receipts

Returns all processed receipts.

5. Get receipt by ID
GET /receipts/{id}

Fetches details of a specific receipt.

Sample Processed PDFs:-

The receipts folder includes 3 sample PDFs:

1) venetian_434280912998.pdf

Merchant: THE VENETIAN® | THE PALAZZO

Date: 11/25/18

Total: 3.64

2) starbucks_731564.pdf

Merchant: Starbucks Coffee #16839

Date: 05/12/2019

Total: 4.55

3) pacific_park_20677.pdf

Merchant: Pacific Park

Date: 25/11/2021

Total: 3.86

These have been processed and stored in receipts.db.

Submission Contents:-

app/

receipts/ (3 sample PDFs)

receipts.db

requirements.txt

README.md



Testing Instructions:-

→ Extract the ZIP.

→ Install requirements.

→ Run uvicorn app.main:app --reload.

→ Open http://127.0.0.1:8000/docs 

Test endpoints in order:

Upload → Validate → Process → Get receipts