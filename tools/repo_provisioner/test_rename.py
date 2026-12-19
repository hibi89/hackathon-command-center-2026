import json
import unittest
from unittest.mock import Mock, patch

import rename as r

REQ = dict(owner="hibi89", repository_id=17, approval="owner-approved-public-rename",
           **{"from": "Old", "to": "New"})
OLD = dict(id=17, full_name="hibi89/Old", owner={"login": "hibi89"},
           private=False, visibility="public", archived=False, disabled=False)
NEW = dict(OLD, full_name="hibi89/New")


class RenameTests(unittest.TestCase):
    def test_success(self):
        api = Mock(side_effect=[None, OLD, NEW, NEW])
        self.assertEqual(r.rename(REQ, api), "RENAMED")
        self.assertEqual([c.args for c in api.call_args_list],
                         [("New",), ("Old",), ("Old", {"name": "New"}), ("New",)])

    def test_retry(self):
        api = Mock(return_value=NEW)
        self.assertEqual(r.rename(REQ, api), "ALREADY_RENAMED")
        api.assert_called_once_with("New")

    def test_conflict(self):
        api = Mock(return_value=dict(NEW, id=25))
        with self.assertRaises(ValueError):
            r.rename(REQ, api)
        api.assert_called_once_with("New")

    def test_refuse_unsafe_source(self):
        for delta in [dict(id=42), dict(private=True), dict(visibility="private"),
                      dict(archived=True), dict(disabled=True), dict(owner={"login":"other"})]:
            api = Mock(side_effect=[None, dict(OLD, **delta)])
            with self.assertRaises(ValueError):
                r.rename(REQ, api)
            self.assertEqual(api.call_count, 2)

    def test_schema(self):
        for delta in [dict(owner="other"), dict(approval=""), dict(to="../new"),
                      dict(to="old"), dict(to=r.CENTRAL), dict(repository_id=True),
                      dict(private=False), {"from": r.CENTRAL}]:
            api = Mock()
            with self.assertRaises(ValueError):
                r.rename(dict(REQ, **delta), api)
            api.assert_not_called()
        with self.assertRaises(ValueError):
            json.loads('{"to":"x","to":"y"}', object_pairs_hook=r.unique)

    def test_failed_verification(self):
        with self.assertRaises(ValueError):
            r.rename(REQ, Mock(side_effect=[None, OLD, NEW, None]))

    def test_push(self):
        env = dict(BEFORE="a"*40, GITHUB_SHA="b"*40, GITHUB_REPOSITORY=r.OWNER+"/"+r.CENTRAL,
                   GITHUB_REF="refs/heads/"+r.BRANCH, GITHUB_EVENT_NAME="push",
                   GITHUB_ACTOR=r.OWNER, GITHUB_TRIGGERING_ACTOR=r.OWNER)
        with self.assertRaises(ValueError):
            r.read_push(dict(env, GITHUB_TRIGGERING_ACTOR="other"))
        change = "A\trequests/repo_rename/test.json"
        for bad in [change.replace("A","M"), change+"\nM\tfile", "A\tother.json"]:
            with patch.object(r.subprocess, "check_output", side_effect=["b"*40,"a"*40,bad]):
                with self.assertRaises(ValueError):
                    r.read_push(env)
        with patch.object(r.subprocess, "check_output", side_effect=["b"*40,"a"*40,change]), patch.object(r, "Path") as path:
            path.return_value.is_symlink.return_value = False
            path.return_value.stat.return_value.st_size = 100
            path.return_value.read_text.return_value = json.dumps(REQ)
            self.assertEqual(r.read_push(env), REQ)

    def test_missing_secret(self):
        with patch.dict(r.os.environ, {}, clear=True), self.assertRaises(ValueError):
            r.github("Old")
