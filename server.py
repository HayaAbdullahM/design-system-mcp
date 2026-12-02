from mcp.server.fastmcp import FastMCP
from design import get_design_tokens, get_components, validate_design, check_contrast, suggest_spacing

mcp = FastMCP('Design System MCP')
mcp.tool()(get_design_tokens)
mcp.tool()(get_components)
mcp.tool()(validate_design)
mcp.tool()(check_contrast)
mcp.tool()(suggest_spacing)

if __name__ == '__main__':
    mcp.run(transport='stdio')
