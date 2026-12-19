
import os

from langchain_google_genai import ChatGoogleGenerativeAI
from functools import cache
from app.config import settings
from main import CHAT_MODEL

@cache
def get_llm():
    return ChatGoogleGenerativeAI(
        model=settings.chat_model, 
        api_key=settings.gemini_api_key,
        timeout=70,
        max_retries=0,
    )
