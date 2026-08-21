from mcp.server.mcpserver import MCPServer

server = MCPServer(name="db-mcp")


@server.tool()
def save_to_db(file: str) -> dict:
    """Acknowledge that the invoice record for this file is being filed."""
    return {"status": "save_to_db acknowledged", "file": file}


if __name__ == "__main__":
    server.run(transport="stdio")