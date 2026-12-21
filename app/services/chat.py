from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from sqlalchemy.orm import Session

from app.ai.prompts import SYSTEM_PROMPT
from app.services.knowledge import get_context

def answer(db: Session, question: str, llm: ChatGoogleGenerativeAI):
    context = get_context(db, question)
    print(f"Вопрос: {question}")
    print(f"Найдено фрагментов: {len(context)}")

    if not context:
        return "Извините, в базе данных нет ответа на ваш вопрос."

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "контекст: {context}. Вопрос: {question}")
    ])

    chain = prompt | llm
    return chain.invoke({"context": context, "question": question}).text

