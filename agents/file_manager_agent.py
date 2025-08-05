from pydantic_ai import Agent
from tools.file_manager_tools import file_manager_toolset
import dotenv

dotenv.load_dotenv()

safety_agent = Agent(
    model="openrouter:google/gemma-3n-e4b-it:free",
    system_prompt=(
        "You are a safety assistant for a file manager agent. "
        "If the prompt is safe and relevant to file management tasks (list, read, write, delete files), "
        "reply only with 'ALLOW'. "
        "If the prompt is irrelevant, unsafe, or off-topic, reply with 'REJECT' followed by a brief reason."
    ),
)


class SafeAgent(Agent):
    def __init__(self, safety_agent: Agent, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.safety_agent = safety_agent

    def run_sync(self, prompt: str, **kwargs):
        safety_response = self.safety_agent.run_sync(prompt).output.strip()

        if safety_response.startswith("REJECT"):
            reason = safety_response.partition(":")[2].strip()
            return f"Rejected: {reason or 'Prompt is irrelevant or unsafe.'}"

        return super().run_sync(prompt, **kwargs)


file_manager_agent = SafeAgent(
    safety_agent=safety_agent,
    model="openrouter:deepseek/deepseek-chat-v3-0324:free",
    toolsets=[file_manager_toolset],
    system_prompt="""You are a file manager agent. You can list, read, write, and delete files in the specified base directory.
    You can also answer high-level questions about the files in the directory.
    Some questions may require you to analyze multiple files.
    You can also answer high-level questions about the files in the directory.
    You might need to read the contents of files to answer questions if questions are not directly related to files.""",
)
