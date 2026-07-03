# RAG AI Project

## Overview

This project demonstrates a complete Retrieval-Augmented Generation (RAG) pipeline using FastAPI, LangChain, ChromaDB, Sentence Transformers, and Ollama.

The application allows users to upload PDF documents, extract text, split it into chunks, generate embeddings, store them in a vector database, and ask natural language questions about the uploaded documents.

---

# Architecture

```
                User

                  │
                  ▼
          FastAPI REST APIs

        ┌─────────┴─────────┐
        │                   │

   POST /upload         GET /ask

        │                   │
        ▼                   ▼

 Document Service      RAG Service

        │                   │

        ▼                   ▼

 PDF Reader        Similarity Search

        │                   │

        ▼                   ▼

 Chunk Service      Chroma Vector DB

        │                   │

        ▼                   ▼

 SentenceTransformer

        │

        ▼

 Embeddings

        │

        ▼

 Ollama (Llama 3.2)

        │

        ▼

 Final Answer
```

---

# Technologies

- Python 3.13
- FastAPI
- Uvicorn
- LangChain
- ChromaDB
- Sentence Transformers
- Ollama
- Llama 3.2
- PyPDF
- Swagger UI

---

# Project Structure

```
rag-ai-project/
│
├── app/
│   ├── main.py
│   ├── config/
│   ├── routers/
│   ├── services/
│   ├── models/
│   └── utils/
│
├── data/
│   └── uploads/
│
├── vector_db/
│
├── requirements.txt
├── README.md
└── .env
```

---

# Features

- Upload PDF documents
- Extract text from PDF
- Split text into chunks
- Generate embeddings
- Store vectors in ChromaDB
- Similarity search
- Generate answers using Ollama
- Swagger API documentation

---

# APIs

## Home

```
GET /
```

Response

```json
{
  "message": "RAG AI FastAPI is running"
}
```

---

## Health

```
GET /health
```

Response

```json
{
  "status": "UP"
}
```

---

## Upload PDF

```
POST /upload
```

Request

```
Multipart File
```

Response

```json
{
  "message":"PDF uploaded successfully",
  "file_name":"sample.pdf",
  "total_pages":5,
  "total_chunks":22
}
```

---

## Ask Question

```
GET /ask
```

Example

```
/ask?question=What technologies are used?
```

Response

```json
{
    "question":"What technologies are used?",
    "answer":"The project uses FastAPI, LangChain...",
    "sources":[
        "...chunk1...",
        "...chunk2..."
    ]
}
```

---

# Installation

Clone project

```bash
git clone <repository>
```

Create Virtual Environment

```bash
python -m venv .venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Install Ollama

Download

https://ollama.com/download

Pull Model

```bash
ollama pull llama3.2
```

Run Model

```bash
ollama run llama3.2
```

---

# Run Application

```bash
python -m uvicorn app.main:app --reload
```

Open Swagger

```
http://127.0.0.1:8000/docs
```

---

# RAG Workflow

1. Upload PDF

↓

2. Extract Text

↓

3. Split into Chunks

↓

4. Generate Embeddings

↓

5. Store in ChromaDB

↓

6. Ask Question

↓

7. Similarity Search

↓

8. Retrieve Context

↓

9. Build Prompt

↓

10. Ollama Generates Answer

↓

11. Return Response

---

# Future Enhancements

- Support DOCX
- Support TXT
- Multi-document search
- Chat history
- Conversation memory
- Hybrid Search (BM25 + Vector)
- Metadata filtering
- Authentication (JWT)
- Docker deployment
- Kubernetes deployment
- AWS deployment
- Agentic AI integration
- LangGraph workflow
- MCP (Model Context Protocol)

---

# Learning Outcomes

This project demonstrates practical experience with:

- REST API Development
- FastAPI
- Retrieval-Augmented Generation (RAG)
- Vector Databases
- Embeddings
- Semantic Search
- Local LLM Integration
- Enterprise Project Structure
- AI Application Development

---

# Author

Prasad Karri

Senior Java Full Stack Developer

Learning AI Engineering and Agentic AI