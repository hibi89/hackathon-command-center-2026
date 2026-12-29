"""Chief judgments, replay of historical records and separate offline project books."""
import hashlib
import json
import re
from datetime import date, datetime
from pathlib import Path

ZERO = "0" * 64
# Freeze the old public prefix. It is readable but no longer a template for new records.
HQ_FIRST = "dfcbd755039779d10e69695214df016bf31fafda5202f455bb49afc866f361be"
LEGACY_SIZE = 22
LEGACY_TIP = "853fd89c54d2fe0709238524fafcc009322706de669cdf023e5fe72e7abe011c"
ID = re.compile(r"[a-z][a-z0-9._-]{0,79}")
SHA = re.compile("[a-f0-9]{64}")
ARTIFACT = re.compile(r"(?:LOG|ORGANIZATION|(?:answers|decisions)/[a-zA-Z0-9._-]+)\.md")
SENSITIVE = re.compile(
    r"(?i)(?:[\w.+-]+@[\w.-]+\.[a-z]{2,}|https?://|(?:[a-z]:[\\/]|/home/|/Users/)|"
    r"\b(?:gh[pousr]_|github_pat_|sk-|AKIA)[a-z0-9_-]{8,}|bearer\s+|"
    r"-----BEGIN |(?:password|api[_-]?key|secret|token)\s*[:=]|"
    r"0(?:10|11|16|17|18|19)[ -]?\d{3,4}[ -]?\d{4}|\d{6}-[1-4]\d{6})"
)
BASE = "id case kind at actor proof".split()
FIELDS = {
    "judgment": "judgment reason",
    "decision": "track visibility family question facts alternative reason risk gates mode owner instruction expected revisit replaces",
    "start": "summary",
    "finish": "start_id exit",
    "action": "summary artifacts",
    "outcome": "status observation calls minutes cost_krw",
    "review": "verdict finding",
    "grant": "use prompt target conditions checked_tip",
    "challenge": "reason",
    "withdraw": "reason",
    "noticed": "artifacts",
    "work": "repo revision member topic phase basis",
    "cursor": "repo branch revision",
}
ROUTES = {"memory", "train", "eval"}


class RuleError(ValueError):
    """Only explicitly authored errors are safe to display."""


def require(ok, msg):
    if not ok:
        raise RuleError(msg)


def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(obj):
    return digest(canonical(obj).encode("utf-8"))


def distinct(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def parse(text):
    return json.loads(text, object_pairs_hook=distinct)


def routing(gates):
    """Only explicit, structured declarations affect routing. Never parse prose as permission."""
    require(isinstance(gates, dict) and set(gates) == {"evidence", "delegated", "conflict"}
            and all(type(x) is bool for x in gates.values()), "three boolean gates required")
    if not gates["delegated"]:
        return "owner"
    if gates["conflict"]:
        return "resolve"
    if not gates["evidence"]:
        return "evidence"
    return "ready"


MEMBERS = {"chief", "picasso", "spielberg", "zimmer", "gaudi", "edison", "peter",
           "sherlock", "von-neumann", "feynman", "owner"}
CHIEF = {"chief", "hae-chief", "hae.chief", "haechong", "hae", "hae_chief"}
GIT_SHA = re.compile("[a-f0-9]{40}")
RUM_PROOF = re.compile(r"hibi89/RUM@[0-9a-f]{40}:reviews/RUM-[0-9]{4,}\.md#[0-9a-f]{64}")
PHASES = {"decide", "hold", "work", "test", "fail", "correct", "object"}
BASES = {"evidence", "risk", "cost", "quality", "scope", "recovery", "deadline", "other"}


def chief_case(state):
    if "judgment" in state:
        return True
    d = state["decision"]
    return bool(CHIEF & {d["actor"], d["owner"], state.get("outcome", {}).get("actor")})


def subject(state):
    # Stable across machines whose unrelated local history and chain tip differ.
    if "judgment" in state:
        return fingerprint(state["judgment"])
    return fingerprint({k: state[k] for k in ("decision", "actions", "outcome")})


def rum_reference(state, review):
    return (review.get("actor") == "rum" and RUM_PROOF.fullmatch(review.get("proof", ""))
            and review["proof"].endswith("#" + subject(state)))


def validate(e):
    require(isinstance(e, dict), "expected event object")
    kind = e.get("kind")
    require(isinstance(kind, str) and kind in FIELDS, "unknown event")
    require(set(e) == set(BASE + FIELDS[kind].split()), "missing or extra fields for " + kind)
    for k, v in e.items():
        if k == "gates":
            routing(v)
        elif k == "artifacts":
            require(isinstance(v, dict), "artifacts must be an object")
            for path, sha in v.items():
                require(ARTIFACT.fullmatch(path) and isinstance(sha, str)
                        and (SHA.fullmatch(sha) or sha == "deleted"), "bad artifact")
        elif k in {"calls", "minutes", "cost_krw"}:
            require(v is None or type(v) is int and v >= 0, "costs are nonnegative integers or null")
        elif k == "replaces" and v is None:
            continue
        else:
            require(isinstance(v, str) and v == v.strip() and 0 < len(v) <= 1500
                    and v.isprintable(), "invalid text field " + k)
            if k in {"case", "id", "actor", "family", "owner", "replaces"}:
                require(ID.fullmatch(v), "invalid identifier " + k)
            require(not SENSITIVE.search(v), "remove suspected private value from " + k)
    if len(e["at"]) == 10:
        require(date.fromisoformat(e["at"]).isoformat() == e["at"], "expected ISO date")
    else:
        require(datetime.fromisoformat(e["at"]).utcoffset() is not None, "time needs zone")
    if kind == "judgment":
        require(e["actor"] == "chief" and re.fullmatch(r"hq-[0-9]{2,}", e["case"]),
                "expected a chief judgment with an hq case ID")
    if kind in {"work", "cursor"}:
        require(e["actor"] == "scribe" and e["case"] == "team-log" and GIT_SHA.fullmatch(e["revision"])
                and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,99}", e["repo"]), "bad team observation")
        if kind == "work":
            require((e["member"] in MEMBERS and ID.fullmatch(e["topic"]) and e["phase"] in PHASES
                     and e["basis"] in BASES) or all(e[k] == "unknown" for k in
                     ("member", "topic", "phase", "basis")), "bad member declaration")
        else:
            require(re.fullmatch(r"[a-z0-9][a-z0-9./_-]{0,120}", e["branch"]), "bad source ref")
    if kind == "decision":
        require(e["track"] in {"personal", "business", "workplace", "shared"}, "track")
        require(e["visibility"] in {"public", "synthetic", "local"}, "visibility")
        require(e["mode"] in {"issue", "hold", "advice"}, "mode")
        require(e["mode"] != "issue" or routing(e["gates"]) == "ready", "hold or seek evidence/authority")
    if kind == "outcome":
        require(e["status"] in {"pass", "fail", "unknown", "stopped"}, "status")
    if kind == "review":
        require(e["verdict"] in {"confirm", "reject", "uncertain"}, "verdict")


class Book:
    """Sequence, not wall time, determines state. No input is executed."""
    def __init__(self):
        self.rows, self.ids, self.cases, self.uses = [], {}, {}, {}
        self.tip = ZERO
        self.public_only = False

    @property
    def headquarters(self):
        return bool(self.rows and self.rows[0]["sha256"] == HQ_FIRST)

    def append(self, event, *, expected=None, public=False):
        public = public or self.public_only
        e = parse(canonical(event))
        validate(e)
        key, case, kind = e["id"], e["case"], e["kind"]
        if expected is None:
            require(kind not in {"noticed", "work", "cursor"}, "collection retired")
        if public and (expected is None or len(self.rows) >= LEGACY_SIZE):
            require(kind == "judgment", "the public chronicle accepts chief judgments only")
        if key in self.ids:
            require(expected is None and self.ids[key]["event"] == e, "duplicate ID conflict")
            return None
        body = {"v": 1, "seq": len(self.rows) + 1, "prev": self.tip, "event": e}
        row = dict(body, sha256=fingerprint(body))
        if expected is not None:
            require(canonical(row) == canonical(expected), "sequence or digest mismatch")
        if public:
            require(kind not in {"noticed", "grant", "work", "cursor"} and e.get("visibility", "public") == "public",
                    "private or learning record in public book")
        state = self.cases.get(case, {})
        if kind == "judgment":
            require(not state, "use a new case for a revised judgment")
            self.cases[case] = {"judgment": e}
        elif kind in {"work", "cursor"}:
            pass  # Historical backups only.
        elif kind == "noticed":
            require(case == "scan" and e["actor"] == "scribe" and e["artifacts"], "invalid scan")
        elif kind == "decision":
            require(case not in {"scan", "team-log"} and not state, "case already exists or reserved")
            if e["replaces"]:
                old = self.cases.get(e["replaces"], {})
                require("decision" in old and ("withdraw" in old or "challenge" in old)
                        and old["decision"]["family"] == e["family"]
                        and old["decision"]["visibility"] == e["visibility"], "close predecessor, keep family")
            self.cases[case] = {"decision": e}
        else:
            require(state and "decision" in state and ("withdraw" not in state or kind == "finish"),
                    "not an open project case")
            d = state["decision"]
            if public:
                require(d["visibility"] == "public", "local case")
            if kind not in {"withdraw", "finish"}:
                require("challenge" not in state, "contested case requires a replacement")
            if kind == "finish":
                require(state.get("pending", {}).get("id") == e["start_id"] and e["actor"] == d["owner"]
                        and e["exit"] in {"returned", "error", "interrupted"}, "unmatched finish")
                del state["pending"]
                state.setdefault("actions", []).append(e)
            elif kind in {"start", "action"}:
                require("pending" not in state, "reconcile previous attempt first")
                require(d["mode"] == "issue" and "outcome" not in state
                        and e["actor"] == d["owner"], "no active order for this actor")
                if kind == "start":
                    state["pending"] = e
                state.setdefault("actions", []).append(e)
            elif kind == "outcome":
                require("pending" not in state, "unclosed attempt")
                require("actions" in state and "outcome" not in state, "need actions before one outcome")
                if e["status"] == "pass":
                    require(state["actions"][-1].get("exit", "returned") == "returned", "unresolved error")
            elif kind == "review":
                require("outcome" in state and "review" not in state, "need outcome before one review")
                if expected is None:
                    require(not chief_case(state), "chief oversight stays in RUM")
                    require(e["actor"] != "rum", "RUM is reserved for chief oversight")
                involved = {d["actor"], d["owner"], state["outcome"]["actor"]}
                require(e["actor"] not in involved | {"owner", "scribe"}, "self-review or reserved actor")
                require(e["proof"] not in {d["proof"], state["outcome"]["proof"],
                                            *(a["proof"] for a in state["actions"])}, "need review evidence")
            elif kind == "grant":
                if expected is None and chief_case(state):
                    require(rum_reference(state, state.get("review", {})), "RUM evidence missing")
                self._grant(e, state)
            if kind not in {"action", "start", "finish"}:
                state[kind] = e
        self.rows.append(row)
        self.ids[key] = row
        self.tip = row["sha256"]
        return row

    def _grant(self, e, state):
        d = state["decision"]
        require("grant" not in state and e["actor"] == "owner"
                and e["checked_tip"] == self.tip, "explicit owner review of current tip required")
        require(state.get("review", {}).get("verdict") == "confirm", "no independent confirmation")
        require(d["visibility"] != "local", "private source excluded")
        use = e["use"]
        status = state["outcome"]["status"]
        require(use in ROUTES and (status == "pass" or (status == "fail" and use == "eval")),
                "failed examples only for evaluation; unknowns excluded")
        family = d["family"]
        require(self.uses.get(family, use) == use, "family split conflict")
        for old in self.cases.values():
            g = old.get("grant")
            if g and g["prompt"].casefold() == e["prompt"].casefold():
                require(g["use"] == use and ("withdraw" in old or "challenge" in old),
                        "duplicate or cross-split prompt")
        self.uses[family] = use

    def lesson_rows(self, use):
        require(use in ROUTES, "unknown use")
        for key, state in self.cases.items():
            g = state.get("grant")
            if not g or g["use"] != use or "withdraw" in state or "challenge" in state:
                continue
            if chief_case(state) and not rum_reference(state, state.get("review", {})):
                continue  # Legacy rows stay readable but carry no new permission.
            d = state["decision"]
            yield {"schema": "hae.sillok.v1", "case": key, "family": d["family"],
                   "track": d["track"], "source": d["visibility"], "use": use,
                   "grant_sha256": self.ids[g["id"]]["sha256"],
                   "observed": state["outcome"]["status"],
                   "input": g["prompt"], "conditions": g["conditions"],
                   "expected" if use == "eval" else "output": g["target"]}

    def stats(self):
        states = list(self.cases.values())
        results = [s["outcome"] for s in states if "outcome" in s]
        return {"events": len(self.rows), "tip": self.tip, "cases": len(states),
                "judgments": sum("judgment" in s for s in states),
                "awaiting_outcome": sum("decision" in s and s["decision"]["mode"] == "issue"
                                        and not {"withdraw", "challenge", "outcome"} & s.keys() for s in states),
                "unfinished": [s["pending"]["id"] for s in states if "pending" in s],
                "contested": sum("challenge" in s for s in states),
                "withdrawn": sum("withdraw" in s for s in states),
                "outcomes": {k: sum(r["status"] == k for r in results)
                             for k in ("pass", "fail", "stopped", "unknown")},
                "eligible": {k: len(list(self.lesson_rows(k))) for k in sorted(ROUTES)},
                "observations": {k: {"total_known": sum(r[k] for r in results if r[k] is not None),
                                     "missing": sum(r[k] is None for r in results)}
                                 for k in ("calls", "minutes", "cost_krw")}}

    def replay(self, lines, *, public=False):
        for line in lines:
            row = parse(line)
            require(isinstance(row, dict) and isinstance(row.get("event"), dict), "invalid record")
            self.append(row["event"], expected=row, public=public)
        return self


def load_public(path):
    with Path(path).open(encoding="utf-8") as f:
        book = Book().replay(f, public=True)
    require(len(book.rows) >= LEGACY_SIZE and book.rows[LEGACY_SIZE - 1]["sha256"] == LEGACY_TIP,
            "different or incomplete historical archive")
    book.public_only = True
    return book
