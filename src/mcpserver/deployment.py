#!/usr/bin/env python3
"""
Deployment module for FastMCP server tools.
Provides example tools for addition and multiplication.
"""
from mcp.server.fastmcp import FastMCP
# Initialize FastMCP server
mcp = FastMCP("DEMO MCP SERVER")
@mcp.tool()
async def add(a: float, b: float) -> str:
    """
    Add two numbers together
    Args:
        a: First number
        b: Second number
    Returns:
        Result as string
    """
    result = a + b
    return str(result)

@mcp.tool()
async def multiply(a: float, b: float) -> str:
    """
    Multiply two numbers together
    Args:
        a: First number
        b: Second number
    Returns:
        Result as string
    """
    result = a * b
    return str(result)
