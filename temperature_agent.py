"""Agent 4: convert the researched temperature using Python."""

from google.adk.agents import Agent

MODEL = "gemini-3.5-flash"


def fahrenheit_to_celsius(fahrenheit: float) -> dict[str, float]:
    """Convert Fahrenheit to Celsius, rounded to one decimal place."""
    return {"fahrenheit": fahrenheit, "celsius": round((fahrenheit - 32) * 5 / 9, 1)}


temperature_agent = Agent(
    name="temperature_converter",
    model=MODEL,
    description="Converts the researched Fahrenheit temperature to Celsius with Python.",
    instruction=(
        "Read this research report from session state: {weather_report}. "
        "Call fahrenheit_to_celsius with that exact numeric temperature. "
        "Return the original Fahrenheit value and converted Celsius value, with units. "
        "If no reliable Fahrenheit temperature was found, say conversion is unavailable; do not guess."
    ),
    tools=[fahrenheit_to_celsius],
    output_key="temperature_conversion",
)

