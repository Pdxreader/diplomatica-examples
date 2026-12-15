"""Cited market comparison crew: two countries in, a sourced executive brief out.

Uses the free Diplomatica Factbook MCP server (https://diplomatica.io/mcp).
No Diplomatica API key, no sign-up. You only need a key for your LLM.

    pip install -r requirements.txt
    export ANTHROPIC_API_KEY=...        # or OPENAI_API_KEY with MODEL=openai/gpt-5-mini
    python market_comparison_crew.py "Mexico" "Vietnam"
"""

import os
import sys

from crewai import Agent, Crew, Task
from crewai.mcp import MCPServerHTTP

MCP_URL = os.environ.get("DIPLOMATICA_MCP_URL", "https://diplomatica.io/mcp")
MODEL = os.environ.get("MODEL", "anthropic/claude-opus-5-5")

diplomatica = MCPServerHTTP(url=MCP_URL, cache_tools_list=True)

analyst = Agent(
    role="Country data analyst",
    goal="Collect current, cited figures for {a} and {b}. Never guess a number.",
    backstory=(
        "You only report figures returned by the Diplomatica Factbook tools. "
        "Every figure keeps its period and its source, and you say when the two "
        "countries' figures come from different years."
    ),
    mcps=[diplomatica],
    llm=MODEL,
)

writer = Agent(
    role="Market entry briefing writer",
    goal="Turn the analyst's figures into a one-page brief a busy executive can act on.",
    backstory="You write plainly and keep every citation the analyst gives you.",
    llm=MODEL,
)

collect = Task(
    description=(
        "Use get_facts for {a} and {b} with these field keys: people.population, "
        "economy.gdp_nominal, economy.gdp_per_capita_ppp, economy.gdp_growth_real, "
        "economy.exchange_rates, people.life_expectancy, communications.internet_users, "
        "travel.utc_offset, transportation.major_airports, government.capital, "
        "government.leaders. Use search_countries first if a name doesn't match."
    ),
    expected_output=(
        "A table with one row per field: label, value for {a}, value for {b}, period "
        "of each, and the source and URL of each figure."
    ),
    agent=analyst,
)

brief = Task(
    description=(
        "Write an executive brief comparing {a} and {b} as markets: size, income, "
        "growth, connectivity, time zones and travel, and who leads each government. "
        "End with three takeaways. Put a numbered citation after every figure and "
        "list the sources (name, period, URL) at the end."
    ),
    expected_output="A Markdown brief under 400 words with numbered citations.",
    agent=writer,
    context=[collect],
)

if __name__ == "__main__":
    a, b = (sys.argv[1:3] + ["Japan", "South Korea"][len(sys.argv) - 1:])[:2]
    crew = Crew(agents=[analyst, writer], tasks=[collect, brief])
    print(crew.kickoff(inputs={"a": a, "b": b}))
