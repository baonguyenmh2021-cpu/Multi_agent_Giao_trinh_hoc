"""Actual MCP SDK v1 stdio server. Read-only fixture; stdout reserved for protocol."""
from mcp.server.fastmcp import FastMCP
mcp=FastMCP('Policy Lab')
@mcp.tool()
def lookup_policy(topic:str)->str:
    if len(topic)>100:raise ValueError('topic too long')
    return {'refund':'Synthetic policy: refund within seven days.','login':'Synthetic policy: contact technical support.'}.get(topic,'No evidence')
if __name__=='__main__':mcp.run(transport='stdio')
