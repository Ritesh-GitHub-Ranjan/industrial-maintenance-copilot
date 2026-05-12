from fastapi import HTTPException


def validate_file_type(filename: str):
    if not filename.endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )