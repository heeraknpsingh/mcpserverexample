"""Main entry point for running the MCP server."""

from mcpserver.deployment import mcp

def main():
    """Entry point for running the MCP server."""
    mcp.run()

if __name__ == "__main__":
    main()
