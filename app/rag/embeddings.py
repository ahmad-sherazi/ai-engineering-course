import logging
from google.genai import errors, types
from app.core.config import EMBEDDING_MODEL
from app.llm.gemini_client import get_client

logger = logging.getLogger(__name__)


def embed_texts(texts: list[str], task_type: str = "RETRIEVAL_DOCUMENT") -> list[list[float]] | None:
    client = get_client()
    try:
        response = client.models.embed_content(
            model=EMBEDDING_MODEL,
            contents=texts,
            config=types.EmbedContentConfig(task_type=task_type),
        )
    except errors.APIError as e:
        logger.error("Embedding API error: %s", e)
        return None
    return [emb.values for emb in response.embeddings]