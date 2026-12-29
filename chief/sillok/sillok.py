"""Local-only CLI. No network, model, scheduler, shell execution or automatic publication."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
import os
from pathlib import Path
import sqlite3
import sys
import time

if __package__:
    from .annals import (Book, ROUTES, RuleError, SHA, canonical, differences, digest,
                         load_public, parse, require, routing)
else:
    from annals import (Book, ROUTES, RuleError, SHA, canonical, differences, digest,
                        load_public, parse, require, routing)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PUBLIC = HERE / "public.jsonl"
KST = timezone(timedelta(hours=9))
DEFAULT_HOME = Path(os.environ.get("LOCALAPPDATA") or Path.home()) / ".hae-sillok"


def local_home(home):
    p = Path(home).expanduser().resolve()
    require(not p.is_relative_to(ROOT.parent)
            and not any((q / ".git").exists() for q in (p, *p.parents)), "keep local book outside repositories")
    return p


def safe_file(home, name):
    path = home / name
    require(not path.is_symlink() and path.resolve().parent == home, "linked file refused")
    return path


@contextmanager
def opened(home, new=False, write=False):
    home = local_home(home)
    if new:
        home.mkdir(parents=True, mode=0o700, exist_ok=True)
    db = safe_file(home, "sillok.sqlite3")
    if new:
        with db.open("xb"):
            pass
    mode = "rw" if new or write else "ro"
    con = sqlite3.connect(db.as_uri() + "?mode=" + mode, uri=True, timeout=10, isolation_level=None)
    try:
        con.execute("PRAGMA trusted_schema=OFF")
        con.execute("BEGIN IMMEDIATE" if new or write else "BEGIN")
        if new:
            con.execute("CREATE TABLE events(seq INTEGER PRIMARY KEY, entry TEXT NOT NULL)")
            con.execute("CREATE TABLE head(id INTEGER PRIMARY KEY CHECK(id=1), tip TEXT NOT NULL)")
            con.execute("INSERT INTO head VALUES (1, ?)", ("0" * 64,))
            for op in ("UPDATE", "DELETE"):
                con.execute(f"CREATE TRIGGER block_{op} BEFORE {op} ON events "
                            "BEGIN SELECT RAISE(ABORT, 'append only'); END")
        book = Book().replay(r[0] for r in con.execute("SELECT entry FROM events ORDER BY seq"))
        require(con.execute("SELECT tip FROM head").fetchall() == [(book.tip,)], "head mismatch")
        n = len(book.rows)
        yield book
        if len(book.rows) != n:
            require(new or write, "read-only")
            con.executemany("INSERT INTO events VALUES (?,?)",
                            [(r["seq"], canonical(r)) for r in book.rows[n:]])
            con.execute("UPDATE head SET tip=? WHERE id=1", (book.tip,))
        con.commit()
    except BaseException:
        con.rollback()
        raise
    finally:
        con.close()


def read_event(path):
    text = sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8-sig")
    event = parse(text)
    require(isinstance(event, dict), "one event required")
    return event


def receipt(book, event, added):
    data = {"inserted": bool(added), "id": event["id"], "tip": book.tip}
    if event["kind"] == "decision":
        data["route"] = routing(event["gates"])
    if added and event["kind"] == "decision" and event["mode"] == "issue":
        data["directive"] = {k: event[k] for k in ("case", "owner", "instruction", "expected", "revisit")}
    return data


def record(home, event, *, approved=False):
    """Callers receive an instruction only after durable commit. A retry never reissues it."""
    require(isinstance(event, dict) and event.get("kind") not in {"noticed", "work", "cursor"}, "reserved scan")
    require((event.get("kind") == "grant") == approved, "use separate grant command")
    with opened(home, write=True) as book:
        if approved:
            current(book)
        added = book.append(event)
        reply = receipt(book, event, added)
    return reply


@contextmanager
def tracked_action(home, *, case, actor, action_id, proof, summary):
    """Instrument an already-authorized local call. No dispatch from user text."""
    require(isinstance(action_id, str) and len(action_id) <= 73, "short action ID required")
    common = {"case": case, "actor": actor, "proof": proof}
    start = dict(common, id=action_id, kind="start", summary=summary, at=datetime.now(KST).isoformat())
    status = "error"
    finish_id = action_id + ".finish"
    with opened(home, write=True) as book:
        require(finish_id not in book.ids and book.append(start), "replayed action")
    try:
        yield
        status = "returned"
    finally:
        record(home, dict(common, kind="finish", start_id=action_id, id=finish_id, exit=status,
                          at=datetime.now(KST).isoformat()))


def sync(home):
    """Replay missing curated events only. A conflict rolls back the entire import."""
    public = load_public(PUBLIC)
    with opened(home, write=True) as book:
        count = len(book.rows)
        for r in public.rows:
            book.append(r["event"], public=True)
        return {"imported": len(book.rows) - count, "tip": book.tip}


def current(book):
    public = load_public(PUBLIC)
    require(not differences(ROOT, public), "unlinked public change")
    for row in public.rows:
        e = row["event"]
        require(e == book.ids.get(e["id"], {}).get("event"), "reconcile current public book with sync")


def capture(home, root=ROOT):
    with opened(home, write=True) as book:
        delta = differences(root, book, include_noticed=True)
        if delta:
            book.append({"kind": "noticed", "id": "scan-" + str(len(book.rows) + 1) + "-" + book.tip[:12],
                         "case": "scan", "actor": "scribe", "at": datetime.now(KST).isoformat(timespec="seconds"),
                         "proof": "local-hq-snapshot", "artifacts": delta})
        return {"noticed": len(delta), "still_needs_evidence": differences(root, book), "tip": book.tip}


def check_public(root=ROOT):
    book = load_public(root / "sillok" / "public.jsonl")
    return dict(book.stats(), unlinked=differences(root, book))


def encoding(rows):
    return "".join(canonical(r) + "\n" for r in rows).encode("utf-8")


def write_once(path, data):
    with path.open("xb") as file:
        file.write(data)
        file.flush()
        os.fsync(file.fileno())


def snapshot(home, use, check=False, name=None):
    """Recompute on every check. An obsolete copy is never silently blessed."""
    home = local_home(home)
    with opened(home) as book:
        if use == "backup":
            rows = book.rows
        else:
            current(book)
            rows = list(book.lesson_rows(use))
            require(rows, "no approved examples")
        data = encoding(rows)
        expected = f"{use}-{book.tip}.jsonl"
        path = safe_file(home, expected)
        if check:
            require(name == expected and path.read_bytes() == data, "stale, incomplete or modified snapshot")
        elif path.exists():
            require(path.read_bytes() == data, "refuse to overwrite different snapshot")
        else:
            write_once(path, data)
        return {"name": expected, "tip": book.tip, "sha256": digest(data), "rows": len(rows), "use": use}


def init(home, source=None, tip=None):
    if source is None:
        seed = load_public(PUBLIC)
    else:
        require(tip and SHA.fullmatch(tip), "supply a separately saved trusted tip")
        with Path(source).open(encoding="utf-8") as f:
            seed = Book().replay(f)
        require(seed.rows and seed.tip == tip, "backup and trusted tip differ")
    with opened(home, new=True) as book:
        book.replay(map(canonical, seed.rows))
        return book.stats()


def stage_public(home, file, expected, reviewed):
    """Create a local candidate. Never write the tracked public file or read the private DB."""
    require(reviewed, "confirm the redacted public text")
    home = local_home(home)
    home.mkdir(parents=True, exist_ok=True, mode=0o700)
    book = load_public(PUBLIC)
    require(expected == book.tip, "public tip changed")
    count = len(book.rows)
    for line in Path(file).read_text(encoding="utf-8-sig").splitlines():
        e = parse(line)
        book.append(e, public=True)
    require(len(book.rows) > count, "nothing new")
    changes = differences(ROOT, book)
    require(not changes, "unlinked public documents")
    path = safe_file(home, "candidate-" + book.tip + ".jsonl")
    write_once(path, encoding(book.rows))
    return {"candidate": path.name, "new_events": len(book.rows) - count, "tip": book.tip}


def cli():
    parser = argparse.ArgumentParser(description="AI왕조실록 · 오프라인 기록과 승인된 사례")
    parser.add_argument("--home", default=DEFAULT_HOME, type=Path)
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("init", "public", "sync", "capture", "backup"):
        sub.add_parser(name)
    sub.add_parser("watch").add_argument("--seconds", type=int, default=60)
    for name in ("record", "grant", "stage-public"):
        p = sub.add_parser(name)
        p.add_argument("file")
        if name == "grant":
            p.add_argument("--owner-confirmed", action="store_true", required=True)
        if name == "stage-public":
            p.add_argument("--tip", required=True)
            p.add_argument("--public-reviewed", action="store_true", required=True)
    p = sub.add_parser("restore")
    p.add_argument("file")
    p.add_argument("--tip", required=True)
    p = sub.add_parser("verify")
    p.add_argument("--tip")
    p = sub.add_parser("timeline")
    p.add_argument("case", nargs="?")
    sub.add_parser("find").add_argument("query")
    sub.add_parser("export").add_argument("use", choices=sorted(ROUTES))
    p = sub.add_parser("check-export")
    p.add_argument("use", choices=sorted(ROUTES))
    p.add_argument("name")
    args = parser.parse_args()
    cmd, home = args.cmd, args.home
    if cmd == "public":
        return check_public()
    if cmd == "init":
        return init(home)
    if cmd == "restore":
        return init(home, args.file, args.tip)
    if cmd == "stage-public":
        return stage_public(home, args.file, args.tip, args.public_reviewed)
    if cmd in {"record", "grant"}:
        return record(home, read_event(args.file), approved=cmd == "grant" and args.owner_confirmed)
    if cmd == "sync":
        return sync(home)
    if cmd == "watch":
        require(args.seconds >= 5, "minimum interval 5s")
        try:
            while True:
                notice = capture(home)
                if notice["noticed"]:
                    print(canonical(notice), flush=True)
                time.sleep(args.seconds)
        except KeyboardInterrupt:
            return {"watch": "stopped"}
    if cmd == "capture":
        return capture(home)
    if cmd == "backup":
        return snapshot(home, "backup")
    if cmd in {"export", "check-export"}:
        return snapshot(home, args.use, cmd == "check-export", getattr(args, "name", None))
    with opened(home) as book:
        if cmd == "verify":
            require(args.tip is None or args.tip == book.tip, "unexpected tip")
            return book.stats()
        if cmd == "timeline":
            return [r["event"] for r in book.rows if not args.case or args.case == r["event"]["case"]]
        if cmd == "find":
            current(book)
            require(args.query.strip(), "empty query")
            return [r for r in book.lesson_rows("memory")
                    if args.query.casefold() in (r["input"] + " " + r["conditions"]).casefold()][:5]


if __name__ == "__main__":
    try:
        if os.name == "posix":
            os.umask(0o077)
        result = cli()
        print(canonical(result))
        if isinstance(result, dict) and result.get("unlinked"):
            sys.exit(2)
    except (ValueError, OSError, sqlite3.Error, TypeError, OverflowError, RecursionError) as err:
        print("HOLD", type(err).__name__, str(err) if isinstance(err, RuleError) else "입력 또는 보관함 확인",
              file=sys.stderr)
        sys.exit(1)
