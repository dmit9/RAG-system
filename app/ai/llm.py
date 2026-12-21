
import os

from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel
from functools import cache
from app.config import settings


@cache
def get_llm() -> BaseChatModel:
    return init_chat_model(
        model=settings.chat_model, 
        model_provider=settings.chat_model_provider,
        api_key=settings.chat_model_api_key,
        timeout=70,
        max_retries=0,
    )
