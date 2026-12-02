from mcp.server.fastmcp import FastMCP
from design import get_design_tokens, get_components, validate_design

mcp = FastMCP('Design System MCP')
mcp.tool()(get_design_tokens)
mcp.tool()(get_components)
mcp.tool()(validate_design)

if __name__ == '__main__':
    mcp.run(transport='stdio')
