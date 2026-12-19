"""Owner-only, same-account public repository rename. No automatic redirects."""
import json
import os
import re
import subprocess
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener

OWNER = "hibi89"
CENTRAL = "hackathon-command-center-2026"
BRANCH = "kmong-productization"
PREFIX = "requests/repo_rename/"
SHA = re.compile("[a-f0-9]{40}")
NAME = re.compile("[A-Za-z0-9][A-Za-z0-9._-]{0,69}")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    result = dict(pairs)
    require(len(pairs) == len(result), "duplicate JSON key")
    return result


def validate(data):
    require(type(data) is dict and set(data) == {
        "owner", "repository_id", "from", "to", "approval"
    }, "invalid fields")
    require(data["owner"] == OWNER and data["approval"] == "owner-approved-public-rename",
            "missing owner approval")
    require(type(data["repository_id"]) is int and data["repository_id"] > 0, "invalid id")
    for key in ("from", "to"):
        name = data[key]
        require(isinstance(name, str) and NAME.fullmatch(name) and
                not name.lower().endswith((".git", ".")) and ".." not in name and
                name.lower() not in (CENTRAL, OWNER, OWNER + ".github.io"), "unsafe name")
    require(data["from"].lower() != data["to"].lower(), "unchanged or case-only rename")


def read_push(env):
    before, head = env["BEFORE"], env["GITHUB_SHA"]
    require(env["GITHUB_REPOSITORY"] == OWNER + "/" + CENTRAL and
            env["GITHUB_REF"] == "refs/heads/" + BRANCH and
            env["GITHUB_EVENT_NAME"] == "push" and
            env["GITHUB_ACTOR"] == env["GITHUB_TRIGGERING_ACTOR"] == OWNER,
            "owner push required")
    require(SHA.fullmatch(before) and SHA.fullmatch(head), "bad commit")
    def git(*args):
        return subprocess.check_output(["git", *args], text=True).strip()
    require(git("rev-parse", "HEAD") == head and git("show", "-s", "--format=%P", head) == before,
            "expected one non-merge commit")
    change = git("diff", "--no-renames", "--name-status", before, head)
    require(re.fullmatch("A\\t" + PREFIX + r"[a-z0-9][a-z0-9-]{3,79}\.json", change),
            "add only one new rename request")
    path = Path(change.split("\t")[1])
    require(not path.is_symlink() and path.is_file() and path.stat().st_size <= 2048,
            "invalid request file")
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    validate(data)
    return data


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def github(path, body=None):
    token = os.environ.get("REPO_RENAME_TOKEN")
    require(token, "REPO_RENAME_TOKEN is not configured")
    request = Request("https://api.github.com/repos/" + OWNER + "/" + path,
                      method="GET" if body is None else "PATCH",
                      data=None if body is None else json.dumps(body).encode(),
                      headers={"Authorization": "Bearer " + token,
                               "Accept": "application/vnd.github+json",
                               "Content-Type": "application/json"})
    try:
        with build_opener(NoRedirect).open(request, timeout=20) as response:
            require(response.status == 200, "unexpected GitHub response")
            return json.load(response)
    except HTTPError as error:
        if body is None and error.code == 404:
            return None
        raise ValueError(f"GitHub HTTP {error.code} for {path}") from None


def check(repo, name, rid):
    require(repo and repo["id"] == rid and repo["full_name"] == OWNER + "/" + name
            and repo["owner"]["login"] == OWNER and repo["private"] is False
            and repo["visibility"] == "public" and repo["archived"] is False
            and repo["disabled"] is False, "repository identity or status mismatch")


def rename(data, api):
    validate(data)
    old, new, rid = data["from"], data["to"], data["repository_id"]
    target = api(new)
    if target is not None:
        check(target, new, rid)
        return "ALREADY_RENAMED"
    check(api(old), old, rid)
    check(api(old, {"name": new}), new, rid)
    check(api(new), new, rid)
    return "RENAMED"


if __name__ == "__main__":
    item = read_push(os.environ)
    print(rename(item, github), "https://github.com/" + OWNER + "/" + item["to"])
