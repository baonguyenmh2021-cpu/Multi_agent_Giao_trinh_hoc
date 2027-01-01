import sys
from pathlib import Path
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
import anyio
async def demo():
    params=StdioServerParameters(command=sys.executable,args=[str(Path(__file__).with_name('mcp_server.py'))])
    async with stdio_client(params) as (r,w):
        async with ClientSession(r,w) as session:
            await session.initialize();tools=await session.list_tools()
            assert [t.name for t in tools.tools]==['lookup_policy']
            result=await session.call_tool('lookup_policy',{'topic':'refund'})
            assert not result.isError
            return ''.join(x.text for x in result.content if hasattr(x,'text'))
if __name__=='__main__':print(anyio.run(demo))
