from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    GROQ_API_KEY: str
    MODEL_NAME: str

    VECTOR_DB_PATH: str = "vector_db/faiss_index"

    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 100

    TOP_K: int = 3

    class Config:
        env_file = ".env"


settings = Settings()