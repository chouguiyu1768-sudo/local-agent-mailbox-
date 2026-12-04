"""MCP stdio adapter, deliberately lacks approve/cancel or shell execution."""
import argparse
from mcp.server.fastmcp import FastMCP
from bridge import Mailbox, AGENTS
def build(db, role):
    box=Mailbox(db)
    server=FastMCP("local-agent-mailbox")
    @server.tool()
    def send_task(project:str, title:str, task:str, criteria:str, task_id:str="", parent:str="")->dict:
        """Propose a scoped project task to the other agent. Human approval required before execution."""
        peer=next(x for x in AGENTS if x!=role)
        return box.submit(role,peer,project,title,task,criteria,task_id or None,parent or None)
    @server.tool()
    def inbox()->list[dict]:
        """List approved incoming tasks."""
        return box.inbox(role)
    @server.tool()
    def claim(task_id:str)->dict:
        """Acknowledge an already approved task."""
        return box.claim(task_id,role)
    @server.tool()
    def report(task_id:str, result:str, failed:bool=False)->dict:
        """Submit factual result and test evidence; report blockers honestly."""
        return box.complete(task_id,role,result,failed)
    @server.tool()
    def status(task_id:str)->dict:
        """Read your own sent or received task."""
        row=box.get(task_id)
        if role not in (row["sender"],row["recipient"]): raise ValueError("not a participant")
        return row
    return server
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--db",required=True);p.add_argument("--role",choices=AGENTS,required=True)
    a=p.parse_args();build(a.db,a.role).run(transport="stdio")
