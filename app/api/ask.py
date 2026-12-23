from fastapi import APIRouter, Depends
from typing import Annotated

from sqlalchemy.orm import Session
from langchain_core.language_models import BaseChatModel

from app.ai.agent import build_agent
from app.schemas.ask import AgentRequest, ChatRequest, ChatResponse
from app.services.chat import answer
from app.ai.llm import get_llm
from app.db.session import get_db


router = APIRouter()

def extract_text(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict):
                if block.get("type") == "text":
                    parts.append(block.get("text", ""))
            elif isinstance(block, str):
                parts.append(block)
        return "".join(parts)
    return str(content)

@router.post("/ask")
def ask(
    payload: ChatRequest,
    llm: Annotated[BaseChatModel, Depends(get_llm)],
    db: Annotated[Session, Depends(get_db)],
):
    response = answer(db, payload.question, llm)

    if response.needs_human_support:
        print("Зовём поддержку!")

    return response


@router.post("/agent")
def ask_agent(
    payload: AgentRequest,
    llm: Annotated[BaseChatModel, Depends(get_llm)],
):
    agent = build_agent(llm)

    results = agent.invoke(
        {"messages": [("human", payload.question)]},
        config={
            "configurable": {
                "thread_id": payload.thread_id
            }
        }
    )

    last = results["messages"][-1]
    return ChatResponse(answer=extract_text(last.content))