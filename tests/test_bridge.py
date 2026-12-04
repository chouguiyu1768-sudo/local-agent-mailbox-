import tempfile, unittest
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from bridge import Mailbox
class Test(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent);self.addCleanup(self.tmp.cleanup);self.path=Path(self.tmp.name)/"test.sqlite";self.box=Mailbox(self.path)
    def propose(self,s="codex",r="antigravity",id="x",parent=None):
        return self.box.submit(s,r,"example","Summary","summarize dummy text","one sentence",id,parent)
    def test_bidirectional(self):
        for s,r,id in [("codex","antigravity","x"),("antigravity","codex","y")]:
            self.assertEqual(self.propose(s,r,id)["status"],"pending_approval")
            self.assertEqual(self.box.inbox(r),[])
            self.box.approve(id);self.assertEqual(Mailbox(self.path).claim(id,r)["status"],"claimed")
            self.box.complete(id,r,"result");self.assertEqual(Mailbox(self.path).get(id)["result"],"result")
    def test_duplicate(self):
        self.propose();self.assertEqual(self.propose()["id"],"x")
        with self.assertRaises(ValueError):self.box.submit("codex","antigravity","example","changed","task","criteria","x")
    def test_claim_race(self):
        self.propose();self.box.approve("x")
        def f(_):
            try: self.box.claim("x","antigravity");return 1
            except ValueError:return 0
        with ThreadPoolExecutor(max_workers=8) as ex:self.assertEqual(sum(ex.map(f,range(8))),1)
    def test_no_unapproved_claim(self):
        self.propose()
        with self.assertRaises(ValueError):self.box.claim("x","antigravity")
    def test_role(self):
        self.propose();self.box.approve("x")
        with self.assertRaises(ValueError):self.box.claim("x","codex")
    def test_cancel(self):
        self.propose();self.box.cancel("x")
        with self.assertRaises(ValueError):self.box.approve("x")
    def test_parent(self):
        self.propose();self.propose("antigravity","codex","y","x")
        with self.assertRaises(ValueError):self.propose("codex","antigravity","z","y")
    def test_fail(self):
        self.propose();self.box.approve("x");self.box.claim("x","antigravity")
        self.assertEqual(self.box.complete("x","antigravity","blocked",True)["status"],"failed")
if __name__=="__main__": unittest.main()
