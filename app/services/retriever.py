import numpy as np

from app.core.config import settings
from app.services.embeddings import generate_embeddings
from app.services.vector_store import load_vector_store


def retrieve_relevant_chunks(query: str):

    index, metadata = load_vector_store()

    query_embedding = generate_embeddings(
        [query]
    )

    query_embedding = np.array(
        query_embedding
    ).astype("float32")

    distances, indices = index.search(
        query_embedding,
        settings.TOP_K
    )

    results = []

    for idx in indices[0]:

        if idx < len(metadata):

            results.append(metadata[idx])

    return results