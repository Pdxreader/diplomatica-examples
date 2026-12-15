# CrewAI: cited market comparison crew

Two agents. The **analyst** pulls figures for two countries from the Diplomatica MCP server (`get_facts`), keeping each figure's period and source. The **writer** turns them into a market-entry brief with numbered citations.

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...          # or: export OPENAI_API_KEY=... MODEL=openai/gpt-5-mini
python market_comparison_crew.py "Mexico" "Vietnam"
```

Diplomatica itself needs no key. The connection is one line:

```python
from crewai.mcp import MCPServerHTTP
Agent(..., mcps=[MCPServerHTTP(url="https://diplomatica.io/mcp")])
```

Change the field list in the `collect` task to compare other things; `list_fields` shows all ~300 field keys.
