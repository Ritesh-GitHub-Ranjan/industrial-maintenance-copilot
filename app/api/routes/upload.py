import os

from fastapi import APIRouter, UploadFile, File

from app.core.security import validate_file_type
from app.core.logger import logger

from app.services.pdf_processor import extract_text_from_pdf
from app.services.chunking import create_chunks
from app.services.embeddings import generate_embeddings
from app.services.vector_store import store_embeddings


router = APIRouter()


@router.post("/upload-documents")
async def upload_documents(
    file: UploadFile = File(...)
):

    validate_file_type(file.filename)

    file_path = f"data/{file.filename}"

    os.makedirs("data", exist_ok=True)

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    logger.info(f"Uploaded: {file.filename}")

    documents = extract_text_from_pdf(file_path)

    chunks = create_chunks(documents)

    texts = [chunk["text"] for chunk in chunks]

    embeddings = generate_embeddings(texts)

    metadata = []

    for chunk in chunks:

        metadata.append({
            "text": chunk["text"],
            "page": chunk["page"],
            "source": file.filename
        })

    store_embeddings(embeddings, metadata)

    return {
        "message": "Documents processed successfully.",
        "chunks": len(chunks)
    }