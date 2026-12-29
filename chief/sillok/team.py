"""On-demand RUM reference check. No polling, cross-project ingestion or ledger writes."""
import argparse
import base64
import binascii
from http.client import HTTPException
from pathlib import Path
import re
import sqlite3
import sys
import urllib.request

if __package__:
    from . import annals as a, sillok as db
else:
    import annals as a
    import sillok as db

LIMIT = 4 * 1024 * 1024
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


def case_digest(home, case):
    with db.opened(home) as book:
        state = book.cases.get(case)
        a.require(book.headquarters and state and a.chief_case(state)
                  and ("judgment" in state or "outcome" in state)
                  and not {"challenge", "withdraw"} & state.keys(), "chief judgment required")
        return a.subject(state)


def rum_link(home, case, number, fetch=github):
    """Check one explicit RUM reference and return it to the caller, without importing it."""
    a.require(re.fullmatch(r"RUM-[0-9]{4,}", number) and a.ID.fullmatch(case), "case reference")
    target = case_digest(home, case)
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
    return {"case": case, "reference": proof, "verdict": verdict}


def cli():
    p = argparse.ArgumentParser(description="해총 판단 한 건과 RUM의 독립 근거 대조")
    p.add_argument("--home", type=Path, default=db.DEFAULT_HOME)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("subject").add_argument("case")
    c = sub.add_parser("rum-link")
    c.add_argument("case")
    c.add_argument("number")
    c.add_argument("--github", action="store_true", required=True)
    args = p.parse_args()
    if args.cmd == "subject":
        return {"case": args.case, "subject": case_digest(args.home, args.case)}
    return rum_link(args.home, args.case, args.number)


if __name__ == "__main__":
    try:
        print(a.canonical(cli()))
    except (*ERRORS, sqlite3.Error, binascii.Error) as exc:
        print("HOLD", str(exc) if isinstance(exc, a.RuleError) else type(exc).__name__, file=sys.stderr)
        sys.exit(1)
