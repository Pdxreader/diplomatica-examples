"""Zero-key travel prep with the Claude API and the Diplomatica MCP server.

Claude connects to https://diplomatica.io/mcp itself (the API's MCP connector),
so there is no tool code to write and no Diplomatica key.

    pip install anthropic
    ant auth login            # or set ANTHROPIC_API_KEY
    python travel_prep.py "Japan, 28 December to 5 January"
"""

import os
import sys

import anthropic

MCP_URL = os.environ.get("DIPLOMATICA_MCP_URL", "https://diplomatica.io/mcp")

SYSTEM = (
    "You are a travel prep assistant. Use the Diplomatica tools for every fact: "
    "search_countries to find the country, get_country with categories ['travel'] for time "
    "zones and public holidays, and get_facts for economy.exchange_rates, "
    "transportation.major_airports, government.capital, people.languages and government.leaders. "
    "List the holidays that fall inside the trip. Give each figure its year and end with the "
    "source links. Never fill in a figure the tools did not return."
)

trip = " ".join(sys.argv[1:]) or "Japan, 28 December to 5 January"
client = anthropic.Anthropic()

with client.beta.messages.stream(
    model="claude-opus-5-5",
    max_tokens=16000,
    thinking={"type": "adaptive"},
    betas=["mcp-client-2025-11-20", "server-side-fallback-2026-07-01"],
    fallbacks="default",
    mcp_servers=[{"type": "url", "url": MCP_URL, "name": "diplomatica"}],
    tools=[{"type": "mcp_toolset", "mcp_server_name": "diplomatica"}],
    system=SYSTEM,
    messages=[{"role": "user", "content": f"I'm travelling to {trip}. What should I know?"}],
) as stream:
    message = stream.get_final_message()

if message.stop_reason == "refusal":
    sys.exit("Claude declined this request.")
print("".join(block.text for block in message.content if block.type == "text"))
