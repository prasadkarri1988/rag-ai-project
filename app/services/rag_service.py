from app.services.vector_service import search_similar_chunks
from app.services.ollama_service import call_ollama

def ask_question(question: str):
    docs = search_similar_chunks(question, k=3)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
Answer the question using only the context below.

Context:
{context}

Question:
{question}

Answer:
"""

    answer = call_ollama(prompt)

    return {
        "question": question,
        "answer": answer,
        "sources": [doc.page_content[:200] for doc in docs]
    }