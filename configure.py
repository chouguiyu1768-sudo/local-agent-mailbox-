import argparse,json,sys
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument("--db",required=True)
a=p.parse_args()
script=str(Path(__file__).resolve().with_name("mcp_server.py"))
db=str(Path(a.db).expanduser().resolve())
def args(role):return [script,"--db",db,"--role",role]
print("# Codex config.toml; merge into existing configuration")
print("[mcp_servers.agent_mailbox]")
print("command = "+json.dumps(sys.executable,ensure_ascii=False))
print("args = "+json.dumps(args("codex"),ensure_ascii=False))
print("# Antigravity mcp_config.json; merge into existing configuration")
print(json.dumps({"mcpServers":{"agent_mailbox":{"command":sys.executable,"args":args("antigravity")}}},indent=2,ensure_ascii=False))
