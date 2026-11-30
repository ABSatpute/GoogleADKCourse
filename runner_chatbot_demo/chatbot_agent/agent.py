from google.adk.agents.llm_agent import Agent
from typing import Literal
from pydantic import BaseModel, Field
from google.adk import Agent
from google.adk.models.lite_llm import LiteLlm

MODEL=LiteLlm(
    # model="groq/openai/gpt-oss-120b",
    model="nvidia_nim/minimaxai/minimax-m3.1-flash",
    
)
root_agent = Agent(
    model=MODEL,
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)