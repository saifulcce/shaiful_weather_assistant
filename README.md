## Multi-Agent Weather Assistant

A Python weather assistant built with Google's Agent Development Kit (ADK) and Gemini. It asks for a city, researches current weather with Google Search, converts Fahrenheit to Celsius, and formats practical advice using `weather_assistant/advice.json`.

## The four agent modules
1. `weather_assistant/orchestrator.py` — asks for the city and starts the workflow.
2. `weather_assistant/weather_research_agent.py` — searches Google for current weather and a source.
3. `weather_assistant/temperature_agent.py` — converts the researched Fahrenheit temperature to Celsius with Python.
4. `weather_assistant/advice_agent.py` — loads `advice.json` and fills its JSON structure with weather advice.

The orchestrator runs the specialist agents in sequence: research → conversion → advice. `weather_assistant/__init__.py` is a package marker, not an additional agent.

## Requirements
- Python 3.10 or newer
- A Google AI Studio API key
- Internet access for Gemini and Google Search

## Install
From the project folder, create and activate a virtual environment, then install ADK:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install google-adk
```

Set your API key in PowerShell for the current terminal session:
```powershell
$env:GOOGLE_API_KEY = "YOUR_AI_STUDIO_API_KEY"
$env:GOOGLE_GENAI_USE_VERTEXAI = "FALSE"
```

Create an API key in [Google AI Studio](https://aistudio.google.com/app/apikey). Keep it private and do not add it to source files.

## Project Structure
```bash
weather_assistant_project/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── __init__.py
├── agent.py
├── orchestrator.py
├── weather_research_agent.py
├── temperature_agent.py
├── advice_agent.py
├── advice.json
└── Test/
    ├── Test-1_Valid City name.docx
    └── Test-2_Invalid City name.docx
```
    
## Start the weather assistant
Run from the project folder:
```powershell
adk web
```

Open the local URL printed by ADK, select `weather_assistant`, and enter a city such as `Boston, Massachusetts`. For a terminal chat, use:

**Workflow:**

<img width="300" height="200" alt="workflow jpg" src="https://github.com/user-attachments/assets/0c284c02-7079-40b7-b551-9f6c90db627f" />


