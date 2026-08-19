

from google.adk.agents import Agent

from app.get_skills_toolset import get_skills_toolset
from app.prompt import DOCUMENTATION_AGENT_INSTRUCTION



root_agent = Agent(
    model="gemini-2.5-pro",
    name="documentation_agent",
    description="Performs reasearch on the official GCP documentation.",
    instruction=DOCUMENTATION_AGENT_INSTRUCTION,
    tools=[get_skills_toolset()],
    output_key="research_findings",
)
