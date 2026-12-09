"""Agent 2: collect the city and coordinate the specialist agents."""

from google.adk.agents import Agent, SequentialAgent

from .advice_agent import advice_agent
from .temperature_agent import temperature_agent
from .weather_research_agent import weather_research_agent

MODEL = "gemini-3.5-flash"

weather_workflow = SequentialAgent(
    name="weather_workflow",
    description="Runs weather research, temperature conversion, and advice in order.",
    sub_agents=[weather_research_agent, temperature_agent, advice_agent],
)

orchestrator_agent = Agent(
    name="weather_orchestrator",
    model=MODEL,
    description="Collects the user's city and runs the weather specialist agents in order.",
    instruction=(
        "You are the weather assistant's orchestrator. Obtain a city from the user first. "
        "If none is provided, ask which city they want and wait for their answer. Accept a city with "
        "a state or country when available. Once you have the city, send the request with the city to "
        "weather_workflow. The workflow runs weather_researcher, temperature_converter, and weather_advisor "
        "in that order. After it finishes, present the advisor's JSON result. If the advisor says "
        "advice.json is missing, clearly tell the user that the template file must be added beside the Python files."
    ),
    sub_agents=[weather_workflow],
)

