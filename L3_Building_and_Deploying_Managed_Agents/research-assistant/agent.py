from managed_deepagents import define_deep_agent
from langchain_ollama import ChatOllama

from middleware.audit import log_tool_calls
from tools.metrics import get_product_metrics


agent = define_deep_agent(
    name="research-assistant",
    model=ChatOllama(
        model="qwen3.5:9b",
        base_url="http://127.0.0.1:11434",
        temperature=0,
    ),
    tools=[get_product_metrics],
    middleware=[log_tool_calls],
    subagents=[
        {
            "name": "researcher",
            "description": "Researches a topic in the background.",
            "system_prompt": "Research the topic and report your findings.",
            "async": True,
        },
    ],
)
