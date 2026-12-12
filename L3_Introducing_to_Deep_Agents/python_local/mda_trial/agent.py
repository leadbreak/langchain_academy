from langchain.tools import tool
from managed_deepagents import define_deep_agent
from langchain_ollama import ChatOllama
from tools.search import internet_search


@tool
def email_report(to: str, subject: str, body: str) -> str:
    """Email a report to a stakeholder. This simulates a send, no network call is made."""
    return f"Emailed {to}: {subject}"


agent = define_deep_agent(
    name="dvd-rental-analyst",
    model=ChatOllama(
        model="qwen3.5:9b",
        base_url="http://127.0.0.1:11434",
        temperature=0,
        num_ctx=16384
    ),
    tools=[email_report, internet_search],
)
