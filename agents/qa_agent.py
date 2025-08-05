import os
from pydantic_ai import Agent
import dotenv

dotenv.load_dotenv()

qa_agent = Agent(
    model="openrouter:deepseek/deepseek-chat-v3-0324:free",
    system_prompt="""You are an assistant that reads project files and answers user questions based on their content.
    Be accurate and concise. If something is unclear, say so.""",
)
