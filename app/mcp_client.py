
import datetime

from google.adk.agents import LlmAgent, LoopAgent

from google.genai import types as genai_types

from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset

from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams

dev_knowledge_toolset = MCPToolset(
    connection_params=StreamableHTTPConnectionParams(
        url="https://developerknowledge.googleapis.com/mcp",
        headers={
            "X-Goog-Api-Key": "AIzaSyBnwCUYBBkpfnorocmuBnC1lZUteTdCnUA"
        },  # pulled from Secret Manager at startup
        timeout=30,
    ),
)
