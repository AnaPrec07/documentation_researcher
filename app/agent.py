
import datetime
from app.mcp_client import dev_knowledge_toolset
from google.adk.agents import Agent

from app.prompt import DOCUMENTATION_AGENT_INSTRUCTION

root_agent = Agent(
    model="gemini-2.5-pro",
    name="documentation_agent",
    description="Performs reasearch on the official GCP documentation.",
    instruction=DOCUMENTATION_AGENT_INSTRUCTION,
    tools=[dev_knowledge_toolset], 
    output_key="research_findings",
)
