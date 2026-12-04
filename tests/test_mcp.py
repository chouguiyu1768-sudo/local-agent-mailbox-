import unittest,tempfile,sys,asyncio
from pathlib import Path
from bridge import Mailbox
try:
    from mcp import ClientSession,StdioServerParameters
    from mcp.client.stdio import stdio_client
    HAS=True
except ImportError: HAS=False
@unittest.skipUnless(HAS,"install requirements for real MCP test")
class ProtocolTest(unittest.IsolatedAsyncioTestCase):
    async def test_both_directions(self):
        root=Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory(dir=root/"tests") as td:
            db=str(Path(td)/"mailbox.sqlite")
            owner=Mailbox(db)
            def params(role):return StdioServerParameters(command=sys.executable,args=[str(root/"mcp_server.py"),"--db",db,"--role",role])
            async with stdio_client(params("codex")) as (cr,cw):
                async with ClientSession(cr,cw) as c:
                    await c.initialize()
                    async with stdio_client(params("antigravity")) as (ar,aw):
                        async with ClientSession(ar,aw) as a:
                            await a.initialize()
                            for sender,receiver,role,tid in [(c,a,"antigravity","one"),(a,c,"codex","two")]:
                                r=await sender.call_tool("send_task",{"project":"demo","title":"Summarize","task":"Read dummy text","criteria":"one sentence","task_id":tid})
                                self.assertFalse(r.isError)
                                self.assertEqual(owner.get(tid)["status"],"pending_approval")
                                blocked=await receiver.call_tool("claim",{"task_id":tid})
                                self.assertTrue(blocked.isError)
                                owner.approve(tid)
                                self.assertFalse((await receiver.call_tool("claim",{"task_id":tid})).isError)
                                self.assertFalse((await receiver.call_tool("report",{"task_id":tid,"result":"Dummy summary"})).isError)
                                self.assertFalse((await sender.call_tool("status",{"task_id":tid})).isError)
                                self.assertEqual(owner.get(tid)["result"],"Dummy summary")
