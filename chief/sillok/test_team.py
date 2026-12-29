"""Synthetic GitHub snapshots and temporary local books only."""
import base64
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

if __package__:
    from . import team
else:
    import team

a, db = team.a, team.db
A, B, C, D = (c * 40 for c in "abcd")
SOURCE = {"AXI": {"main": A}}


def heads(**branches):
    return [{"name": name, "commit": {"sha": sha}} for name, sha in branches.items()]


def comparison(parent, *shas, tag="Sillok: picasso demo-7 test evidence"):
    return {"status": "ahead", "total_commits": len(shas), "base_commit": {"sha": parent},
            "commits": [{"sha": sha, "commit": {"message": "hidden@example.org\n\n" + tag}}
                        for sha in shas]}


def fixture(branches, diff=None):
    return lambda path: branches if "/branches?" in path else diff


class Team(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.seed = db.init(self.home)

    def read(self, name="hq-03"):
        with db.opened(self.home) as book:
            return book.cases[name]

    def scan(self, sha, diff=None):
        return team.collect(self.home, fixture(heads(main=sha), diff), SOURCE)

    def test_first_run_and_no_repeat(self):
        self.assertEqual(self.scan(A)["added"], 0)
        self.assertEqual(self.scan(C, comparison(A, B, C))["added"], 2)
        self.assertEqual(self.scan(C)["unchanged"], 1)
        self.assertEqual(team.overview(self.home)["observations"], 2)
        self.assertEqual(len(team.overview(self.home, "demo-7")["work"]), 2)
        with db.opened(self.home) as book:
            self.assertNotIn("hidden@example.org", a.canonical(book.rows))
            self.assertEqual(book.stats()["eligible"]["train"], 0)

    def test_shared_sha_no_double_count(self):
        table = {"AXI": {"main": A, "other": A}}
        fetch = fixture(heads(main=B, other=B), comparison(A, B))
        self.assertEqual(team.collect(self.home, fetch, table)["added"], 1)
        self.assertEqual(team.overview(self.home)["tracked_refs"], 2)

    def test_bad_data_stays_pending(self):
        self.scan(A)
        for raw in [None, {}, comparison(C, B), comparison(A, C), comparison(A, B, B),
                    dict(comparison(A, B), status="diverged"), dict(comparison(A, B), total_commits=2)]:
            self.assertEqual(self.scan(B, raw)["unconfirmed"], ["AXI/main"])
        self.assertEqual(self.scan(B, comparison(A, B))["added"], 1)

    def test_outage_does_not_hide_other_sources(self):
        def fetch(path):
            if path.startswith("SMAX/"):
                raise OSError("private error text")
            return fixture(heads(main=B), comparison(A, B))(path)
        r = team.collect(self.home, fetch, dict(SOURCE, SMAX={"main": A}))
        self.assertEqual((r["added"], r["unconfirmed"]), (1, ["SMAX/main"]))
        self.assertNotIn("private error", a.canonical(r))

    def test_more_than_one_page(self):
        def fetch(path):
            return dict(comparison(A, B if path.endswith("page=1") else C), total_commits=2)
        self.assertEqual(len(team.commits(fetch, "AXI", A, C)), 2)

    def test_no_identity_from_repository_or_freeform_text(self):
        cases = ["", "Sillok: rum hq-03 pass verified", "Sillok: chief test test x@example.org",
                 "Sillok: edison q1 test risk\nSillok: peter q1 test risk"]
        for m in cases:
            self.assertEqual(team.declaration(m), ["unknown"] * 4)
        self.assertEqual(self.scan(B, comparison(A, B, tag=""))["unknown_member"], 1)
        self.assertEqual(team.overview(self.home)["unattributed"], 1)

    def test_all_member_labels(self):
        for who in a.MEMBERS:
            self.assertEqual(team.declaration(f"Sillok: {who} q1 hold scope")[0], who)
        self.assertNotIn("rum", a.MEMBERS)
        self.assertNotIn("RUM", team.sources())
        self.assertRaises(ValueError, team.collect, self.home, None, {"other": {"main": A}})

    def test_team_log_backup_restore(self):
        self.scan(B, comparison(A, B))
        back = db.snapshot(self.home, "backup")
        other = self.home / "restored"
        db.init(other, self.home / back["name"], back["tip"])
        self.assertEqual(team.overview(self.home), team.overview(other))
        self.assertEqual(team.collect(other, fixture(heads(main=B)), SOURCE)["added"], 0)

    def test_cannot_register_manual_chief_verdict(self):
        target = a.subject(self.read())
        proof = f"hibi89/RUM@{A}:reviews/RUM-0021.md#{target}"
        for actor in ("chief", "sherlock", "member", "rum"):
            e = dict(kind="review", id="review-1", case="hq-03", at="2026-12-29",
                     actor=actor, verdict="confirm", proof=proof, finding="synthetic")
            self.assertRaises(ValueError, db.record, self.home, e)
            self.assertRaises(ValueError, self._public_review, e)
        self.assertEqual(team.overview(self.home)["review_routing"]["hq-03"], "rum-only")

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
        self.assertEqual(self.read()["review"]["actor"], "rum")
        self.assertRaises(ValueError, db.snapshot, self.home, "train")
        self.assertRaises(ValueError, self.rum, marker)

    def test_chief_any_responsible_role(self):
        for key in ("actor", "owner", "reporter"):
            s = {"decision": {"actor": "edison", "owner": "peter"}, "outcome": {"actor": "gaudi"}}
            self.assertFalse(a.chief_case(s))
            if key == "reporter":
                s["outcome"]["actor"] = "chief"
            else:
                s["decision"][key] = "chief"
            self.assertTrue(a.chief_case(s))

    def test_watch_is_opt_in(self):
        with patch.object(team, "collect", return_value={"added": 0}) as collect, \
                patch.object(team.time, "sleep", side_effect=KeyboardInterrupt), \
                patch.object(team.sys, "argv", ["team.py", "--home", str(self.home), "watch", "--github"]), \
                patch("builtins.print"):
            self.assertEqual(team.cli(), {"watch": "stopped"})
            collect.assert_called_once()


if __name__ == "__main__":
    unittest.main()
