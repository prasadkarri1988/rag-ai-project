from fastapi import APIRouter, UploadFile, File
from app.services.document_service import save_and_extract_pdf_text
from app.services.chunk_service import split_text
from app.services.vector_service import store_chunks

router = APIRouter()

@router.post("/upload")
def upload_pdf(file: UploadFile = File(...)):
    file_name, total_pages, text = save_and_extract_pdf_text(file)
    chunks = split_text(text)
    store_chunks(chunks)

    return {
        "message": "PDF uploaded, chunked, and stored successfully",
        "file_name": file_name,
        "total_pages": total_pages,
        "total_chunks": len(chunks)
    }