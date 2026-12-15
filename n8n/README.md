# n8n templates

Import: in n8n, open a new workflow, then **⋯ → Import from File** (or paste the JSON onto the canvas). Tested on n8n 2.50.

## 1. Cited country comparison (no keys)

[`1-cited-country-comparison.json`](1-cited-country-comparison.json)

Form → get the country list → match the typed names (any of 9 languages, or ISO codes) → get both countries' facts → build a table where every figure has its year and a numbered source → show it.

Click *Compare two countries* → *Test step*, fill in the form, and the result page opens. The *Build cited comparison* node also outputs `markdown`, `rows` and `sources`, so you can send the table to Slack, Notion or an LLM node that writes a brief on top of it.

![Result](cited-comparison-result.png)

## 2. Travel prep agent (MCP)

[`2-travel-prep-agent.json`](2-travel-prep-agent.json)

Chat Trigger → AI Agent with the **MCP Client Tool** pointed at `https://diplomatica.io/mcp` (HTTP Streamable, no authentication). Add a credential to the *Chat model* node; it ships with Anthropic Claude, and any chat model node works. Try: *"Going to Japan 28 December to 5 January"*.

For Telegram: swap the Chat Trigger for a Telegram Trigger and send the agent's `output` with a Telegram node.

## 3. Country change monitor (no keys)

[`3-country-change-monitor.json`](3-country-change-monitor.json)

Every morning: read the [World Monitor](https://diplomatica.io/world-monitor/) feed, keep the events for the countries in *Watchlist*, and post a digest to a Slack or Discord incoming webhook. Events include changes of head of state or government, US and UK travel advisory changes, and data refreshes. Nothing is posted on days with no changes.

Set in *Watchlist*: `countries` (comma-separated ids like `japan, south-korea`, or empty for all), `lookback_days`, `include_security` (sanctions events) and `webhook_url`.
