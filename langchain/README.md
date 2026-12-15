# LangChain: cited market comparison agent

A LangChain agent with the Diplomatica MCP tools and a Pydantic `response_format`, so the result is structured data where every figure carries its period and source URL.

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...          # or: export OPENAI_API_KEY=... MODEL=openai:gpt-5-mini
python market_comparison_agent.py "Mexico" "Vietnam"
```

The connection:

```python
from langchain_mcp_adapters.client import MultiServerMCPClient
client = MultiServerMCPClient({"diplomatica": {"url": "https://diplomatica.io/mcp", "transport": "streamable_http"}})
tools = await client.get_tools()
```

The same tools work in LangGraph (`create_react_agent`) or any LangChain chain.
