# Claude

## Claude Desktop and claude.ai

Settings → Connectors → **Add custom connector** → name `Diplomatica`, URL `https://diplomatica.io/mcp`. No sign-in. Then ask: *"I'm going to Japan from 28 December to 5 January. Which public holidays fall in my trip, what's the time difference, and which airports should I look at? Cite sources."*

## Claude Code

```bash
claude mcp add --transport http diplomatica https://diplomatica.io/mcp
```

## Claude API

[`travel_prep.py`](travel_prep.py) uses the API's MCP connector, so Claude calls the Diplomatica server directly and you write no tool code.

```bash
pip install anthropic
ant auth login            # or set ANTHROPIC_API_KEY
python travel_prep.py "Japan, 28 December to 5 January"
```

The two parts that connect it:

```python
mcp_servers=[{"type": "url", "url": "https://diplomatica.io/mcp", "name": "diplomatica"}],
tools=[{"type": "mcp_toolset", "mcp_server_name": "diplomatica"}],
```
