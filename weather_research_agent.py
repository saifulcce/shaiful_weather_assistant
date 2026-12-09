"""Agent 3: research current weather with Google Search."""

from google.adk.agents import Agent
from google.adk.tools import google_search

MODEL = "gemini-3.5-flash"

weather_research_agent = Agent(
    name="weather_researcher",
    model=MODEL,
    description="Researches current weather for a city using Google Search.",
    instruction=(
        "Research the CURRENT weather for the city the user named, using Google Search. "
        "Find the current temperature in Fahrenheit, conditions, and when it was observed or reported. "
        "Prefer a reliable weather provider or official source. Return a concise report with the city, "
        "temperature in °F, conditions, observation time (or say unavailable), and a direct source URL. "
        "If sources disagree, say so and identify the source used. Never invent current conditions."
    ),
    tools=[google_search],
    output_key="weather_report",
)

