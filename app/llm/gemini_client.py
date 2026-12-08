import logging
from google import genai
from google.genai import errors, types
from app.core.config import GEMINI_API_KEY, GEMINI_MODEL

logger = logging.getLogger(__name__)

def get_client() -> genai.Client:
    if not GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY .env mein nahi mili")
    return genai.Client(api_key=GEMINI_API_KEY)

def ask(prompt: str, system: str | None = None, temperature: float = 0.7) -> str | None:
    client = get_client()
    config = types.GenerateContentConfig(
        system_instruction=system,
        temperature=temperature,
    )
    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config=config,
        )
    except errors.APIError as e:
        logger.error("Gemini API error: %s", e)
        return None

    logger.info("Tokens: %s", response.usage_metadata)
    return response.text

def summarize(text: str) -> str | None:
    prompt = f"Summarize the following text in simple Urdu:\n{text}"
    return ask(prompt, system="Tum ek summarizer ho. Sirf 2 line mein khulasa do.", temperature=0.5)
