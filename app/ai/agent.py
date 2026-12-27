from langchain_core.language_models import BaseChatModel
from langchain.tools  import tool, ToolRuntime
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents.structured_output import ToolStrategy

from app.ai.prompts import AGENT_SYSTEM_PROMPT
from app.db.session import SessionLocal
from app.repositories.support_tickets import save_ticket
from app.schemas.ask import AgentResponse
from app.services.knowledge import get_context
from app.services.billing import read_subscription, read_payment_history

memory_saver = InMemorySaver()

BILLING_ID = "demo-billing-1"

@tool
def create_support_ticket(description: str, runtime: ToolRuntime):
    """Creates a support ticket with a description of the user's issue"""
    thread_id = runtime.config["configurable"]["thread_id"]

    with SessionLocal.begin() as db:
        ticket_id = save_ticket(db, thread_id, description)
    
    return {"ticket_id": ticket_id}    

@tool
def get_subscription():
    """Returns the pricing plan, subscription status, and billing account identifier"""
    return read_subscription()

@tool
def get_payment_history(billing_id: str):
    """Returns payments for billing_account_id from the result of get_subscription"""
    return read_payment_history(billing_id)

@tool
def search_base(question: str):
    """Searches for documents using vector search based on the user's query. Call this tool before responding to the user."""
    with SessionLocal() as db:
        return get_context(db, question)

def build_agent(llm: BaseChatModel):
    return create_agent(
        model=llm,
        tools=[search_base, get_subscription, get_payment_history, create_support_ticket],
        system_prompt=AGENT_SYSTEM_PROMPT,
        checkpointer=memory_saver,
        response_format=ToolStrategy(AgentResponse)
    )