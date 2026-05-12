from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.core.config import settings


def create_chunks(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.CHUNK_SIZE,
        chunk_overlap=settings.CHUNK_OVERLAP
    )

    chunks = []

    for doc in documents:

        split_texts = splitter.split_text(doc["text"])

        for chunk in split_texts:

            chunks.append({
                "text": chunk,
                "page": doc["page"]
            })

    return chunks