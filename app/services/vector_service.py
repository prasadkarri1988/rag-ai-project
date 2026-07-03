from langchain_community.vectorstores import Chroma
from app.config.settings import VECTOR_DB_DIR
from app.services.embedding_service import get_embedding_model

def store_chunks(chunks):
    Chroma.from_texts(
        texts=chunks,
        embedding=get_embedding_model(),
        persist_directory=VECTOR_DB_DIR
    )

def search_similar_chunks(question: str, k: int = 3):
    vector_db = Chroma(
        persist_directory=VECTOR_DB_DIR,
        embedding_function=get_embedding_model()
    )

    return vector_db.similarity_search(question, k=k)