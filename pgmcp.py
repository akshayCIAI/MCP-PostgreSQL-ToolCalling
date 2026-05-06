import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def call_postgres_mcp():
    # Launch YOUR Python FastMCP server (postgres_server.py)
    server_params = StdioServerParameters(
        command="python",
        args=["postgres_server.py"],
        env=None
    )

    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            # Optional: list tools exposed by the server
            tools = await session.list_tools()
            print("Available tools:", [tool.name for tool in tools.tools])

            # 1) Call list_tables
            print("\n--- Calling list_tables ---")
            result = await session.call_tool("list_tables", arguments={})
            if result.isError:
                print("Error from list_tables:", result.content)
            else:
                for content in result.content:
                    print(content.text)

            # 2) Call read_schema
            print("\n--- Calling read_schema ---")
            result = await session.call_tool("read_schema", arguments={})
            if result.isError:
                print("Error from read_schema:", result.content)
            else:
                for content in result.content:
                    print(content.text)

if __name__ == "__main__":
    asyncio.run(call_postgres_mcp())