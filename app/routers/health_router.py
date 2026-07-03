from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def home():
    return {"message": "RAG AI FastAPI is running"}

@router.get("/health")
def health():
    return {"status": "UP"}