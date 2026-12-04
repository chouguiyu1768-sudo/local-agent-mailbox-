"""Local, human-approved task mailbox; no command execution."""
import argparse, json, sqlite3, time, uuid
from pathlib import Path
from contextlib import contextmanager
AGENTS=("codex","antigravity")
class Mailbox:
    def __init__(self, path):
        self.path=Path(path).expanduser().resolve()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS tasks(
              id TEXT PRIMARY KEY, sender TEXT NOT NULL, recipient TEXT NOT NULL,
              project TEXT NOT NULL, title TEXT NOT NULL, task TEXT NOT NULL,
              criteria TEXT NOT NULL, status TEXT NOT NULL, created REAL NOT NULL,
              updated REAL NOT NULL, result TEXT, parent TEXT)""")
    @contextmanager
    def connect(self):
        db=sqlite3.connect(self.path, timeout=15)
        db.row_factory=sqlite3.Row
        try:
            with db: yield db
        finally: db.close()
    def submit(self, sender, recipient, project, title, task, criteria, task_id=None, parent=None):
        if sender not in AGENTS or recipient not in AGENTS or sender==recipient: raise ValueError("different valid agents required")
        for x in (project,title,task,criteria):
            if not isinstance(x,str) or not x.strip() or len(x)>12000: raise ValueError("nonempty bounded text required")
        task_id=task_id or uuid.uuid4().hex
        now=time.time()
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            old=db.execute("SELECT * FROM tasks WHERE id=?",(task_id,)).fetchone()
            fields=(sender,recipient,project,title,task,criteria,parent)
            if old:
                if tuple(old[k] for k in ("sender","recipient","project","title","task","criteria","parent"))!=fields: raise ValueError("ID conflict")
                return dict(old)
            if parent:
                p=db.execute("SELECT * FROM tasks WHERE id=?",(parent,)).fetchone()
                if not p or p["parent"] or p["project"]!=project or p["recipient"]!=sender: raise ValueError("parent invalid or delegation depth exceeded")
            db.execute("INSERT INTO tasks VALUES(?,?,?,?,?,?,?,'pending_approval',?,?,NULL,?)",(task_id,sender,recipient,project,title,task,criteria,now,now,parent))
        return self.get(task_id)
    def get(self, task_id):
        with self.connect() as db:
            row=db.execute("SELECT * FROM tasks WHERE id=?",(task_id,)).fetchone()
            if not row: raise ValueError("unknown task")
            return dict(row)
    def inbox(self, recipient):
        if recipient not in AGENTS: raise ValueError("invalid agent")
        with self.connect() as db:
            return [dict(r) for r in db.execute("SELECT * FROM tasks WHERE recipient=? AND status IN ('approved','claimed') ORDER BY created LIMIT 50",(recipient,))]
    def transition(self, task_id, expected, status, recipient=None, result=None):
        if result is not None and (not isinstance(result,str) or len(result)>24000): raise ValueError("bounded result required")
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row=db.execute("SELECT * FROM tasks WHERE id=?",(task_id,)).fetchone()
            if not row or row["status"] not in expected or (recipient is not None and row["recipient"]!=recipient): raise ValueError("invalid transition")
            db.execute("UPDATE tasks SET status=?,updated=?,result=? WHERE id=?",(status,time.time(),result,task_id))
        return self.get(task_id)
    def approve(self, task_id): return self.transition(task_id,("pending_approval",),"approved")
    def claim(self, task_id, recipient): return self.transition(task_id,("approved",),"claimed",recipient)
    def complete(self, task_id, recipient, result, failed=False): return self.transition(task_id,("claimed",),"failed" if failed else "complete",recipient,result)
    def cancel(self, task_id): return self.transition(task_id,("pending_approval","approved","claimed"),"cancelled")
    def all(self):
        with self.connect() as db: return [dict(r) for r in db.execute("SELECT * FROM tasks ORDER BY created DESC LIMIT 100")]
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--db",required=True)
    s=p.add_subparsers(dest="cmd",required=True)
    x=s.add_parser("send")
    for a in ("sender","recipient","project","title","task","criteria"): x.add_argument("--"+a,required=True)
    x.add_argument("--id"); x.add_argument("--parent")
    for c in ("approve","cancel","status","claim","complete","fail"):
        x=s.add_parser(c); x.add_argument("id")
        if c in ("claim","complete","fail"): x.add_argument("--recipient",choices=AGENTS,required=True)
        if c in ("complete","fail"): x.add_argument("--result",required=True)
    x=s.add_parser("inbox");x.add_argument("--recipient",choices=AGENTS,required=True)
    s.add_parser("list");s.add_parser("health")
    a=p.parse_args(); m=Mailbox(a.db)
    if a.cmd=="send": out=m.submit(a.sender,a.recipient,a.project,a.title,a.task,a.criteria,a.id,a.parent)
    elif a.cmd in ("approve","cancel"): out=getattr(m,a.cmd)(a.id)
    elif a.cmd=="status": out=m.get(a.id)
    elif a.cmd=="inbox": out=m.inbox(a.recipient)
    elif a.cmd=="claim": out=m.claim(a.id,a.recipient)
    elif a.cmd in ("complete","fail"): out=m.complete(a.id,a.recipient,a.result,a.cmd=="fail")
    elif a.cmd=="list": out=m.all()
    else: out={"ok":True,"type":"local-mailbox","live_model_test":False}
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
