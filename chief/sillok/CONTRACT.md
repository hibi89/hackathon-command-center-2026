# 해총 실록 기록 방법

[판단과 근거](README.md) · [공개 원본](public.jsonl) · [멤버 기록 위치](TEAM.md)

## 무엇을 쓰나

한 건에 **어떤 판단을 내렸는가**와 **무엇을 근거로 삼았는가**를 쓴다. 원본의 경로는 `proof`에 적는다. 공개할 수 없는 자료의 이름·위치·내용은 올리지 않는다. 다음은 형식 예시다.

```json
{
  "id": "hq-9999",
  "case": "hq-9999",
  "kind": "judgment",
  "actor": "chief",
  "at": "2026-12-29",
  "judgment": "재개 시험이 끝날 때까지 도입을 보류한다.",
  "reason": "첫 실행만 확인돼 중단 후 중복 처리 여부를 알 수 없다.",
  "proof": "공개 검토 문서의 고정 판본과 경로"
}
```

번호는 기존 사건과 겹치지 않게 고른다. 날짜는 KST 기준이다. 과거 판단을 수정할 때는 새 번호를 쓰고 앞선 사건 번호와 달라진 근거를 연결한다. 멤버의 코드·작업 경과·실행 횟수·테스트 결과 전문은 원래 프로젝트에 둔다.

## 공개판에 한 건 추가하기

저장소 루트에서 Python 표준 라이브러리로 실행한다. 읽기만 할 때는 첫 명령으로 충분하다.

```powershell
python -X utf8 chief/sillok/sillok.py public
python -X utf8 chief/sillok/sillok.py stage-public $draft --tip $previousTip --public-reviewed
```

- `$draft`는 공개 범위를 확인한 UTF-8 JSONL 파일로, 한 줄에 한 판단을 적는다. `$previousTip`은 첫 명령의 `tip` 값이다. 개인 기록과 백업 파일은 사용하지 않는다.
- 두 번째 명령은 로컬에 후보만 만든다. 이전 행이 그대로인지, 새 행에 실제로 해총의 판단과 근거만 있는지 대조한다. 승인된 후보로 `public.jsonl`을 갱신하고 첫 명령을 반복한다. 최신 원격 변경이 있으면 그 판본에서 다시 만든다.
- `hae-chief`에 기록한 뒤 원격을 다시 확인한다. 기록할 판단이 없는 문서 수정이나 단순 조회는 실록을 변경하지 않는다. 커밋 수집기, 감시 창, 자동 실행 예약은 필요 없다.

## 로컬 열람과 독립 검수

```powershell
python -X utf8 chief/sillok/sillok.py init
python -X utf8 chief/sillok/sillok.py sync
python -X utf8 chief/sillok/sillok.py timeline hq-08
python -X utf8 chief/sillok/team.py subject hq-08
```

`init`은 처음 한 번만 사용한다. `sync`는 내려받은 본부 실록에서 누락된 행만 기기의 본부 사본에 추가한다. 타 저장소와 통신하지 않는다. `timeline`은 선택한 사건을, `subject`는 RUM이 판본을 대조할 수 있는 지문을 보여 준다.

해총의 독립 검수는 [RUM 원본](https://github.com/hibi89/RUM/tree/review/hae-chief/reviews)에만 남긴다. 이미 해당 RUM 원문에 기계 판독용 표시가 있고 직접 대조를 요청받은 경우에만 `team.py rum-link 사건ID RUM-사건번호 --github`로 한 건을 조회할 수 있다. 이때만 GitHub에 접속한다. 결과는 화면에만 표시한다. 일치하는 표시가 없으면 원문에서 범위를 확인한다. 해총의 자체 확인으로 독립 판정을 대신하지 않는다.

## 과거 자료와 별도 프로젝트

기존 22행과 마지막 지문은 고정했다. 새로 추가하는 공개 기록에는 `judgment`만 허용한다. 이전 로컬 장부의 관찰 이력도 읽고 백업할 수 있다. `verify`, `backup`, `restore` 절차는 [이전 보관 안내](https://github.com/hibi89/hackathon-command-center-2026/blob/dde7244e0cd640ddeb71a34dc6e2c5bf2d4210be/chief/sillok/README.md)를 참고한다. 옛 문서의 감시·수집 절차는 더 이상 적용하지 않는다.

멤버의 기본 기록 위치는 각자의 프로젝트다. 별도 로컬 실험 장부가 이미 필요한 경우에만 `python -X utf8 chief/sillok/sillok.py --home $projectHome init --project`로 저장소 밖 새 위치를 지정한다. 이 장부는 빈 상태에서 시작한다. 본부의 공개 이력을 가져오거나 본부로 작업을 보내지 않는다. [기존 실험·검증용 형식](https://github.com/hibi89/hackathon-command-center-2026/blob/dde7244e0cd640ddeb71a34dc6e2c5bf2d4210be/chief/sillok/CONTRACT.md)은 이런 별도 장부에서만 활용한다. 본부 판단을 자동으로 학습 데이터로 만들지 않는다.

```powershell
python -X utf8 -m unittest discover -s chief/sillok
```
