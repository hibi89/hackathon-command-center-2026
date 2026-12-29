"""List unanswered proposals and decisions from a local hae-chief checkout."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def entries(folder):
    if not folder.is_dir():
        raise FileNotFoundError(folder)
    return {p.name for p in folder.glob("*.md")
            if p.is_file() and p.name not in {"README.md", "TEMPLATE.md"}}


def report(root):
    inbox, answers, decisions = (entries(root / name) for name in ("inbox", "answers", "decisions"))
    yield f"건의 {len(inbox)} · 답변 파일 {len(answers)} · 결정 기록 {len(decisions)}"
    for name in sorted(inbox - answers):
        yield "미답변 " + name
    for name in sorted(inbox & answers):
        yield "답변 있음 · 후속 보완 확인 " + name
    for name in sorted(answers - inbox):
        yield "원문 확인 필요 " + name
    for name in sorted(decisions):
        yield "결정 상태 확인 " + name


if __name__ == "__main__":
    print(*report(ROOT), sep="\n")
