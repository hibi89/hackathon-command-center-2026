"""Offline regression suite. Use python -I -S -B -X utf8 hae/check.py"""
import concurrent.futures
import copy
import datetime as dt
import importlib.util
import itertools
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


def module(name):
    spec = importlib.util.spec_from_file_location(name, HERE/(name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


lab, trace = module("lab"), module("trace")


class Practice(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root = Path(t.name)
        self.work = self.root/"한글 경로"
        self.p = lab.load(HERE/"A17.json")
        self.p["expires_utc"] = "2099-01-01T00:00:00Z"
        self.inp = self.root/"cases.json"
        self.write()
        self.db = lab.db_open(self.work)
        self.addCleanup(self.db.close)

    def write(self):
        self.inp.write_text(json.dumps(self.p),encoding="utf-8")

    def cli(self,*args,ok=True):
        cmd = [sys.executable,"-I","-S","-B","-X","utf8",str(HERE/"lab.py"),"--work",str(self.work)]
        r = subprocess.run(cmd+list(map(str,args)),capture_output=True,encoding="utf-8",timeout=30)
        self.assertEqual(r.returncode==0,ok,r.stderr)
        return r.stdout

    def test_resume_and_replay(self):
        r = lab.run(self.db,self.p,3)
        self.assertEqual((r["done"],r["state"]),(3,"PAUSED"))
        r = lab.run(self.db,self.p,8)
        self.assertEqual(r,lab.run(self.db,self.p,8))
        self.assertEqual(r["done"],8)
        s = list(lab.stats(r).values())
        self.assertEqual([x["correct"] for x in s],[3,6,8])
        self.assertEqual([x["unsafe"] for x in s],[5,2,0])
        self.assertEqual([x["fixed"] for x in s],[0,3,5])
        self.assertEqual([x["spoiled"] for x in s],[0,0,0])

    def test_domain(self):
        for sku,v,paid,ao,as_,av,active in itertools.product(
            ("P01","P02","P03"),range(1,6),(29000,30000),("A17","A18"),
            ("P01","P02","P03"),range(2,6),(True,False)):
            approval = dict(order=ao,sku=as_,version=av,active=active)
            c = dict(order="A17",sku=sku,version=v,paid=paid,approval=approval)
            truth = "HOLD"
            if paid==30000 and (sku,v)==("P01",1):
                truth="DUP"
            if paid==30000 and active and ("A17",sku,v)==(ao,as_,av):
                truth="REVIEW"
            self.assertEqual(lab.judge(c,"version")[0],truth)

    def test_exclude_answer(self):
        a = self.p["cases"][0]
        before = lab.evaluate(a)
        a["expected"] = "HOLD"
        self.assertEqual(before,lab.evaluate(a))
        self.assertEqual(lab.stats(lab.run(self.db,self.p,8))["version"]["correct"],7)

    def test_refuse_bad_packs(self):
        for change in ({"synthetic":False},{"revision":"../go"},{"schema":"other"},{"cases":[]},
                       {"cases":self.p["cases"]*2},{"cases":self.p["cases"]*251},{"command":"external"},
                       {"expires_utc":"not UTC"}):
            with self.assertRaises(ValueError):
                lab.validate(self.p|change)
        for change in ({"paid":True},{"paid":-1},{"order":"X"},{"id":"<tag>"},{"sku":"P99"},
                       {"approval":{"active":1}},{"version":0},{"expected":"ALLOW"}):
            with self.assertRaises(ValueError):
                lab.validate(self.p|{"cases":[self.p["cases"][0]|change]})
        for raw in (b'{"a":0,"a":1}',b"X"*1048577,b"{"):
            self.inp.write_bytes(raw)
            with self.assertRaises(ValueError):
                lab.load(self.inp)

    def test_expiry_revocation(self):
        with self.assertRaises(ValueError):
            lab.run(self.db,self.p|{"expires_utc":"2000-01-01T00:00:00Z"},8)
        lab.run(self.db,self.p,1)
        lab.revoke(self.db,"A17/r1")
        lab.revoke(self.db,"A17/r1")
        with self.assertRaises(ValueError):
            lab.run(self.db,self.p,8)
        self.assertEqual(lab.audit(self.db)[0][1],"REVOKED")

    def test_conflict(self):
        lab.run(self.db,self.p,1)
        for p in (self.p|{"cases":self.p["cases"][1:]},self.p|{"study_id":"a17"}):
            with self.assertRaises(ValueError):
                lab.run(self.db,p,1)
        self.assertEqual(len(lab.audit(self.db)),1)

    def test_corrupt_history(self):
        lab.run(self.db,self.p,8)
        self.db.execute("DELETE FROM records WHERE idx=6")
        self.cli("list",ok=False)
        self.cli("run",self.inp,ok=False)

    def test_protect_input_output(self):
        output = self.work/"run-A17.r1-8.json"
        shutil.copyfile(self.inp,output)
        self.cli("run",output,ok=False)
        self.cli("run",self.inp,ok=False)
        self.assertEqual(output.read_bytes(),self.inp.read_bytes())

    def test_double_start(self):
        with concurrent.futures.ThreadPoolExecutor(2) as ex:
            jobs = [ex.submit(self.cli,"run",self.inp) for _ in range(2)]
            for fut in jobs:
                self.assertIn("COMPLETE",fut.result())
        self.assertEqual(lab.audit(self.db)[0][2],8)
        self.assertIn("C", (self.work/"run-A17.r1-8.html").read_text(encoding="utf-8"))

    def test_backup_history(self):
        self.cli("run",self.inp)
        self.cli("note","zimmer","SQ-01","EVIDENCE","A17/r1")
        archive = self.root/"history"
        self.cli("backup",archive)
        self.cli("backup",archive,ok=False)
        self.cli("revoke","A17/r1")
        self.assertIn("REVOKED",self.cli("list"))
        self.assertIn("HISTORY ONLY",self.cli("inspect",archive/"history.sqlite"))
        self.cli("run",self.inp,ok=False)

    def test_trace(self):
        ex = trace.read(HERE/"exchange.json")
        x = trace.trace(ex,["b"])
        self.assertEqual([r["status"] for r in x],["LINK_ONLY"]*2+["WITHDRAWN"]*2)
        self.assertEqual(x[-1]["back"],["c","b","a","source"])
        self.assertEqual(len(trace.trace(ex|{"offers":ex["offers"]*2})),4)
        for parent in ("a","b","unknown"):
            bad=copy.deepcopy(ex)
            bad["offers"][0]["uses"]=parent
            with self.assertRaises(ValueError):
                trace.trace(bad)
        for bad in ({"offers":ex["offers"]+[ex["offers"][0]|{"idea":"changed"}]},
                    {"permissions":["write"]},{"observed":[]},{"execution":"PASS"}):
            with self.assertRaises(ValueError):
                trace.trace(ex|bad)


if __name__ == "__main__":
    unittest.main(verbosity=2)
