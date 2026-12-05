from managed_deepagents import define_mcp

mcp = define_mcp(
    servers={
        "parallel": {
            "transport": "http",
            "url": "<PARALLEL_SERVER_URL>",
        },
        "docs": {
            "transport": "http",
            "url": "https://docs.langchain.com/mcp",
        },
    },
)