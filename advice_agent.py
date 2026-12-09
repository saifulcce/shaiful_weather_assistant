"""Agent 5: format practical weather advice using the user's advice.json template."""

import json
from pathlib import Path
from typing import Any

from google.adk.agents import Agent

MODEL = "gemini-3.5-flash"


def load_advice_template() -> dict[str, Any]:
    """Load advice.json placed beside this module by the project owner."""
    template_path = Path(__file__).with_name("advice.json")
    if not template_path.is_file():
        return {"error": "advice.json is not present beside advice_agent.py. Add the user's JSON template."}
    try:
        template = json.loads(template_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return {"error": f"advice.json is not valid JSON: {exc.msg}"}
    if not isinstance(template, dict):
        return {"error": "advice.json must contain a JSON object template."}
    return {"template": template}


advice_agent = Agent(
    name="weather_advisor",
    model=MODEL,
    description="Creates practical weather advice in the user's JSON template format.",
    instruction=(
        "First call load_advice_template to load the user's advice.json template. If it returns an error, "
        "return that error clearly and do not invent a substitute schema. Otherwise, use this weather "
        "research report: {weather_report}; and this conversion result: {temperature_conversion}. "
        "Fill the provided template while preserving its keys and structure, and return only valid JSON. "
        "Use null where weather data is unavailable. Keep advice sensible and age-appropriate. "
        "Never claim the source said something it did not."
    ),
    tools=[load_advice_template],
    output_key="weather_advice",
)

