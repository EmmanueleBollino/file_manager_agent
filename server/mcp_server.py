from mcp.server.fastmcp import FastMCP, Context
from agents.file_manager_agent import file_manager_agent
from pydantic_ai.models.mcp_sampling import MCPSamplingModel
import dotenv

dotenv.load_dotenv()

server = FastMCP("File Manager Agent")


@server.tool()
async def chat(ctx: Context, message: str) -> str:
    """Chat with the file manager agent about files and their content."""
    result = await file_manager_agent.run(message)
    return result.output


if __name__ == "__main__":
    server.run()
