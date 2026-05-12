# Industrial Maintenance Copilot

Production-grade RAG-based AI assistant for industrial maintenance and troubleshooting workflows using FastAPI, LangChain, FAISS, Groq LLMs, and Streamlit.

--------------------------------------------------------------------------------

## Overview

Industrial Maintenance Copilot is an AI-powered Retrieval-Augmented Generation (RAG) system designed to assist engineers, operators, and maintenance teams in analyzing industrial manuals, SOPs, troubleshooting guides, and maintenance documentation.

The system enables users to upload industrial PDF documents and ask contextual questions in natural language. The application retrieves semantically relevant document sections and generates grounded responses using Large Language Models (LLMs).

This project demonstrates production-style AI engineering practices including:

- Modular backend architecture
- REST API development
- RAG pipelines
- Vector similarity search
- Embedding generation
- Source-grounded responses
- FastAPI deployment
- Streamlit frontend integration
- Structured logging
- Docker containerization

--------------------------------------------------------------------------------

## Key Features

### AI & RAG Capabilities

- PDF document ingestion
- Semantic chunking pipeline
- Embedding generation using SentenceTransformers
- Vector similarity search using FAISS
- Retrieval-Augmented Generation (RAG)
- Source-cited responses
- Industrial troubleshooting assistant
- Grounded LLM responses

--------------------------------------------------------------------------------

### Backend Engineering

- Production-style FastAPI architecture
- REST API endpoints
- Pydantic request/response validation
- Modular service layer
- Config-driven architecture
- Structured logging
- Environment variable management

--------------------------------------------------------------------------------

### Frontend

- Streamlit-based user interface
- PDF upload interface
- Interactive question-answer workflow
- Source display panel

--------------------------------------------------------------------------------

### Deployment & DevOps

- Docker support
- Docker Compose setup
- Environment-based configuration
- Git-friendly structure
- Production-ready architecture

--------------------------------------------------------------------------------

## System Architecture

PDF Documents
        ↓
PDF Processing (PyMuPDF)
        ↓
Text Chunking
        ↓
Embedding Generation
        ↓
FAISS Vector Database
        ↓
Semantic Retrieval
        ↓
Groq LLM API
        ↓
Grounded AI Response

--------------------------------------------------------------------------------

## Tech Stack

Backend            : FastAPI
Frontend           : Streamlit
LLM Provider       : Groq
Embedding Model    : SentenceTransformers
Vector Database    : FAISS
PDF Parsing        : PyMuPDF
AI Framework       : LangChain
Containerization   : Docker
Testing            : Pytest
Language           : Python 3.11

--------------------------------------------------------------------------------

## Project Structure

```text
industrial-maintenance-copilot/
│
├── app/
│   ├── api/
│   │   ├── routes/
│   │   │   ├── ask.py
│   │   │   ├── upload.py
│   │   │   └── health.py
│   │   │
│   │   └── dependencies.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── logger.py
│   │   └── security.py
│   │
│   ├── services/
│   │   ├── pdf_processor.py
│   │   ├── chunking.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   └── llm_service.py
│   │
│   ├── models/
│   │   ├── request_models.py
│   │   └── response_models.py
│   │
│   └── main.py
│
├── data/
├── vector_db/
├── tests/
│   ├── test_api.py
│   └── test_rag.py
│
├── frontend/
│   └── streamlit_app.py
│
├── assets/
│   ├── streamlit-ui.png
│   └── swagger-api.png
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .env
```
--------------------------------------------------------------------------------

## API Endpoints

### Health Check

GET /health

Response:

{
  "status": "healthy"
}

--------------------------------------------------------------------------------

### Upload Documents

POST /upload-documents

Supported File Types:

- PDF

Functionality:

- Extracts text
- Chunks content
- Generates embeddings
- Stores vectors in FAISS

--------------------------------------------------------------------------------

### Ask Questions

POST /ask

Request:

{
  "question": "What causes turbine overheating?"
}

Response:

{
  "answer": "Possible causes include lubrication failure and cooling blockage.",
  "sources": [
    "maintenance_manual.pdf (Page 12)"
  ]
}

--------------------------------------------------------------------------------

## Installation

### 1. Clone Repository

git clone <https://github.com/your-username/industrial-maintenance-copilot.git>

cd industrial-maintenance-copilot

--------------------------------------------------------------------------------

### 2. Create Virtual Environment

#### Windows

python -m venv venv

venv\Scripts\activate

#### Linux / MacOS

python -m venv venv

source venv/bin/activate

--------------------------------------------------------------------------------

### 3. Install Dependencies

pip install -r requirements.txt

--------------------------------------------------------------------------------

## Environment Variables

Create a .env file in the project root.

GROQ_API_KEY=your_groq_api_key

MODEL_NAME=llama-3.3-70b-versatile

VECTOR_DB_PATH=vector_db/faiss.index

CHUNK_SIZE=1000

CHUNK_OVERLAP=200

TOP_K=3

--------------------------------------------------------------------------------

## Running the Application

### Start Backend

uvicorn app.main:app --reload

Backend URL:

<http://127.0.0.1:8000>

Swagger Docs:

<http://127.0.0.1:8000/docs>

--------------------------------------------------------------------------------

### Start Frontend

streamlit run frontend/streamlit_app.py

Frontend URL:

<http://localhost:8501>

--------------------------------------------------------------------------------

## Docker Deployment

### Build Containers

docker-compose up --build

--------------------------------------------------------------------------------

## Example Workflow

### Step 1 — Upload Industrial Manual

Upload:

- Turbine manuals
- Compressor SOPs
- HVAC troubleshooting guides
- Maintenance procedures

--------------------------------------------------------------------------------

### Step 2 — Ask Questions

Example Queries:

What causes compressor overheating?

What are the maintenance execution steps?

What should be inspected during turbine vibration increase?

--------------------------------------------------------------------------------

### Step 3 — Receive Grounded Response

The system:

- retrieves relevant document sections
- generates grounded answers
- provides source citations

--------------------------------------------------------------------------------

## Production Engineering Features

- Modular architecture
- Separation of concerns
- Service-oriented backend design
- Environment-based configuration
- Structured logging
- Error handling
- Vector database persistence
- Source-grounded responses
- API-first development

--------------------------------------------------------------------------------

## Testing

Run unit tests:

pytest

--------------------------------------------------------------------------------

## Result / Output

### Streamlit Frontend

Production-style AI assistant interface for uploading industrial documents and performing contextual question answering using Retrieval-Augmented Generation (RAG).

<p align="center">
  <img src="assets/streamlit-ui.png" width="1000">
</p>

---

### Swagger API Documentation

Interactive FastAPI Swagger documentation showcasing production-ready REST API endpoints for document ingestion, querying, and health monitoring.

<p align="center">
  <img src="assets/swagger-api.png" width="1000">
</p>
--------------------------------------------------------------------------------

## Current Limitations

- Single-user local vector storage
- No authentication layer
- No chat memory/session management
- Local FAISS persistence only

--------------------------------------------------------------------------------

## Future Enhancements

### AI Improvements

- Hybrid search (BM25 + semantic)
- Reranking pipelines
- Metadata filtering
- Multi-document retrieval
- Conversational memory
- Evaluation framework

--------------------------------------------------------------------------------

### Engineering Improvements

- PostgreSQL integration
- Redis caching
- JWT authentication
- CI/CD pipelines
- Kubernetes deployment
- LangSmith tracing
- Async processing queues

--------------------------------------------------------------------------------

## Business Applications

This project can be adapted for:

- Industrial maintenance copilots
- SOP assistants
- Engineering knowledge systems
- Predictive maintenance support
- Manufacturing AI assistants
- Operations troubleshooting systems
- Technical documentation search

--------------------------------------------------------------------------------


### Author

Ritesh Ranjan

Data Science & AI Engineer

--------------------------------------------------------------------------------

### License

This project is licensed under the MIT License.
