from enum import StrEnum
from google.genai import types
from google import genai
from langfuse import observe

from app.config import settings


class EmbeddingTaskType(StrEnum):
    RETRIEVAL_DOCUMENT = "RETRIEVAL_DOCUMENT"
    RETRIEVAL_QUERY = "RETRIEVAL_QUERY"
    
@observe()    
def embed(texts: list[str], task_type: EmbeddingTaskType) -> list[list[float]]:
        # Отфильтровать пустые строки, чтобы избежать ошибки API
    clean_texts = [t for t in texts if t and t.strip()]
    if not clean_texts:
        return []
    
    with genai.Client(api_key=settings.chat_model_api_key) as client:
        response = client.models.embed_content(
            model=settings.embedding_model,
            contents=texts,
            config=types.EmbedContentConfig(
                task_type=task_type,
                output_dimensionality=settings.embedding_dimensions
            )
        )
    
    return [embedding.values for embedding in response.embeddings]    
