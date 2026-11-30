
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.langchain_tool import LangchainTool
from langchain_tavily import TavilySearch


# 1. Create the LangChan Tavily tool
tavily_search = TavilySearch(
    max_results=5,
    topic="general",
)

# Wrap it so ADK can use it
tavily_tool = LangchainTool(tool=tavily_search)

# 3. Give it to the agent like any other tool
root_agent = Agent(
    model=LiteLlm(
        model="groq/openai/gpt-oss-120b",
        extra_body={
                    "include_reasoning": False
                }
    ),
    name="root_agent",
    description="A helpful AI assistant with web search capabilities.",
    instruction="""
    You are a helpful AI assistant.

    You can answer general questions using your knowledge.


    Use the tavily_search tool when you need current information or need to verify facts.

    Summarize the search results clearly.
    Include source URLs when available.
    Do not invent information that is not supported by search results.
    """,
    tools=[tavily_tool],
)