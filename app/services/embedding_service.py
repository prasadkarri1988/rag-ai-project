from langchain_community.embeddings import HuggingFaceEmbeddings
from app.config.settings import EMBEDDING_MODEL

embedding_model = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)

def get_embedding_model():
    return embedding_model