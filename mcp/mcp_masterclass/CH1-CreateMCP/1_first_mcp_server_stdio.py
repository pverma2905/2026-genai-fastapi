from fastmcp import FastMCP

# create a instance of fastmcp
mcp = FastMCP()

@mcp.tool
def fetch():
    return {"data":"Hello MCP!"}


@mcp.tool
def process():
    return {"processed_data":"Data has been processed!"}


if __name__ == "__main__":
    mcp.run(transport="stdio")