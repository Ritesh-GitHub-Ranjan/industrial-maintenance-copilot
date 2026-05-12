from fastapi import APIRouter

from app.models.request_models import AskRequest
from app.models.response_models import AskResponse

from app.services.retriever import retrieve_relevant_chunks
from app.services.llm_service import generate_response


router = APIRouter()


@router.post("/ask", response_model=AskResponse)
async def ask_question(request: AskRequest):

    contexts = retrieve_relevant_chunks(
        request.question
    )

    answer = generate_response(
        request.question,
        contexts
    )

    sources = []

    for context in contexts:

        source = (
            f"{context['source']} "
            f"(Page {context['page']})"
        )

        sources.append(source)

    return AskResponse(
        answer=answer,
        sources=sources
    )