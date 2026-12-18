# Installing the Diplomatica Factbook MCP server

This is a hosted (remote) MCP server. There is nothing to clone, build or install, and it needs no API key or account.

- Transport: Streamable HTTP
- URL: `https://diplomatica.io/mcp`
- Authentication: none

Add it to the MCP settings file (for Cline, `cline_mcp_settings.json`):

```json
{
  "mcpServers": {
    "diplomatica": {
      "type": "streamableHttp",
      "url": "https://diplomatica.io/mcp",
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

Clients that use a different key for the transport can use `"type": "http"` or leave `type` out; the URL is all that matters.

To check it works, call `search_countries` with `{"query": "Japan"}`. It should return Japan with its id, capital and population.

All 16 tools are read-only: `search_countries`, `get_country`, `get_facts`, `rank_countries`, `list_fields`, `recent_changes`, `get_travel_advisories`, `get_advisory_history`, `get_advisory_alerts`, `get_holiday_calendar`, `is_working_day`, `add_working_days`, `count_working_days`, `get_local_time`, `get_food_trade`, `resolve_cia_factbook_link` (turns a dead cia.gov World Factbook link into the working page, with an archived copy and a citation). Every fact comes with its value, period, source, license and a link. Docs: https://diplomatica.io/mcp-server/
