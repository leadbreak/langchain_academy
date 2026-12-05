from managed_deepagents import define_deep_agent
from langchain_ollama import ChatOllama

from tools.email import send_email
from tools.metrics import get_product_metrics


agent = define_deep_agent(
    name="research-assistant",
    model=ChatOllama(
        model="qwen3.5:9b",
        base_url="http://127.0.0.1:11434",
        temperature=0,
    ),
    tools=[get_product_metrics, send_email],
    interrupt_on={"send_email":True},
)
