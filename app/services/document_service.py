import os
import shutil
from fastapi import UploadFile
from pypdf import PdfReader
from app.config.settings import UPLOAD_DIR

os.makedirs(UPLOAD_DIR, exist_ok=True)

def save_and_extract_pdf_text(file: UploadFile):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    reader = PdfReader(file_path)

    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""

    return file.filename, len(reader.pages), text