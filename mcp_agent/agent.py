from pathlib import Path
from google.adk.models.lite_llm import LiteLlm
from google.adk.agents.llm_agent import Agent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import ( 
    StdioConnectionParams, StreamableHTTPConnectionParams,)
from mcp import StdioServerParameters
from dotenv import load_dotenv
import os

load_dotenv()
github_token = os.getenv("GITHUB_TOKEN")
if not github_token:
    raise ValueError("Add GITHUB_TOKEN to your .env file.")


folder = Path(__file__).parent.joinpath("files").resolve()
folder.mkdir(exist_ok=True)

MODEL=LiteLlm(
    # model="groq/openai/gpt-oss-120b",
    model="nvidia_nim/minimaxai/minimax-m3.1-flash",
    
)


root_agent = Agent(
    model=MODEL,
    name="github_publisher",
    instruction=f"""
    You have aceess to filesyste and github MCP servers.
    Use their tools to manage local files and handle github workflows.
    Local files are located in {folder}. Use absolute paths for filessystem operations.""",
    tools=[
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="npx",
                    args=["-y",
                          "@modelcontextprotocol/server-filesystem",
                          str(folder)
                          ],
                )
            )
        ),

        # Github MCP Server
        McpToolset(
            connection_params=StreamableHTTPConnectionParams(
                url="https://api.githubcopilot.com/mcp/",
                headers={
                    "Authorization":f"Bearer {github_token}",
                }
            )
        )
    ] 
)