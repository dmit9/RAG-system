from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from sqlalchemy.orm import Session

from app.ai.prompts import SYSTEM_PROMPT
from app.schemas.ask import ChatResponse
from app.services.knowledge import get_context

def answer(db: Session, question: str, llm: ChatGoogleGenerativeAI) -> ChatResponse:
    context = get_context(db, question)
    print(f"Вопрос: {question}")
    print(f"Найдено фрагментов: {len(context)}")

    if not context:
        return ChatResponse(
            answer="В базе знаний нет информации для ответа.",
            source_ids=[],
            needs_human_support=True,
        )

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "контекст: {context}. Вопрос: {question}")
    ])

    llm = llm.with_structured_output(ChatResponse)

    chain = prompt | llm
    return chain.invoke({"context": context, "question": question})

def answer_stream(db: Session, question: str, llm: ChatGoogleGenerativeAI) -> ChatResponse:
    context = get_context(db, question)
    print(f"Вопрос: {question}")
    print(f"Найдено фрагментов: {len(context)}")

    if not context:
        yield "В базе знаний нет информации для ответа."
        return

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "контекст: {context}. Вопрос: {question}")
    ])

    chain = prompt | llm
 
    chain = prompt | llm
        
    for chunk in chain.stream({"context": context, "question": question}):
        yield chunk.text
        