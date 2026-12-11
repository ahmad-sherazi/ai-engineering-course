import logging
from google import genai
from google.genai import errors, types
from app.core.config import GEMINI_API_KEY, GEMINI_MODEL
from pydantic import BaseModel, ValidationError

logger = logging.getLogger(__name__)

ROLE_MAP = {"user": "user", "assistant": "model"}


def get_client() -> genai.Client:
    if not GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY .env mein nahi mili")
    return genai.Client(api_key=GEMINI_API_KEY)

def to_gemini_contents(messages: list[dict]) -> list[types.Content]:
    return [
        types.Content(role=ROLE_MAP[m["role"]], parts=[types.Part(text=m["content"])])
        for m in messages
    ]

def _generate(
    contents: str | list[types.Content],
    system: str | None,
    temperature: float,
    schema: type[BaseModel] | None = None,
) -> str | None:
    client = get_client()
    config = types.GenerateContentConfig(
        system_instruction=system,
        temperature=temperature,
        response_mime_type="application/json" if schema else None,
        response_schema=schema,
    )
    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=contents,
            config=config,
        )
    except errors.APIError as e:
        logger.error("Gemini API error: %s", e)
        return None

    usage = response.usage_metadata
    if usage:
        logger.info(
            "Tokens: sawal=%s jawab=%s total=%s",
            usage.prompt_token_count,
            usage.candidates_token_count,
            usage.total_token_count,
        )
    return response.text

def ask(prompt: str, system: str | None = None, temperature: float = 0.7) -> str | None:
    return _generate(prompt, system, temperature)


def chat(messages: list[dict], system: str | None = None, temperature: float = 0.7) -> str | None:
    return _generate(to_gemini_contents(messages), system, temperature)

def count_tokens(contents: str | list[types.Content]) -> int | None:
    client = get_client()
    try:
        result = client.models.count_tokens(model=GEMINI_MODEL, contents=contents)
    except errors.APIError as e:
        logger.error("Token count error: %s", e)
        return None
    return result.total_tokens

def summarize(text: str) -> str | None:
    prompt = f"Summarize the following text in simple Urdu:\n{text}"
    return ask(prompt, system="Tum ek summarizer ho. Sirf 2 line mein khulasa do.", temperature=0.5)

def ask_structured(
    prompt: str,
    schema: type[BaseModel],
    system: str | None = None,
    temperature: float = 0.0,
) -> BaseModel | None:
    text = _generate(prompt, system, temperature, schema=schema)
    if not text:
        return None
    try:
        return schema.model_validate_json(text)
    except ValidationError as e:
        logger.error("Jawab schema par poora nahi utra: %s", e)
        return None

def _parse(text: str | None, schema: type[BaseModel]) -> BaseModel | None:
    if not text:
        return None
    try:
        return schema.model_validate_json(text)
    except ValidationError as e:
        logger.error("Jawab schema par poora nahi utra: %s", e)
        return None


def chat_structured(
    messages: list[dict],
    schema: type[BaseModel],
    system: str | None = None,
    temperature: float = 0.3,
) -> BaseModel | None:
    text = _generate(to_gemini_contents(messages), system, temperature, schema=schema)
    return _parse(text, schema)