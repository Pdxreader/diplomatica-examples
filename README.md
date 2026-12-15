# Diplomatica examples: free, cited country data for AI agents

Starter templates that use the [Diplomatica Factbook](https://diplomatica.io), a free and open successor to the retired CIA World Factbook.

- **No Diplomatica API key, no sign-up, no billing.** The JSON API (`https://diplomatica.io/v1/`) and the MCP server (`https://diplomatica.io/mcp`) are open.
- **Every number comes with its year, source, license and a link**, so agents quote real figures instead of guessing. Sources include the World Bank, UN, IANA, OurAirports, Wikidata, U.S. and UK government data and the final CIA World Factbook.
- 261 countries, territories and oceans, around 300 fields, names in 9 languages.

You bring an LLM key only for the templates that use an LLM. Two of the n8n templates need no key at all.

| Template | What it does | Tools | Keys needed |
| --- | --- | --- | --- |
| [n8n: cited country comparison](n8n/) | Form with two countries in, side-by-side table with numbered sources out | n8n + JSON API | **None** |
| [CrewAI: market comparison crew](crewai/) | Analyst + writer agents produce a cited market-entry brief for two countries | CrewAI + MCP | LLM key |
| [LangChain: market comparison agent](langchain/) | Agent returns a structured (Pydantic) comparison where every figure has a period and source URL | LangChain + MCP | LLM key |
| [n8n: travel prep agent](n8n/) | Chat "Going to Japan 28 Dec to 5 Jan": currency, time difference, holidays during the trip, airports, leaders | n8n AI Agent + MCP | LLM key |
| [Claude: travel prep](claude/) | Same idea in 40 lines with the Claude API's MCP connector, plus Claude Desktop and Claude Code setup | Claude + MCP | Claude sign-in or key |
| [n8n: country change monitor](n8n/) | Daily Slack or Discord digest of new leaders, travel advisory changes and data updates for your watchlist | n8n + JSON API | **None** |
| [Notebooks](notebooks/) | Explore the open Parquet snapshot with pandas; call the API and MCP server from Python | Jupyter | **None** |

![A cited comparison of Japan and South Korea made by the n8n template](n8n/cited-comparison-result.png)

## Connect the MCP server anywhere

| Client | Setup |
| --- | --- |
| Claude Code | `claude mcp add --transport http diplomatica https://diplomatica.io/mcp` |
| Claude Desktop / claude.ai | Settings → Connectors → Add custom connector → `https://diplomatica.io/mcp` |
| Cursor, VS Code and other MCP clients | Add a remote (Streamable HTTP) server with URL `https://diplomatica.io/mcp` |
| LangChain | `MultiServerMCPClient({"diplomatica": {"url": "https://diplomatica.io/mcp", "transport": "streamable_http"}})` |
| CrewAI | `Agent(..., mcps=["https://diplomatica.io/mcp"])` |
| n8n | MCP Client Tool node, endpoint `https://diplomatica.io/mcp`, transport HTTP Streamable, authentication None |

**Install as a plugin.** This repo is also an agent plugin: `.cursor-plugin/plugin.json` plus `mcp.json` (and `.mcp.json` for the Open Plugins format) add the remote server, with no key, to Cursor and other clients that read plugins.

Tools: `search_countries`, `get_country`, `get_facts`, `rank_countries`, `list_fields`, `recent_changes`. Docs: <https://diplomatica.io/mcp-server/>.

## Data

- API docs: <https://diplomatica.io/data/> · OpenAPI: <https://diplomatica.io/v1/openapi.json>
- Open snapshot (CSV, JSONL, Parquet): [Hugging Face](https://huggingface.co/datasets/jedduffield/diplomatica-factbook) · [Kaggle](https://www.kaggle.com/datasets/gsegdmoney/diplomatica-factbook-open-country-facts) · DOI [10.5281/zenodo.24967034](https://doi.org/10.5281/zenodo.24967034)
- Change feed: <https://diplomatica.io/v1/monitor.json> (RSS: <https://diplomatica.io/world-monitor/feed.xml>)

Each fact keeps the license of its source (public domain, CC0, CC BY and a few others, all allowing commercial use). Please credit "Diplomatica Factbook (diplomatica.io)" and keep the `cite` text or link when you publish figures.

## Using these in a video or course

Go ahead. The templates are MIT licensed. If you'd like a field or endpoint that would make your demo easier, write to hello@diplomatica.io.
