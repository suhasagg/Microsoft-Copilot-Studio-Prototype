from mcp.server.fastmcp import FastMCP
mcp=FastMCP("enterprise-readonly")
@mcp.tool()
def health()->dict:return {"ok":True}
@mcp.tool()
def policy_info()->dict:return {"rule":"MCP tools are locally classified and still pass through the enterprise gateway"}
if __name__=="__main__":mcp.run()
