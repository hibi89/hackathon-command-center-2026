"""IL LABS local team log. Explicit public read access, no credentials or remote writes."""
import argparse
import base64
import binascii
from datetime import datetime
from http.client import HTTPException
import os
from pathlib import Path
import re
import sqlite3
import sys
import time
import urllib.request

if __package__:
    from . import annals as a, sillok as db
else:
    import annals as a
    import sillok as db

SOURCES = Path(__file__).with_name("sources.json")
LIMIT = 4 * 1024 * 1024
ALLOWED = {"AXI", "DECALCO-LOGICAL", "IL-LABS", "IL-LABS-Academy", "IL-LABS-Design-Research",
           "IL-LABS-Physical-Intelligence", "IL-LABS-PICASSO", "IL-LABS-Quality-Engine",
           "IL-LABS-VOICE", "SMAX", "hackathon-command-center-2026", "test-lab"}
ERRORS = (OSError, HTTPException, ValueError, TypeError, KeyError, AttributeError, IndexError, RecursionError, OverflowError)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def github(path):
    url = "https://api.github.com/repos/hibi89/" + path
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               "User-Agent": "IL-LABS-local-sillok"})
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=15) as response:
        data = response.read(LIMIT + 1)
    a.require(len(data) <= LIMIT, "response too large")
    return a.parse(data.decode("utf-8"))


def sources():
    table = a.parse(SOURCES.read_text(encoding="utf-8"))
    a.require(set(table) <= ALLOWED and table, "unknown source")
    for refs in table.values():
        a.require(refs and all(re.fullmatch(r"[a-z0-9][a-z0-9./_-]{0,120}", b)
                               and a.GIT_SHA.fullmatch(s) for b, s in refs.items()), "bad baseline")
    return table


def now():
    return datetime.now(db.KST).isoformat(timespec="seconds")


def declaration(message):
    """Accept exactly one strict tag. Never persist free text or infer identities."""
    tags = [x for x in message.splitlines() if x.lower().startswith("sillok:")]
    if len(tags) == 1:
        parts = tags[0].split()
        if (len(parts) == 5 and parts[0] == "Sillok:" and parts[1] in a.MEMBERS
                and a.ID.fullmatch(parts[2]) and not a.SENSITIVE.search(parts[2])
                and parts[3] in a.PHASES and parts[4] in a.BASES):
            return parts[1:]
    return ["unknown"] * 4


def commits(fetch, repo, old, new):
    a.require(repo in ALLOWED and a.GIT_SHA.fullmatch(old) and a.GIT_SHA.fullmatch(new),
              "unapproved source")
    rows, seen, total = [], set(), None
    for page in range(1, 11):
        raw = fetch(f"{repo}/compare/{old}...{new}?per_page=100&page={page}")
        a.require(raw["status"] == "ahead" and raw["base_commit"]["sha"] == old,
                  "unrelated or rewritten history")
        if total is None:
            total = raw["total_commits"]
        a.require(type(total) is int and 0 < total <= 1000 and total == raw["total_commits"]
                  and raw["commits"], "incomplete comparison")
        for item in raw["commits"]:
            sha = item["sha"]
            a.require(a.GIT_SHA.fullmatch(sha) and sha not in seen and sha != old, "invalid range")
            seen.add(sha)
            member, topic, phase, basis = declaration(item["commit"]["message"])
            rows.append(dict(id="git-" + a.fingerprint([repo, sha]), case="team-log", kind="work",
                             actor="scribe", proof=f"hibi89/{repo}@{sha}", repo=repo, revision=sha,
                             at=now(), member=member, topic=topic, phase=phase, basis=basis))
        if len(rows) == total:
            a.require(rows[-1]["revision"] == new, "last revision mismatch")
            return rows
        a.require(len(rows) < total, "extra revisions")
    raise a.RuleError("comparison incomplete")


def cursors(book):
    last = {}
    for row in book.rows:
        e = row["event"]
        if e["kind"] == "cursor":
            last[e["repo"], e["branch"]] = e["revision"]
    return last


def collect(home, fetch=github, table=None):
    """No network during a database transaction. Advance only fully observed branches."""
    table = sources() if table is None else table
    a.require(set(table) <= ALLOWED, "source not allowed")
    with db.opened(home) as book:
        old_tips = cursors(book)
    missing, changes = [], []
    unchanged = 0
    for repo, refs in table.items():
        try:
            entries = fetch(repo + "/branches?per_page=100")
            heads = {r["name"]: r["commit"]["sha"] for r in entries}
            a.require(len(heads) == len(entries), "ambiguous branch list")
        except ERRORS:
            missing.extend(f"{repo}/{b}" for b in refs)
            continue
        for branch, anchor in refs.items():
            old = old_tips.get((repo, branch), anchor)
            try:
                new = heads[branch]
                a.require(a.GIT_SHA.fullmatch(new), "bad tip")
                batch = commits(fetch, repo, old, new) if old != new else []
                if not batch and (repo, branch) in old_tips:
                    unchanged += 1
                    continue
                for event in batch:
                    a.validate(event)
                changes.append((repo, branch, anchor, old, new, batch))
            except ERRORS:
                missing.append(f"{repo}/{branch}")
    added = tagged = 0
    if changes:
        with db.opened(home, write=True) as book:
            latest = cursors(book)
            for repo, branch, anchor, old, new, batch in changes:
                last = latest.get((repo, branch))
                if last == new:
                    continue
                if (last or anchor) != old:
                    missing.append(f"{repo}/{branch}")
                    continue
                for event in batch:
                    if event["id"] in book.ids:
                        prev = book.ids[event["id"]]["event"]
                        a.require(dict(prev, at=event["at"]) == event, "conflicting work ID")
                        continue
                    book.append(event)
                    added += 1
                    tagged += event["member"] != "unknown"
                stamp = a.fingerprint([repo, branch, new, book.tip])
                book.append(dict(id="ref-" + stamp, kind="cursor", case="team-log", actor="scribe",
                                 at=now(), proof=f"hibi89/{repo}@{new}",
                                 repo=repo, branch=branch, revision=new))
    return {"added": added, "tagged": tagged, "unknown_member": added - tagged,
            "unchanged": unchanged, "unconfirmed": missing, "observed_at": now()}


def overview(home, topic=None):
    with db.opened(home) as book:
        work = [r["event"] for r in book.rows if r["event"]["kind"] == "work"]
        queue = {}
        for key, state in book.cases.items():
            if "withdraw" in state or "challenge" in state:
                queue[key] = "closed-or-challenged"
            elif "outcome" not in state:
                queue[key] = "no-outcome"
            elif a.chief_case(state):
                review = state.get("review", {})
                queue[key] = "rum-linked" if a.rum_reference(state, review) else "rum-only"
            else:
                queue[key] = "review-recorded" if "review" in state else "chief-triage"
        if topic:
            return {"topic": topic, "work": [e for e in work if e["topic"] == topic],
                    "route": queue.get(topic, "no-matching-case")}
        return {"observations": len(work), "unattributed": sum(e["member"] == "unknown" for e in work),
                "tracked_refs": len(cursors(book)), "review_routing": queue,
                "last_observations": work[-5:]}


def rum_link(home, case, number, fetch=github):
    """Read a case-specific decision at the independent RUM branch, only on explicit request."""
    a.require(re.fullmatch(r"RUM-[0-9]{4,}", number) and a.ID.fullmatch(case), "case reference")
    with db.opened(home) as book:
        state = book.cases.get(case)
        a.require(state and a.chief_case(state) and "outcome" in state
                  and not {"challenge", "withdraw", "review"} & state.keys(), "not an open chief result")
        target = a.subject(state)
    tips = [r["commit"]["sha"] for r in fetch("RUM/branches?per_page=100")
            if r["name"] == "review/hae-chief"]
    a.require(len(tips) == 1 and a.GIT_SHA.fullmatch(tips[0]), "bad RUM revision")
    head = tips[0]
    path = f"reviews/{number}.md"
    file = fetch(f"RUM/contents/{path}?ref={head}")
    a.require(file["type"] == "file" and file["path"] == path and file["encoding"] == "base64",
              "not a RUM case file")
    doc = base64.b64decode("".join(file["content"].split()), validate=True).decode("utf-8")
    markers = [line.split() for line in doc.splitlines() if line.startswith("Sillok-Review: " + case + " ")]
    a.require(len(markers) == 1 and len(markers[0]) == 4 and markers[0][2] == target,
              "no unique external review for this exact result")
    verdict = markers[0][3]
    a.require(verdict in {"confirm", "reject", "uncertain"}, "invalid RUM verdict")
    proof = f"hibi89/RUM@{head}:{path}#{target}"
    with db.opened(home, write=True) as book:
        book.append(dict(id="rum-" + a.fingerprint(proof), case=case, kind="review", actor="rum",
                         at=now(), proof=proof, verdict=verdict,
                         finding="RUM 독립 기록 연결. 근거와 이견의 원본은 해당 판본에 있다."), rum_checked=True)
    return {"case": case, "reference": proof, "verdict": verdict}


def cli():
    p = argparse.ArgumentParser(description="IL LABS 참여 실록 · 로컬 전용 장부")
    p.add_argument("--home", type=Path, default=db.DEFAULT_HOME)
    sub = p.add_subparsers(dest="cmd", required=True)
    for cmd in ("scan", "watch", "rum-link"):
        c = sub.add_parser(cmd)
        c.add_argument("--github", action="store_true", required=True)
        if cmd == "watch":
            c.add_argument("--minutes", type=int, default=30)
            c.add_argument("--init-if-missing", action="store_true")
        if cmd == "rum-link":
            c.add_argument("case")
            c.add_argument("number")
    sub.add_parser("report").add_argument("--topic")
    sub.add_parser("subject").add_argument("case")
    args = p.parse_args()
    if args.cmd == "report":
        return overview(args.home, args.topic)
    if args.cmd == "subject":
        with db.opened(args.home) as book:
            state = book.cases.get(args.case)
            a.require(state and "outcome" in state and a.chief_case(state), "chief result required")
            return {"case": args.case, "subject": a.subject(state)}
    if args.cmd == "rum-link":
        return rum_link(args.home, args.case, args.number)
    if args.cmd == "scan":
        return collect(args.home)
    a.require(30 <= args.minutes <= 1440, "30 to 1440 minutes")
    if args.init_if_missing and not (db.local_home(args.home) / "sillok.sqlite3").exists():
        db.init(args.home)
    try:
        while True:
            print(a.canonical(collect(args.home)), flush=True)
            time.sleep(args.minutes * 60)
    except KeyboardInterrupt:
        return {"watch": "stopped"}


if __name__ == "__main__":
    try:
        if os.name == "posix":
            os.umask(0o077)
        result = cli()
        print(a.canonical(result))
        if result.get("unconfirmed"):
            sys.exit(2)
    except (*ERRORS, sqlite3.Error, binascii.Error) as exc:
        print("HOLD", str(exc) if isinstance(exc, a.RuleError) else type(exc).__name__, file=sys.stderr)
        sys.exit(1)
