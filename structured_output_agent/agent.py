from google.adk.agents.llm_agent import Agent
from pydantic import BaseModel, Field
from typing import Literal
from google.adk.models.lite_llm import LiteLlm

class Enquiry(BaseModel):
    name: str | None = Field(default=None, description="Students full name, propperly capitalized")
    email:str | None = Field(default=None, description="Email address exactly as written")
    intrested_in: list[Literal["GenAI", "Data Science", "MLOps", "Deep Learning", "Other"]] = Field(description="CampusX Courses the student is intrested in")
    budget_inr: int | None = Field(description="Total budget i rupees as a plain number. convert '15k' to 15000 ")

MODEL=LiteLlm(
    # model="groq/openai/gpt-oss-120b",
    model="nvidia_nim/minimaxai/minimax-m3.1-flash",
    
)


root_agent = Agent(
    name="enquiry_agent",
    model=MODEL,
    description='Extracts student enquiry details from message',
    instruction='Read the students message and extract their details' \
    'If something is not mentioned , leave it empty.' \
    'Never guess',
    output_schema=Enquiry,
    output_key='enquiry'
)
