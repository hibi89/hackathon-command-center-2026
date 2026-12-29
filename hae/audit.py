"""Check the offline role index. Optional input is plain git ls-remote --heads output."""
import argparse
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
MEMBERS = set("chief poorman zimmer picasso sherlock edison peter von-neumann feynman gaudi spielberg youngil".split())
TRACKS = {"academy","richman"}


def require(value,reason):
    if not value:
        raise ValueError(reason)


def registry():
    raw = (HERE/"desk.html").read_text(encoding="utf-8")
    people = json.JSONDecoder().raw_decode(raw.split("const people=",1)[1])[0]
    readme = (HERE.parent/"README.md").read_text(encoding="utf-8")
    tasks = set()
    expected = {}
    for p in people:
        branch = "hae-plan/" + p["id"]
        require(branch not in expected,branch)
        sha = p["sha"]
        require(re.fullmatch("[0-9a-f]{40}",sha),branch)
        expected[branch] = sha
        require(all(type(p[x]) is str and p[x].strip() for x in
                    "name title product experience start input output dec jan recover".split()),branch)
        lines = [s for s in readme.splitlines() if "/tree/"+branch+")" in s]
        require(len(lines)==1 and all(x in lines[0] for x in [sha,p["name"],p["product"],p["steps"][0][0]]),branch)
        require(len(p["steps"])==len(p["tests"])==3,branch)
        for step,case in zip(p["steps"],p["tests"]):
            require(len(step)==3 and all(x.strip() for x in step) and case.strip(),branch)
            require(step[0] not in tasks and re.fullmatch("[A-Z]+-0[1-3]",step[0]),step[0])
            tasks.add(step[0])
    require({p["id"] for p in people}==MEMBERS|TRACKS,"명단 불일치")
    require(len(tasks)==42,"단위 수 불일치")
    for name in ("OFFLINE.md","SYSTEM.md","ROADMAP.md","QUALITY.md","A17.json","exchange.json",
                 "START.cmd","lab.py","check.py","trace.py"):
        require((HERE/name).is_file(),name)
    print("INDEX OK",len(MEMBERS),"members",len(TRACKS),"tracks",len(tasks),"units")
    return expected


def compare(expected,lines):
    refs = {}
    for line in lines:
        if not line.strip():
            continue
        sha,ref = line.split()
        require(re.fullmatch("[0-9a-f]{40}",sha) and ref.startswith("refs/heads/"),"잘못된 원격 목록")
        name = ref[11:]
        require(name not in refs, "중복 브랜치")
        refs[name]=sha
    require(refs,"빈 조회 결과")
    gaps = []
    for branch in sorted(set(expected)|{b for b in refs if b.startswith("hae-plan/")}):
        if branch not in refs:
            gaps.append(("UNOBSERVED",branch))
        elif branch not in expected:
            gaps.append(("UNINDEXED",branch))
        elif refs[branch]!=expected[branch]:
            gaps.append(("CHANGED",branch,expected[branch],refs[branch]))
    return gaps


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--refs",type=Path)
    args=cli.parse_args()
    expected=registry()
    if args.refs:
        data=args.refs.read_bytes()
        lines=data.decode("utf-16" if data.startswith((b"\xff\xfe",b"\xfe\xff")) else "utf-8-sig").splitlines()
        changes=compare(expected,lines)
        if changes:
            for change in changes:
                print(*change)
            raise SystemExit(2)
        print("REFS MATCH")
