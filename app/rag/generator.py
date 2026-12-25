import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
NOT_FOUND = "Sorry, I could not find relevant information."


def generate_answer(query: str, context: list):
    """
    Generate an answer using retrieved document context.
    """

    if not context:
        return NOT_FOUND

    context_text = "\n".join(context)

    prompt = f"""You are an IT support assistant.
Answer the question using ONLY the documents below.
Reply in the same language as the question.
If the documents do not contain the answer, reply exactly: {NOT_FOUND}

Documents:
{context_text}

Question: {query}
"""

    try:
        client = genai.Client()
        response = client.models.generate_content(
            model=MODEL_NAME, contents=prompt
        )
        return response.text
    except Exception as error:
        print("Gemini error:", error)
        return "The AI service is not available right now. Please try again."