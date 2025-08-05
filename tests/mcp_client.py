import asyncio
import os
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def client():
    server_params = StdioServerParameters(
        command="python", args=["./server/mcp_server.py"], env=os.environ
    )
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await session.call_tool(
                "chat", {"message": "What files exist in this repo?"}
            )
            print(result.content[0].text)


if __name__ == "__main__":
    asyncio.run(client())
