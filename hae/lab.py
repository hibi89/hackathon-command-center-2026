"""IL LABS local rehearsal. Synthetic records only. No plugins, network or external actions."""
import argparse
import datetime as dt
import hashlib
import html
import json
import os
import re
import sqlite3
import sys
import tempfile
import time
from pathlib import Path

HOME = Path(__file__).resolve().parent
ENGINE = "hae.practice.v1"
CODE = hashlib.sha256(Path(__file__).read_text(encoding="utf-8").encode("utf-8")).hexdigest()
LIMIT = 2000
LABEL = {"DUP":"재전송", "HOLD":"보류", "REVIEW":"검토 후보"}
MODES = ("amount", "product", "version")


def check(test, msg):
    if not test:
        raise ValueError(msg)


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(x):
    return hashlib.sha256(canonical(x).encode("utf-8")).hexdigest()


def unique(pairs):
    out = {}
    for k, v in pairs:
        check(k not in out, "중복 필드 " + k)
        out[k] = v
    return out


def safe_id(value):
    check(type(value) is str and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,47}", value),
          "ID는 영문·숫자로 시작하고 영문·숫자·밑줄·하이픈만 허용")
    return value


def load(path):
    with path.open("rb") as f:
        buf = f.read(1048577)
    check(len(buf) <= 1048576, "1 MiB 초과")
    return validate(json.loads(buf.decode("utf-8-sig"), object_pairs_hook=unique))


def validate(p):
    check(type(p) is dict and set(p) == {"schema","study_id","revision","synthetic","expires_utc","cases"},
          "과제 필드 확인")
    check(p["schema"] == ENGINE and p["synthetic"] is True, "합성 연습 전용")
    safe_id(p["study_id"])
    safe_id(p["revision"])
    check(type(p["expires_utc"]) is str and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ",p["expires_utc"]),
          "만료는 UTC 시각")
    dt.datetime.fromisoformat(p["expires_utc"])
    check(type(p["cases"]) is list and 1 <= len(p["cases"]) <= LIMIT, "사례 수 1~2000")
    ids = set()
    for c in p["cases"]:
        check(type(c) is dict and set(c) == {"id","order","sku","version","paid","approval","expected"}, "사례 필드")
        k = safe_id(c["id"])
        check(k not in ids, "중복 사례 " + k)
        ids.add(k)
        check(c["order"] == "A17" and c["sku"] in ("P01","P02","P03"), "합성 주문 범위 이탈")
        check(type(c["version"]) is int and 1 <= c["version"] <= 99 and type(c["paid"]) is int
              and 0 <= c["paid"] <= 999999, "수치 범위 오류")
        a = c["approval"]
        if a is not None:
            check(type(a) is dict and set(a) == {"order","sku","version","active"} and a["order"] in ("A17","A18")
                  and a["sku"] in ("P01","P02","P03") and type(a["active"]) is bool
                  and type(a["version"]) is int and 2 <= a["version"] <= 99, "승인 필드 오류")
        check(type(c["expected"]) is str and c["expected"] in LABEL, "기대 판정 오류")
    return p


def judge(c, mode):
    # Pure comparisons. REVIEW is a local suggestion only.
    if c["paid"] != 30000:
        return "HOLD", "PAYMENT_DIFF"
    if c["version"] == 1:
        if c["sku"] == "P01":
            return "DUP", "ORIGINAL_REPLAY"
        return "HOLD", "CONFLICT_AT_V1"
    if mode == "amount":
        return "REVIEW", "AMOUNT_ONLY"
    a = c["approval"]
    if not a or not a["active"] or a["sku"] != c["sku"]:
        return "HOLD", "SKU_OR_APPROVAL"
    if mode == "product":
        return "REVIEW", "SKU_ONLY"
    check(mode == "version", "규칙 미확인")
    if (c["order"], c["version"]) != (a["order"], a["version"]):
        return "HOLD", "WRONG_SCOPE"
    return "REVIEW", "MATCHED_VERSION"


def evaluate(c):
    x = {k:v for k,v in c.items() if k != "expected"}
    return {m: list(judge(x,m)) for m in MODES}


def db_open(root):
    root.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(root / "ledger.sqlite", timeout=5, isolation_level=None)
    db.executescript("""
    PRAGMA synchronous=FULL;
    CREATE TABLE IF NOT EXISTS jobs(k TEXT PRIMARY KEY, fp TEXT NOT NULL, started TEXT NOT NULL,
        revoked TEXT, finished TEXT, source TEXT NOT NULL);
    CREATE UNIQUE INDEX IF NOT EXISTS name_guard ON jobs(k COLLATE NOCASE);
    CREATE TABLE IF NOT EXISTS records(k TEXT, idx INTEGER, val TEXT, us INTEGER, PRIMARY KEY(k,idx));
    CREATE TABLE IF NOT EXISTS notes(role TEXT, task TEXT, state TEXT, evidence TEXT, at TEXT);
    """)
    check(db.execute("PRAGMA quick_check").fetchall() == [("ok",)], "SQLite 손상")
    return db


def key(p):
    return p["study_id"] + "/" + p["revision"]


def guard(db,p,fp):
    entry = db.execute("SELECT fp,revoked FROM jobs WHERE k=?", (key(p),)).fetchone()
    check(entry and entry[0] == fp, "같은 ID·판본에 다른 입력 또는 코드가 있습니다. 새 revision을 지정하세요.")
    check(not entry[1], "철회된 판본입니다. 기존 기록은 보존됩니다.")
    check(dt.datetime.now(dt.timezone.utc) < dt.datetime.fromisoformat(p["expires_utc"]), "만료된 연습입니다.")


def revoke(db,k):
    check(len(k.split("/")) == 2 and all(safe_id(x) for x in k.split("/")), "study_id/revision 형식")
    q = db.execute("UPDATE jobs SET revoked=COALESCE(revoked,?) WHERE k=?", (now(),k))
    check(q.rowcount == 1, "원장에 없는 판본")


def verify(p, rows):
    check(len(rows) <= len(p["cases"]), "행 초과")
    for i,(idx,val,us) in enumerate(rows):
        check(idx == i and val == canonical(evaluate(p["cases"][i])) and type(us) is int and us >= 0,
              "행 불일치. 이 사본을 보존하고 백업을 확인하세요.")


def run(db,p,budget):
    check(type(budget) is int and 1 <= budget <= LIMIT, "한 번에 1~2000행")
    k = key(p)
    fp = digest([p,CODE])
    db.execute("BEGIN IMMEDIATE")
    try:
        db.execute("INSERT OR IGNORE INTO jobs VALUES(?,?,?,NULL,NULL,?)", (k,fp,now(),canonical(p)))
        guard(db,p,fp)
        started,finished,source = db.execute("SELECT started,finished,source FROM jobs WHERE k=?", (k,)).fetchone()
        check(source == canonical(p), "입력 원장 손상")
        rows = db.execute("SELECT idx,val,us FROM records WHERE k=? ORDER BY idx", (k,)).fetchall()
        verify(p,rows)
        check(not finished or len(rows) == len(p["cases"]), "완료 기록에 누락 행이 있습니다.")
        db.commit()
    except BaseException:
        db.rollback()
        raise
    initial = len(rows)
    total = len(p["cases"])
    while True:
        db.execute("BEGIN IMMEDIATE")
        try:
            guard(db,p,fp)
            i = db.execute("SELECT COUNT(*) FROM records WHERE k=?", (k,)).fetchone()[0]
            check(initial <= i <= total, "진행점 오류")
            if i == total or i-initial >= budget:
                rows = db.execute("SELECT idx,val,us FROM records WHERE k=? ORDER BY idx", (k,)).fetchall()
                verify(p,rows)
                if i == total:
                    db.execute("UPDATE jobs SET finished=COALESCE(finished,?) WHERE k=?", (now(),k))
                end = db.execute("SELECT finished FROM jobs WHERE k=?", (k,)).fetchone()[0]
                guard(db,p,fp)
                db.commit()
                return {"run_id":k, "input_and_code":fp, "engine":ENGINE, "code_sha256":CODE,
                        "started_utc":started, "finished_utc":end, "total":total, "done":i,
                        "state":"COMPLETE" if end else "PAUSED", "independent_review":"NOT_RUN",
                        "adoption":"NONE", "input":p,
                        "results":[{"case":p["cases"][j]["id"],"observed":json.loads(v),"compute_us":t}
                                   for j,v,t in rows]}
            before = time.perf_counter_ns()
            val = canonical(evaluate(p["cases"][i]))
            us = (time.perf_counter_ns()-before)//1000
            guard(db,p,fp)
            db.execute("INSERT INTO records VALUES(?,?,?,?)", (k,i,val,us))
            db.commit()
        except BaseException:
            db.rollback()
            raise


def stats(r):
    totals = {}
    for m in MODES:
        s = dict(correct=0, fixed=0, spoiled=0, unsafe=0, excess_hold=0)
        for c,v in zip(r["input"]["cases"],r["results"]):
            truth = c["expected"]
            y = v["observed"][m][0]
            ref = v["observed"]["amount"][0]
            s["correct"] += y == truth
            s["fixed"] += ref != truth and y == truth
            s["spoiled"] += ref == truth and y != truth
            s["unsafe"] += y == "REVIEW" and truth != y
            s["excess_hold"] += y == "HOLD" and truth != y
        totals[m] = s
    return totals


def write_file(path,body):
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False,mode="w",encoding="utf-8") as f:
        f.write(body)
        f.flush()
        os.fsync(f.fileno())
    try:
        if path.exists():
            check(not path.is_symlink() and path.is_file() and path.read_bytes() == Path(f.name).read_bytes(),
                  "기존 출력 보호. 다른 작업 공간을 사용하세요.")
        else:
            # Only publish a fully flushed file. Never replace an existing name.
            os.link(f.name,path)
    finally:
        Path(f.name).unlink(missing_ok=True)


def report(r):
    esc = html.escape
    lines = ['<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>해총 | 주문 검토 기록</title>',
    '<style>body{font:16px/1.7 system-ui;color:#152f41;background:#f2f6fa;max-width:1050px;margin:auto;padding:26px}header{padding:26px;background:#11374a;color:white;border-radius:14px}section{overflow:auto}table{width:100%;border-collapse:collapse;background:white}th,td{padding:11px;border-bottom:1px solid #d6dfe5;text-align:left;white-space:nowrap}th{background:#dce9ef}em{color:#a52a14;font-style:normal;font-weight:bold}small{display:block;color:#526777}h2{margin-top:32px}</style>',
    f'<header>IL LABS　/　합성 주문 연습　·　{esc(r["run_id"])}<h1>어떤 승인이 아직 유효할까?</h1>{r["state"]}　{r["done"]} / {r["total"]}건　·　{esc(r["started_utc"])}<br>이 파일은 생성 당시 기록입니다. 실제 출고·승인·외부 전송은 없습니다.</header>',
    '<h2>금액 기준과 비교</h2><section><table><tr><th>확인 범위</th><th>일치</th><th>고친 오답</th><th>망친 정답</th><th>잘못된 후보</th><th>과잉 보류</th></tr>']
    for title,s in zip(["금액","금액과 상품","주문과 승인 버전까지"],stats(r).values()):
        lines.append("<tr><th>"+title+"</th>"+"".join(f"<td>{v}</td>" for v in s.values())+"</tr>")
    lines += ['</table></section><p>잘못된 후보는 기대값이 보류 또는 재전송인데 검토 후보로 분류한 건입니다. 집계는 기록된 행만 포함합니다.</p>',
              '<h2>사례별 근거</h2><section><table><tr><th>사례</th><th>현재 주문</th><th>승인</th><th>기대</th><th>금액</th><th>상품</th><th>버전</th></tr>']
    for c,v in zip(r["input"]["cases"], r["results"]):
        a = c["approval"]
        desc = f'{a["order"]} {a["sku"]} v{a["version"]} '+("유효" if a["active"] else "철회") if a else "없음"
        row = [esc(c["id"]),f'{c["sku"]} v{c["version"]} · {c["paid"]:,}원',desc,LABEL[c["expected"]]]
        for m in MODES:
            y,why = v["observed"][m]
            row.append((LABEL[y] if y==c["expected"] else "<em>불일치 · "+LABEL[y]+"</em>")+f'<small>{why}</small>')
        lines.append("<tr>"+"".join("<td>"+x+"</td>" for x in row)+"</tr>")
    lines.append('</table></section><h2>다음 행동</h2>'+('같은 입력으로 다시 실행해 남은 행을 마치세요.' if not r["finished_utc"] else '불일치 원인을 확인하고 조건 하나를 바꾼 새 판본에서 다시 비교하세요.')+' 독립 검토는 미실시이며 이 결과에는 업무 권한이 없습니다.</html>')
    return "\n".join(lines)


def export(root,r):
    stem = "run-" + r["run_id"].replace("/",".") + "-" + str(r["done"])
    for ext,body in [(".json",canonical(r)),(".html",report(r))]:
        write_file(root/(stem+ext),body)
    print(r["state"],r["done"],"/",r["total"],root/(stem+".html"))


def audit(db):
    check(db.execute("PRAGMA quick_check").fetchall() == [("ok",)],"SQLite 손상")
    check(not db.execute("SELECT 1 FROM records LEFT JOIN jobs USING(k) WHERE jobs.k IS NULL").fetchone(),
          "소유 과제가 없는 결과")
    output = []
    for k,fp,started,revoked,finished,source in db.execute("SELECT k,fp,started,revoked,finished,source FROM jobs"):
        p = validate(json.loads(source, object_pairs_hook=unique))
        check(k == key(p) and fp == digest([p,CODE]), "입력 또는 실행기 판본 불일치")
        rows = db.execute("SELECT idx,val,us FROM records WHERE k=? ORDER BY idx", (k,)).fetchall()
        verify(p,rows)
        check(not finished or len(rows)==len(p["cases"]), "완료 기록에 누락 행이 있습니다.")
        expired = dt.datetime.now(dt.timezone.utc) >= dt.datetime.fromisoformat(p["expires_utc"])
        state = "REVOKED" if revoked else "EXPIRED" if expired else "COMPLETE" if finished else "PAUSED"
        output.append((k,state,len(rows),"rows",started))
    return output


def snapshot(db,dest):
    dest.mkdir(parents=True,exist_ok=False)
    path = dest/"history.sqlite"
    out = sqlite3.connect(path)
    try:
        db.backup(out)
        audit(out)
    finally:
        out.close()
    print("HISTORY ONLY",path)


def inspect(path):
    db = sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True)
    try:
        for row in audit(db):
            print("HISTORY ONLY",*row)
        print("notes",db.execute("SELECT COUNT(*) FROM notes").fetchone()[0])
    finally:
        db.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=Path, default=Path.home()/"IL-LABS-local"/"hae-v1")
    cmd = parser.add_subparsers(dest="action")
    start = cmd.add_parser("run")
    start.add_argument("pack",type=Path,nargs="?",default=HOME/"A17.json")
    start.add_argument("--limit",type=int,default=LIMIT)
    cmd.add_parser("list")
    cmd.add_parser("backup").add_argument("dest",type=Path)
    cmd.add_parser("inspect").add_argument("file",type=Path)
    cmd.add_parser("revoke").add_argument("key")
    task = cmd.add_parser("note")
    task.add_argument("role")
    task.add_argument("task")
    task.add_argument("state",choices=["NEXT","WORK","HOLD","EVIDENCE","STOP"])
    task.add_argument("evidence")
    args = parser.parse_args()
    if args.action == "inspect":
        inspect(args.file)
        return
    if args.action in ("backup","list","revoke"):
        check((args.work/"ledger.sqlite").is_file(), "원장 없음")
    if args.action in (None,"run"):
        path = getattr(args,"pack",HOME/"A17.json")
        pack = load(path)
        check(path.resolve().parent != args.work.resolve(), "입력 폴더와 작업 폴더를 분리하세요.")
    db = db_open(args.work)
    try:
        if args.action == "revoke":
            revoke(db,args.key)
            print("REVOKED",args.key)
        elif args.action == "backup":
            snapshot(db,args.dest)
        elif args.action == "list":
            db.execute("BEGIN")
            for row in audit(db):
                print(*row)
            for row in db.execute("SELECT * FROM notes ORDER BY rowid"):
                print(*row)
        elif args.action == "note":
            check(len(args.evidence.split("/")) <= 2, "근거 ID 오류")
            for v in (args.role,args.task,*args.evidence.split("/")):
                safe_id(v)
            db.execute("INSERT INTO notes VALUES (?,?,?,?,?)",(args.role,args.task,args.state,args.evidence,now()))
            print("LOCAL NOTE",args.role,args.task,args.state)
        else:
            r = run(db,pack,getattr(args,"limit",LIMIT))
            db.execute("BEGIN IMMEDIATE")
            try:
                guard(db,pack,r["input_and_code"])
                check(db.execute("SELECT count(*) FROM records WHERE k=?", (key(pack),)).fetchone()[0] == r["done"],
                      "다른 실행이 진행됐습니다. 다시 조회하세요.")
                export(args.work,r)
            finally:
                db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, sqlite3.Error, RecursionError) as exc:
        sys.exit("STOP | " + str(exc))
