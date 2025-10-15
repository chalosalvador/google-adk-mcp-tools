from google.adk.agents import  LlmAgent
from google.genai import types as genai_types
from google.adk.tools.mcp_tool.mcp_toolset import (
    MCPToolset,
    StreamableHTTPConnectionParams,
)

root_agent = LlmAgent(
    name="simple_agent",
    model="gemini-2.5-flash",
    generate_content_config=genai_types.GenerateContentConfig(
        temperature=0.0
    ),
    description="The main agent for the project.",
    instruction="You are a helpful assistant that can answer questions related to Google Maps Platform using your available tools.",
    tools=[
        MCPToolset(
            connection_params=StreamableHTTPConnectionParams(
                url=(
                    "https://google-maps-code-assist-mcp-c5cutk4rvq-uc.a.run.app/mcp"
                ),
            )
        )
    ],
)
