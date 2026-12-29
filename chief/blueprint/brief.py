"""Read a single local blueprint card. No model calls, network, writes or task execution."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
URL = "https://github.com/hibi89/hackathon-command-center-2026/blob/hae-chief/chief/blueprint/"
ID = re.compile(r"(?:[A-Z]+-\d{2}|WP\d{2})")


def require(ok, problem):
    if not ok:
        raise ValueError(problem)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "중복 키 " + key)
        result[key] = value
    return result


def load():
    data = json.loads((ROOT / "index.json").read_text(encoding="utf-8"), object_pairs_hook=unique)
    require(data["version"] == "2.0", "색인 판본을 확인하세요.")
    return data["units"]


def card(key, entries):
    row = entries[key]
    path = (ROOT / row["path"]).resolve()
    require(path.is_relative_to(ROOT) and path.suffix == ".md", key + " 문서 경로 오류")
    parts = re.split(r"^## ([A-Z]+-\d\d|WP\d\d)\s*$", path.read_text(encoding="utf-8"), flags=re.M)
    require(parts[1::2].count(key) == 1, key + " 제목 수 오류")
    block = parts[parts.index(key) + 1]
    require(block.strip().startswith("### " + row["title"] + "\n"), key + " 제목 불일치")
    table = dict(re.findall(r"^\| ([^|]+?) \| (.+?) \|$", block, re.M))
    for name in ("입력", "경계", "선행 근거", "주 트랙 · 책임 제안", "연결 후보"):
        require(table.get(name), key + " 누락 " + name)
    require(table["주 트랙 · 책임 제안"] == row["track"] + " · **" + row["owner"] + "**", key + " 담당 불일치")
    steps = re.findall(r"^\d\. \*\*" + re.escape(key) + r"\.(\d)\*\*　(.+)$", block, re.M)
    require([s[0] for s in steps] == ["1", "2", "3"], key + " 단계 누락")
    notes = dict(re.findall(r"^- \*\*(.+?)\*\*　(.+)$", block, re.M))
    for name in ("전달물", "전체 완료 조건", "합성 예시와 반례", "중단·복구", "다음 후보"):
        require(notes.get(name), key + " 누락 " + name)
    for label, field in (("선행 근거", "requires"), ("연결 후보", "related"), ("다음 후보", "next")):
        line = notes[label] if label in notes else table[label]
        require(re.findall(r"\[([A-Z0-9-]+)\]\(", line) == row[field], key + " 연결 불일치 " + label)
        require(all(k in entries and k != key for k in row[field]), key + " 대상 누락")
    require(row["source"] in block, key + " 원본 판본 불일치")
    return table, [x[1] for x in steps], notes


def check(entries):
    seen, pending = set(), set()

    def visit(key):
        require(key not in pending, key + " 선행 순환")
        if key not in seen:
            pending.add(key)
            for dep in entries[key]["requires"]:
                visit(dep)
            pending.remove(key)
            seen.add(key)

    for key, row in entries.items():
        require(ID.fullmatch(key), "식별자 형식 오류")
        card(key, entries)
        require(set(row["next"]) == {x for x, r in entries.items() if key in r["requires"]}, key + " 후속 불일치")
        require(all(key in entries[x]["related"] for x in row["related"]), key + " 역방향 연결 누락")
        visit(key)
    files = [p for d in ("roles", "tracks") for p in (ROOT / d).glob("*.md")]
    headers = [k for p in files for k in re.findall(r"^## ([A-Z]+-\d\d|WP\d\d)$", p.read_text(encoding="utf-8"), re.M)]
    require(sorted(headers) == sorted(entries), "문서와 색인의 번호가 다릅니다.")
    require(len(seen) == 61 and len(files) == 17, "2.0 기준 수와 다릅니다.")
    return f"설계 문서 {len(files)}개 · 작업 {len(seen)}개 · 단계 {3 * len(seen)}개 · 선행 순환 0건. 실행·인수 결과는 별도입니다."


def render(arg, entries):
    key, dot, sub = arg.upper().partition(".")
    require(key in entries and (not dot or sub in {"1", "2", "3"}), "작업 번호를 확인하세요. 예 PF-01.1 또는 WP02")
    row = entries[key]
    table, steps, notes = card(key, entries)
    high = not dot
    tag = "High · 한 카드" if high else "Medium · 한 단계"
    lines = [f"[설계 2.0 / {tag}] {arg.upper()} · {row['track']} · 책임 제안 {row['owner']}",
             "이 범위의 지시 초안만 작성한다. 자동 배정·실행·검수·발송 금지.",
             "최신 사용자 요청, hae-chief의 NOW와 제품 원본 작업판을 확인한다. 읽지 못하면 미확인으로 둔다.",
             "최종 목표  " + row["objective"], "원본 위치  " + row["home"],
             "선행  " + (", ".join(row["requires"]) or "번호 선행 없음"),
             "입력  " + table["입력"], "경계  " + table["경계"]]
    if high:
        lines += ["함께 볼 곳  " + table["협력 또는 기존 분담안"],
                  "연결 후보  " + (", ".join(row["related"]) or "없음")]
    for i, value in enumerate(steps, 1):
        if high or i == int(sub):
            lines.append(f"{key}.{i}  {value}")
        elif i < int(sub):
            lines.append(f"선행 확인만  {key}.{i}의 결과와 판본")
    lines.append("미확인 선행이 있으면 실행 계획 확정을 보류한다. 합성 초안과 첫 누락 근거를 구분한다.")
    if not high:
        lines.append("아래는 전체 카드의 참고 기준이다. 지정 단계의 초안만 반환하고 멈춘다.")
    lines.extend(label + "  " + value for label, value in notes.items() if label != "다음 후보")
    lines.extend(["회신  대상판·단계 결과·기대와 실제의 차이·미실시 사유·다음 한 건. 설계와 인수를 구분한다.",
                  URL + row["path"] + "#" + key.lower(), "설계 근거  " + row["source"]])
    return "\n".join(lines)


if __name__ == "__main__":
    try:
        require(len(sys.argv) == 2, "번호 한 건 또는 --check를 입력하세요.")
        index = load()
        print(check(index) if sys.argv[1] == "--check" else render(sys.argv[1], index))
    except (OSError, ValueError, KeyError, TypeError) as error:
        sys.exit("지시 초안 보류 · " + str(error))
