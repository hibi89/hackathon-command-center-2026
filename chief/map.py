"""Render the public index or compare one public repository without writing to GitHub."""
import argparse
import json
import re
import subprocess
from datetime import date
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
BASE = "https://github.com/hibi89/"


def validate(heads):
    if not heads or not all(b and not re.search(r'[\s|]', b) and re.fullmatch('[0-9a-f]{40}', h)
                            for b, h in heads.items()):
        raise ValueError("Invalid or empty branch inventory")
    return heads


def read():
    data = json.loads((ROOT / "public.json").read_text(encoding="utf-8"))
    date.fromisoformat(data["date_kst"])
    names = set()
    if data["owner"] != "hibi89" or not data["repos"]:
        raise ValueError("Unexpected scope")
    for r in data["repos"]:
        n = r["name"]
        if not re.fullmatch(r'[a-zA-Z0-9_.-]+', n) or n in ('.','..') or n.lower() in names:
            raise ValueError("Invalid or duplicate repository")
        names.add(n.lower())
        if r["default"] not in validate(r["heads"]):
            raise ValueError("Missing default branch")
    return data


def render(data):
    rows = data["repos"]
    count = sum(len(r["heads"]) for r in rows)
    lines = ['# 공개 저장소 지도', '', '[전략본부](../README.md) · [점검 방법](RUNBOOK.md) · [SHA 원장](public.json)', '',
             f'{data["date_kst"]} KST · 공개 저장소 {len(rows)}개 · 개편 직전 브랜치 {count}개',
             '', '분류는 탐색용입니다. 이름은 현재 저장소로, SHA는 조사한 기본 브랜치 커밋으로, 숫자는 현재 브랜치 목록으로 연결됩니다. 개편 후 생성한 hae-chief는 집계에서 제외했습니다.']
    for group in dict.fromkeys(r["group"] for r in rows):
        subset = [r for r in rows if r["group"] == group]
        lines.extend(['', f'## {group} · {len(subset)}', '', '| 저장소 | 기본 브랜치 | 조사한 SHA | 브랜치 수 |','|---|---|---|---:|'])
        for r in subset:
            n, b, heads = r["name"], r["default"], r["heads"]
            u = BASE + quote(n)
            h = heads[b]
            lines.append(f'| [{n}]({u}) | {b} | [{h[:9]}]({u}/commit/{h}) | [{len(heads)}]({u}/branches/all) |')
    return '\n'.join(lines) + '\n'


def parse_refs(raw):
    result = {}
    for line in raw.splitlines():
        sha, ref = line.split('\t')
        if not ref.startswith("refs/heads/") or ref[11:] in result:
            raise ValueError("Unexpected ref")
        result[ref[11:]] = sha
    return validate(result)


def changes(old, new):
    validate(old)
    validate(new)
    for b in sorted(old.keys() | new.keys()):
        if old.get(b) != new.get(b):
            state = '추가' if b not in old else '미관측' if b not in new else '변경'
            yield f'{state} {b}  {old.get(b, "-")} -> {new.get(b, "-")}'


def main():
    p = argparse.ArgumentParser()
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--render", action="store_true")
    mode.add_argument("--compare", metavar="REPOSITORY")
    args = p.parse_args()
    data = read()
    if args.compare:
        repo = next((r for r in data["repos"] if r["name"] == args.compare), None)
        if not repo:
            p.error("Repository outside index")
        result = subprocess.run(["git", "ls-remote", "--heads", BASE + repo["name"] + ".git"],
                                capture_output=True, timeout=45, check=True, encoding="utf-8")
        print('\n'.join(changes(repo["heads"], parse_refs(result.stdout))) or "변동 없음")
    elif args.render:
        (ROOT / 'MAP.md').write_text(render(data), encoding='utf-8')
    elif (ROOT / 'MAP.md').read_text(encoding='utf-8') != render(data):
        raise SystemExit("MAP.md mismatch")
    else:
        print("PASS", len(data["repos"]), sum(len(r["heads"]) for r in data["repos"]))


if __name__ == "__main__":
    main()
