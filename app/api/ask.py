from fastapi import APIRouter, Depends
from typing import Annotated

from sqlalchemy.orm import Session
from langchain_core.language_models import BaseChatModel

from app.schemas.ask import ChatRequest, ChatResponse
from app.services.chat import answer
from app.ai.llm import get_llm
from app.db.session import get_db


router = APIRouter()

@router.post("/ask")
def ask(
    payload: ChatRequest,
    llm: Annotated[BaseChatModel, Depends(get_llm)],
    db: Annotated[Session, Depends(get_db)],
):
    return ChatResponse(answer = answer(db, payload.question, llm))