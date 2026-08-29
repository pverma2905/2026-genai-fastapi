import os
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters, client

# Path to the MCP server script
mcp_server_script = os.path.join((os.path.dirname(os.path.abspath(__file__))),"1_first_mcpserver_stdio.py")
print(mcp_server_script)

# create server parameters
server_params = StdioServerParameters(
    command="python",
    args=[mcp_server_script],
    env={}
)

# create a client session