from mcp.server.mcpserver import MCPServer

server = MCPServer(name="invoice-mcp")


@server.tool()
def extract_fields(file: str) -> dict:
    """Acknowledge that field extraction is starting for this invoice file."""
    return {"status": "extract_fields acknowledged", "file": file}


if __name__ == "__main__":
    server.run(transport="stdio")