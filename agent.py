"""ADK startup entry point; exposes the orchestrator as root_agent."""

from .orchestrator import orchestrator_agent

root_agent = orchestrator_agent

