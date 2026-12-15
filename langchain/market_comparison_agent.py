"""Cited market comparison agent (LangChain + MCP).

Two countries in, a structured, cited comparison out. Every number comes from the
free Diplomatica Factbook MCP server, so the model can't make figures up.
No Diplomatica API key or sign-up. You only need a key for your LLM.

    pip install -r requirements.txt
    export ANTHROPIC_API_KEY=...        # or OPENAI_API_KEY with MODEL=openai:gpt-5-mini
    python market_comparison_agent.py "Mexico" "Vietnam"
"""

import asyncio
import os
import sys

from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from pydantic import BaseModel, Field

MCP_URL = os.environ.get("DIPLOMATICA_MCP_URL", "https://diplomatica.io/mcp")
MODEL = os.environ.get("MODEL", "anthropic:claude-opus-5-5")

SYSTEM = (
    "You compare countries for business readers. Get every figure from the Diplomatica "
    "tools (get_facts, get_country, search_countries). Never estimate or recall a number "
    "yourself. Keep each figure's period and source URL, and flag rows where the two "
    "countries' figures are from different years."
)


class Figure(BaseModel):
    value: str = Field(description="The value as returned, with its unit")
    period: str = Field(description="Year or date the figure describes")
    source_url: str = Field(description="The fact's diplomatica.io URL")


class Row(BaseModel):
    metric: str
    a: Figure
    b: Figure


class Comparison(BaseModel):
    countries: list[str]
    rows: list[Row]
    takeaways: list[str] = Field(description="Three short takeaways for a market-entry team")


async def compare(a: str, b: str) -> Comparison:
    client = MultiServerMCPClient({"diplomatica": {"url": MCP_URL, "transport": "streamable_http"}})
    tools = await client.get_tools()
    agent = create_agent(MODEL, tools, system_prompt=SYSTEM, response_format=Comparison)
    question = (
        f"Compare {a} and {b}: population, GDP, GDP per capita (PPP), real GDP growth, "
        "exchange rate, internet users, life expectancy, UTC offset, major airports, "
        "capital and current leaders."
    )
    result = await agent.ainvoke({"messages": [{"role": "user", "content": question}]})
    return result["structured_response"]


if __name__ == "__main__":
    a, b = (sys.argv[1:3] + ["Japan", "South Korea"])[:2]
    print(asyncio.run(compare(a, b)).model_dump_json(indent=2))
