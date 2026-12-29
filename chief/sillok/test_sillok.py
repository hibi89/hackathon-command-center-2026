"""Only synthetic events and disposable homes. No connection to AXI or production."""
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

if __package__:
    from . import sillok as app
    from .annals import Book, canonical, load_public, parse
else:
    import sillok as app
    from annals import Book, canonical, load_public, parse

HERE = Path(__file__).resolve().parent


def decision(case="practice-01", **changes):
    e = app.read_event(HERE / "example-decision.json")
    return dict(dict(e, case=case, id=case + "-d", actor="picasso"), **changes)


def event(kind, case="practice-01", **changes):
    details = {
        "action": {"actor": "tester", "summary": "판본 차이만 표시", "artifacts": {}},
        "outcome": {"actor": "tester", "status": "pass", "observation": "보류 확인",
                    "calls": 0, "minutes": 3, "cost_krw": None},
        "review": {"actor": "lab-reviewer", "verdict": "confirm", "finding": "입력판 대조"},
        "challenge": {"actor": "reader", "reason": "새로운 반례"},
        "withdraw": {"actor": "owner", "reason": "근거 철회"},
        "grant": {"actor": "owner", "use": "train", "prompt": "승인 판본이 다르면?",
                  "target": "처리를 보류하고 맞는 판본의 근거를 확인한다.", "conditions": "가상 주문 대조만"},
    }
    return dict(dict(details[kind], kind=kind, case=case, id=case+"-"+kind, at="2026-12-29",
                     proof="synthetic/"+case+"/"+kind), **changes)


class Offline(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name) / "local"
        self.seed = app.init(self.home)

    def run_cli(self, *args, expect=0):
        proc = subprocess.run([sys.executable, "-X", "utf8", str(HERE / "sillok.py"),
                               "--home", str(self.home), *args], capture_output=True, encoding="utf-8")
        self.assertEqual(proc.returncode, expect, proc.stderr)
        if not expect:
            return json.loads(proc.stdout)

    def add(self, e, approved=False):
        return app.record(self.home, e, approved=approved)

    def prepare(self, case="practice-01", status="pass", visibility="synthetic", verdict="confirm"):
        self.add(decision(case, visibility=visibility))
        self.add(event("action", case))
        self.add(event("outcome", case, status=status))
        return self.add(event("review", case, verdict=verdict))["tip"]

    def grant(self, tip, case="practice-01", use="train"):
        return self.add(event("grant", case, checked_tip=tip, use=use), True)

    def test_seed_not_training(self):
        self.assertGreaterEqual(self.seed["cases"], 6)
        self.assertEqual(self.seed["eligible"], {"train": 0, "eval": 0, "memory": 0})
        self.assertFalse(app.check_public()["unlinked"])
        self.assertEqual(app.sync(self.home)["imported"], 0)
        self.assertRaises(ValueError, app.snapshot, self.home, "train")

    def test_cli_unicode_and_restart(self):
        path = str(HERE / "example-decision.json")
        self.assertIn("directive", self.run_cli("record", path))
        self.assertNotIn("directive", self.run_cli("record", path))
        self.run_cli("record", str(HERE / "example-action.json"))
        self.assertEqual(len(self.run_cli("timeline", "practice-01")), 2)
        self.run_cli("verify", "--tip", self.seed["tip"], expect=1)

    def test_two_writers_only_one_instruction(self):
        with ThreadPoolExecutor(2) as workers:
            results = list(workers.map(self.add, [decision(), decision()]))
        self.assertEqual(sum("directive" in x for x in results), 1)
        self.assertRaises(ValueError, self.add, decision(facts="changed"))

    def test_fail_closed(self):
        for field in ("delegated", "conflict", "evidence"):
            e = decision()
            e["gates"][field] = not e["gates"][field]
            self.assertRaises(ValueError, self.add, e)
            e["case"] = e["id"] = "hold-" + field
            e["mode"] = "hold"
            self.assertNotIn("directive", self.add(e))
            self.assertRaises(ValueError, self.add, event("action", e["case"]))

    def test_incomplete_or_sensitive(self):
        for bad in [decision(facts="test@example.org"), decision(facts="010-1234-5678"),
                    decision(proof="token=abc"), decision(extra="raw"), decision(facts=" "),
                    decision(gates={"delegated": 1}), decision(at="bad")]:
            self.assertRaises(ValueError, self.add, bad)
        self.assertRaises(ValueError, parse, '{"x":1,"x":2}')
        self.assertRaises(ValueError, self.add, event("action"))

    def test_wrong_actor_and_self_review(self):
        self.add(decision())
        self.assertRaises(ValueError, self.add, event("outcome"))
        self.assertRaises(ValueError, self.add, event("action", actor="other"))
        self.add(event("action"))
        self.assertRaises(ValueError, self.add, event("outcome", calls=-1))
        self.add(event("outcome"))
        for actor in ("picasso", "tester", "owner"):
            self.assertRaises(ValueError, self.add, event("review", actor=actor))
        self.assertRaises(ValueError, self.add, event("review", proof=event("outcome")["proof"]))
        self.assertRaises(ValueError, self.add, event("action", id="late"))

    def test_only_explicit_exact_grant(self):
        tip = self.prepare()
        self.assertRaises(ValueError, self.grant, self.seed["tip"])
        self.assertRaises(ValueError, self.add, event("grant", checked_tip=tip))
        self.assertRaises(ValueError, self.add, event("grant", actor="chief", checked_tip=tip), True)
        self.grant(tip)
        out = app.snapshot(self.home, "train")
        row = parse((self.home / out["name"]).read_text(encoding="utf-8"))
        self.assertEqual(row["output"], event("grant")["target"])
        self.assertFalse({"reason", "observation", "proof", "facts", "instruction", "actor"} & row.keys())
        self.assertEqual(self.run_cli("check-export", "train", out["name"]), out)
        self.assertEqual(self.run_cli("find", "판본"), [])

    def test_local_excluded(self):
        self.assertRaises(ValueError, self.grant, self.prepare(visibility="local"))
        self.assertRaises(ValueError, Book().append, decision(visibility="local"), public=True)

    def test_failed_only_as_eval_and_no_cross_split(self):
        tip = self.prepare(status="fail")
        self.assertRaises(ValueError, self.grant, tip)
        self.assertRaises(ValueError, self.grant, tip, use="memory")
        self.grant(tip, use="eval")
        out = app.snapshot(self.home, "eval")
        row = parse((self.home / out["name"]).read_text(encoding="utf-8"))
        self.assertNotIn("output", row)
        self.assertEqual(row["observed"], "fail")
        self.assertRaises(ValueError, self.grant, self.prepare("related"), "related", "train")

    def test_no_uncertain_examples(self):
        for key in ["unknown", "stopped", "reject", "uncertain"]:
            tip = self.prepare(key, status=key) if key in ("unknown", "stopped") else self.prepare(key, verdict=key)
            self.assertRaises(ValueError, self.grant, tip, key, "eval")

    def test_memory_and_withdraw(self):
        self.grant(self.prepare(), use="memory")
        self.assertEqual(len(self.run_cli("find", "판본")), 1)
        self.add(event("withdraw"))
        self.assertEqual(self.run_cli("find", "판본"), [])
        self.assertRaises(ValueError, self.add, event("action", id="again"))

    def test_challenge_and_replacement(self):
        self.grant(self.prepare())
        out = app.snapshot(self.home, "train")
        self.assertRaises(ValueError, self.add, decision("fixed", replaces="practice-01"))
        self.add(event("challenge"))
        self.assertRaises(ValueError, app.snapshot, self.home, "train", True, out["name"])
        self.assertTrue(self.add(decision("fixed", replaces="practice-01"))["inserted"])
        self.assertEqual(len(self.run_cli("timeline", "practice-01")), 6)

    def test_corrupted_export(self):
        self.grant(self.prepare())
        out = app.snapshot(self.home, "train")
        (self.home / out["name"]).write_bytes(b"bad")
        self.assertRaises(ValueError, app.snapshot, self.home, "train", True, out["name"])
        self.assertRaises(ValueError, app.snapshot, self.home, "train")

    def test_backup_roundtrip_and_truncation(self):
        self.add(decision())
        b = app.snapshot(self.home, "backup")
        p = self.home / b["name"]
        restored = self.home.parent / "new"
        self.assertEqual(app.init(restored, p, b["tip"])["tip"], b["tip"])
        self.assertRaises(FileExistsError, app.init, restored)
        lines = p.read_bytes().splitlines(keepends=True)
        for i, data in enumerate((lines[:-1], lines[::-1], lines + lines[-1:])):
            p.write_bytes(b"".join(data))
            self.assertRaises(ValueError, app.init, self.home.parent / str(i), p, b["tip"])
        lines[0] = lines[0].replace(b"chief", b"other")
        self.assertRaises(ValueError, Book().replay, lines)

    def test_public_updates_block_old_lesson(self):
        self.grant(self.prepare())
        public = load_public(app.PUBLIC)
        public.append(decision("extra", visibility="public"), public=True)
        with patch.object(app, "load_public", return_value=public):
            self.assertRaises(ValueError, app.snapshot, self.home, "train")
            self.assertEqual(app.sync(self.home)["imported"], 1)
            self.assertEqual(app.snapshot(self.home, "train")["rows"], 1)

    def test_local_changes_not_silent(self):
        root = self.home.parent / "mirror"
        root.mkdir()
        for f in ("LOG.md", "ORGANIZATION.md"):
            shutil.copyfile(app.ROOT / f, root / f)
        for folder in ("answers", "decisions", "sillok"):
            (root / folder).mkdir()
            for src in (app.ROOT / folder).glob("public.jsonl" if folder == "sillok" else "*.md"):
                shutil.copyfile(src, root / folder / src.name)
        f = root / "answers" / "20270101-case.md"
        f.write_text("do not import my text", encoding="utf-8")
        self.assertEqual(app.capture(self.home, root)["noticed"], 1)
        self.assertEqual(app.capture(self.home, root)["noticed"], 0)
        self.assertTrue(app.check_public(root)["unlinked"])
        self.assertNotIn("do not import", canonical(self.run_cli("timeline","scan")))
        f.unlink()
        self.assertEqual(app.capture(self.home, root)["noticed"], 1)

    def test_no_overwriting_history(self):
        with sqlite3.connect(self.home / "sillok.sqlite3") as db:
            self.assertRaises(sqlite3.IntegrityError, db.execute, "DELETE FROM events")
        self.assertRaises(ValueError, app.init, HERE / "private")
        with sqlite3.connect(self.home / "sillok.sqlite3") as db:
            db.execute("UPDATE head SET tip='wrong'")
        self.assertRaises(ValueError, app.record, self.home, decision())


    def trace(self):
        return app.tracked_action(self.home, case="practice-01", actor="tester", action_id="act-1",
                                  proof="synthetic/1", summary="합성 사본 대조")

    def test_record_before_and_after_call(self):
        self.add(decision())
        with self.trace():
            with app.opened(self.home) as b:
                self.assertEqual(b.stats()["unfinished"], ["act-1"])
            self.assertRaises(ValueError, self.add, event("outcome"))
        with self.assertRaises(ValueError), self.trace():
            self.fail("must not repeat")
        self.add(event("outcome"))
        rows = self.run_cli("timeline", "practice-01")
        self.assertEqual([e["kind"] for e in rows], ["decision", "start", "finish", "outcome"])

    def test_tracked_error_no_raw_data(self):
        self.add(decision())
        with self.assertRaises(RuntimeError), self.trace():
            raise RuntimeError("private data")
        events = self.run_cli("timeline", "practice-01")
        self.assertEqual(events[-1]["exit"], "error")
        self.assertNotIn("private data", canonical(events))
        self.assertRaises(ValueError, self.add, event("outcome"))
        self.add(event("outcome", status="fail"))

    def test_watch_and_withdraw_mid_call(self):
        self.add(decision())
        with self.trace():
            self.add(event("withdraw"))
        with app.opened(self.home) as b:
            self.assertEqual(b.stats()["unfinished"], [])
        with patch.object(app.time, "sleep", side_effect=KeyboardInterrupt), patch.object(
                sys, "argv", ["sillok.py", "--home", str(self.home), "watch"]):
            self.assertEqual(app.cli(), {"watch": "stopped"})

    def test_stage_public_does_not_publish(self):
        source = self.home / "candidate-events.jsonl"
        source.write_text(canonical(decision("new", visibility="public")), encoding="utf-8")
        before = app.PUBLIC.read_bytes()
        self.assertRaises(ValueError, app.stage_public, self.home, source, self.seed["tip"], False)
        r = app.stage_public(self.home, source, self.seed["tip"], True)
        self.assertEqual(r["new_events"], 1)
        self.assertTrue((self.home / r["candidate"]).read_bytes().startswith(before))
        self.assertEqual(app.PUBLIC.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
