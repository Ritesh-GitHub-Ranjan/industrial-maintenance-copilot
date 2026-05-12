import os
import faiss
import numpy as np
import pickle

from app.core.config import settings


os.makedirs("vector_db", exist_ok=True)

dimension = 384


def store_embeddings(embeddings, metadata):

    embeddings = np.array(
        embeddings
    ).astype("float32")

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    faiss.write_index(
        index,
        settings.VECTOR_DB_PATH
    )

    with open(
        "vector_db/metadata.pkl",
        "wb"
    ) as f:

        pickle.dump(metadata, f)


def load_vector_store():

    index = faiss.read_index(
        settings.VECTOR_DB_PATH
    )

    with open(
        "vector_db/metadata.pkl",
        "rb"
    ) as f:

        metadata = pickle.load(f)

    return index, metadata