from groq import Groq

from app.core.config import settings


client = Groq(api_key=settings.GROQ_API_KEY)


def generate_response(question: str, contexts):

    context_text = "\n\n".join(
        [context["text"] for context in contexts]
    )

    prompt = f"""
    You are an industrial maintenance AI assistant.

    Use ONLY the provided context.

    If answer is unavailable,
    say:
    "I could not find relevant information."

    Context:
    {context_text}

    Question:
    {question}
    """

    response = client.chat.completions.create(
        model=settings.MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content