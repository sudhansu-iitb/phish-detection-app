from google import genai
from config import MODEL_NAME

client = genai.Client()


def call_llm(prompt: str):
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return {
        "text": response.text,
        "usage": getattr(response, "usage_metadata", None)
    }