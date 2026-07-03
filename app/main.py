from fastapi import FastAPI
from app.routers import health_router, upload_router, chat_router

app = FastAPI(title="RAG AI Project")

app.include_router(health_router.router)
app.include_router(upload_router.router)
app.include_router(chat_router.router)