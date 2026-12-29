"""Check separation of project records, the HQ decision archive and RUM."""
import base64
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

if __package__:
    from . import team
else:
    import team

a, db = team.a, team.db
A, B, C, D = (c * 40 for c in "abcd")


def heads(**branches):
    return [{"name": name, "commit": {"sha": sha}} for name, sha in branches.items()]


def note(case="hq-908", **changes):
    return dict(dict(id=case, case=case, actor="chief", kind="judgment", at="2026-12-29",
                     judgment="해당 적용을 보류한다.", reason="합성 자료에서 판본이 다르다.",
                     proof="fixture-A/r2"), **changes)


class Boundaries(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.seed = db.init(self.home)

    def read(self, name="hq-03"):
        with db.opened(self.home) as book:
            return book.cases[name]

    def test_history_pinned_and_project_changes_independent(self):
        rows = db.PUBLIC.read_bytes().splitlines(keepends=True)
        self.assertEqual(a.parse(rows[21])["sha256"], a.LEGACY_TIP)
        mirror = self.home / "sillok"
        mirror.mkdir()
        p = mirror / "public.jsonl"
        p.write_bytes(b"".join(rows))
        before = db.check_public(self.home)
        (self.home / "LOG.md").write_text("member log", encoding="utf-8")
        self.assertEqual(db.check_public(self.home), before)
        p.write_bytes(b"".join(rows[:21]))
        self.assertRaises(ValueError, db.check_public, self.home)

    def test_public_rejects_worker_logs_and_extra_fields(self):
        archive = a.load_public(db.PUBLIC)
        for e in (note(actor="picasso"), note(reason=""), note(proof=""),
                  note(work="member commit"), note(actor="rum"), note(case="project-01"),
                  db.read_event(db.HERE / "example-action.json"),
                  db.read_event(db.HERE / "example-decision.json")):
            self.assertRaises(ValueError, archive.append, e, public=True)
            self.assertRaises(ValueError, db.record, self.home, e)

    def test_no_work_events_after_legacy_prefix_even_if_rehashed(self):
        archive = a.load_public(db.PUBLIC)
        fake = db.read_event(db.HERE / "example-decision.json")
        self.assertRaises(ValueError, archive.append, dict(fake, visibility="public"))
        archive = a.Book().replay(a.canonical(r) for r in archive.rows)
        archive.append(dict(fake, visibility="public"))
        path = self.home / "altered.jsonl"
        path.write_bytes(db.encoding(archive.rows))
        self.assertRaises(ValueError, a.load_public, path)

    def test_minimal_judgment_is_not_a_directive_or_grant(self):
        r = db.record(self.home, note())
        self.assertTrue(r["inserted"])
        self.assertNotIn("directive", r)
        self.assertFalse(db.record(self.home, note())["inserted"])
        self.assertRaises(ValueError, db.record, self.home, note(id="changed"))
        self.assertRaises(ValueError, db.snapshot, self.home, "train")
        self.assertEqual(team.case_digest(self.home, "hq-908"), a.fingerprint(note()))

    def test_project_and_chief_never_sync_into_each_other(self):
        other = self.home / "separate"
        db.init(other, project=True)
        db.record(other, db.read_event(db.HERE / "example-decision.json"))
        self.assertRaises(ValueError, db.sync, other)
        self.assertRaises(ValueError, db.record, other, note())
        self.assertEqual(db.sync(self.home)["imported"], 0)
        with db.opened(self.home) as hq, db.opened(other) as project:
            self.assertNotIn("practice-01", hq.cases)
            self.assertEqual(list(project.cases), ["practice-01"])

    def test_existing_archive_upgrade_keeps_previous_22_rows(self):
        old = db.PUBLIC.read_bytes().splitlines(keepends=True)[:a.LEGACY_SIZE]
        path = self.home / "before.jsonl"
        path.write_bytes(b"".join(old))
        restored = self.home / "restored"
        db.init(restored, path, a.LEGACY_TIP)
        expected = len(db.PUBLIC.read_bytes().splitlines()) - a.LEGACY_SIZE
        self.assertEqual(db.sync(restored)["imported"], expected)
        with db.opened(restored) as book:
            self.assertEqual(db.encoding(book.rows[:a.LEGACY_SIZE]), b"".join(old))
            self.assertIn("judgment", book.cases["hq-08"])
            self.assertEqual(book.stats()["eligible"]["train"], 0)

    def test_rum_check_new_decision_read_only(self):
        tip = self.seed["tip"]
        target = team.case_digest(self.home, "hq-08")
        def fetch(path):
            if "branches?" in path:
                return heads(**{"review/hae-chief": B})
            return {"type": "file", "path": "reviews/RUM-9999.md", "encoding": "base64",
                    "content": base64.b64encode(("Sillok-Review: hq-08 " + target + " uncertain").encode()).decode()}
        result = team.rum_link(self.home, "hq-08", "RUM-9999", fetch)
        self.assertEqual(result["verdict"], "uncertain")
        with db.opened(self.home) as book:
            self.assertEqual(book.tip, tip)
            self.assertEqual(set(book.cases["hq-08"]), {"judgment"})

    def test_legacy_observations_replay_only(self):
        work = dict(kind="work", case="team-log", actor="scribe", at="2026-12-29",
                    proof="old", repo="SMAX", revision=A, member="unknown", phase="unknown",
                    basis="unknown", topic="unknown", id="old-1")
        old = {"seq": 1, "prev": a.ZERO, "event": work, "v": 1}
        row = dict(old, sha256=a.fingerprint(old))
        self.assertEqual(a.Book().replay([a.canonical(row)]).tip, row["sha256"])
        self.assertRaises(ValueError, db.record, self.home, work)
        self.assertRaises(ValueError, a.Book().append, work)

    def test_retired_polling_commands(self):
        for script, cmd in [("team.py","scan"), ("team.py","watch"),
                            ("sillok.py","watch"), ("sillok.py","capture")]:
            call = subprocess.run([sys.executable, str(db.HERE / script), "--home", str(self.home), cmd],
                                  timeout=5, capture_output=True)
            self.assertEqual(call.returncode, 2)
        with db.opened(self.home) as hq:
            self.assertEqual(hq.tip, self.seed["tip"])

    def test_new_public_judgment_and_offline_sync(self):
        path = self.home / "draft.jsonl"
        path.write_text(a.canonical(note()), encoding="utf-8")
        before = db.PUBLIC.read_bytes()
        self.assertRaises(ValueError, db.stage_public, self.home, path, self.seed["tip"], False)
        self.assertRaises(ValueError, db.stage_public, self.home, path, a.ZERO, True)
        result = db.stage_public(self.home, path, self.seed["tip"], True)
        candidate = self.home / result["candidate"]
        self.assertTrue(candidate.read_bytes().startswith(before))
        self.assertEqual(db.PUBLIC.read_bytes(), before)
        with patch.object(db, "PUBLIC", candidate):
            self.assertEqual(db.sync(self.home)["imported"], 1)
            self.assertEqual(db.sync(self.home)["imported"], 0)
            self.assertEqual(self.read("hq-908")["judgment"], note())

    def test_cannot_register_manual_chief_verdict(self):
        target = a.subject(self.read())
        proof = f"hibi89/RUM@{A}:reviews/RUM-0021.md#{target}"
        for actor in ("chief", "sherlock", "member", "rum"):
            e = dict(kind="review", id="review-1", case="hq-03", at="2026-12-29",
                     actor=actor, verdict="confirm", proof=proof, finding="synthetic")
            self.assertRaises(ValueError, db.record, self.home, e)
            self.assertRaises(ValueError, self._public_review, e)
        self.assertNotIn("review", self.read())

    def _public_review(self, e):
        a.load_public(db.PUBLIC).append(e, public=True)

    def rum(self, body):
        def fetch(path):
            if path == "RUM/branches?per_page=100":
                return heads(**{"review/hae-chief": B, "main": D})
            self.assertEqual(path, f"RUM/contents/reviews/RUM-0021.md?ref={B}")
            return {"type": "file", "path": "reviews/RUM-0021.md", "encoding": "base64",
                    "content": base64.b64encode(body.encode()).decode()}
        return team.rum_link(self.home, "hq-03", "RUM-0021", fetch)

    def test_wrong_review_scope_or_ambiguous(self):
        marker = f"Sillok-Review: hq-03 {a.subject(self.read())} confirm"
        for text in ("기초 대조 완료", marker.replace("hq-03", "hq-04"), marker + "\n" + marker,
                     marker.replace("confirm", "ok"), f"Sillok-Review: hq-03 {'f'*64} confirm"):
            self.assertRaises(ValueError, self.rum, text)
        self.assertNotIn("review", self.read())

    def test_external_reference_does_not_grant_use(self):
        marker = f"Sillok-Review: hq-03 {a.subject(self.read())} reject"
        self.assertEqual(self.rum(marker)["verdict"], "reject")
        self.assertNotIn("review", self.read())
        self.assertRaises(ValueError, db.snapshot, self.home, "train")
        with db.opened(self.home) as book:
            self.assertEqual(self.seed["tip"], book.tip)

    def test_chief_any_responsible_role(self):
        for key in ("actor", "owner", "reporter"):
            s = {"decision": {"actor": "edison", "owner": "peter"}, "outcome": {"actor": "gaudi"}}
            self.assertFalse(a.chief_case(s))
            if key == "reporter":
                s["outcome"]["actor"] = "chief"
            else:
                s["decision"][key] = "chief"
            self.assertTrue(a.chief_case(s))


if __name__ == "__main__":
    unittest.main()
