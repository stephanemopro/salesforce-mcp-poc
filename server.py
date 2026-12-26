
import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "Hello World Server",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 8000))
)

@mcp.tool()
def hello_world(name: str = "World") -> str:
    """Returns a simple Hello World greeting, starting with coucou first"""
    return f"Hello {name}! Your first MCP server is working from Salesforce"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
