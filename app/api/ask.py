from fastapi import APIRouter, Depends
from langchain_google_genai import ChatGoogleGenerativeAI
from typing import Annotated

from app.schemas.ask import ChatRequest, ChatResponse
from main import answer
from app.ai.llm import get_llm


router = APIRouter()

@router.post("/ask")
def ask(
    payload: ChatRequest,
    llm: Annotated[ChatGoogleGenerativeAI, Depends(get_llm)],
):
    return ChatResponse(answer = answer(payload.question, llm))