from app.services.chunking import create_chunks


def test_chunking():

    docs = [
        {
            "page": 1,
            "text": "This is a test document." * 100
        }
    ]

    chunks = create_chunks(docs)

    assert len(chunks) > 0