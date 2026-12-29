# AI왕조실록 · 해총의 결정과 그 이후

[해총 인계판](../NOW.md) · [판단 이력](../LOG.md) · [공개 실록 원본](public.jsonl) · [기록 규격과 AXI 인계](CONTRACT.md)

**미래의 모델이 같은 문제를 만나면, 당시 어떤 근거가 있었고 실제로 무엇이 일어났는지부터 다시 볼 수 있게 한다.** 해총이 내린 지시도 틀릴 수 있다. 결론이 바뀌면 당시 기록과 정정 근거를 모두 남긴다.

예를 들어 “모든 멤버가 해총에게 직접 건의한다”는 결정에는 짐머를 경유하는 대안, 전달 지연을 줄이려는 이유, 해총에게 일이 몰릴 위험이 함께 있다. 제도가 문서에 반영된 것은 확인했다. 실제 대기 시간이 짧아졌는지는 아직 모른다. 이 차이를 보존해야 다음 모델이 가설을 실적으로 오해하지 않는다.

## [멤버 참여와 RUM 검수](TEAM.md)

공개 작업을 모으는 방법은 [참여 안내](TEAM.md)에서 확인한다. 해총의 판단은 RUM만 독립 검수한다. GitHub에 표시한 역할은 본인 신고이며 작업 성과와 구분한다.

## 첫 일곱 사건

| 사건 | 다룬 질문 | 근거와 확인 범위 |
|---|---|---|
| hq-01 | 질문자와 가설 제안자가 같은가 | [출처 구분](../answers/20261229-zimmer-cima-question.md) |
| hq-02 | 팀 규칙 개선을 새 단계로 승격할까 | [L6 심화로 유지](../answers/20261229-zimmer-cima-team-policy.md) |
| hq-03 | 짐머를 거쳐야 하는가 | [멤버 직보와 이견 처리](../ORGANIZATION.md) |
| hq-04 | 연구실 변경을 모두 수집할까 | [수동 대조와 비교하는 제한안](../answers/20261229-codex-chief-review.md) |
| hq-05 | 매출과 무관한 개인 연구를 남길까 | [본인 선택과 재개 조건](../answers/20261229-codex-research-autonomy.md) |
| hq-06 | 미래 모델에 어떤 판단 자료를 남길까 | [실록 도입 근거](../LOG.md)와 이 모듈의 구현 기록 |
| hq-07 | 누구의 일을 어떻게 기록하고 누가 해총을 검수하는가 | [공개 변경 수집과 검수 경계](TEAM.md) |

첫 다섯 사건은 [본부 고정판](https://github.com/hibi89/hackathon-command-center-2026/tree/4c4b86accfe2f3d39cf3b45c722b02216d03c5a5)의 공개 문서를 사후 정리했다. 당시의 원문과 대조할 수 있도록 판본과 경로를 남겼다. 시각·고민의 순서·성과를 추정하지 않았다. `pass`는 각 사건의 좁은 목표에만 해당한다. 학습 승인과 제품 검수는 별건이다.

## 기록이 남는 시점

1. **결정 전**　문제, 알려진 사실과 출처, 검토한 대안, 선택 이유, 위험, 담당, 예상 결과, 다시 판단할 조건을 짧게 작성한다. 판단에 사용한 공개 근거를 남긴다. 대화 전문·숨은 사고 과정·고객 원문·회사 자료·비밀값은 기록 대상에서 제외한다.
2. **지시 시점**　권한 범위, 근거 충족, 충돌 여부를 확인한다. `record`가 결정을 저장한 뒤에만 `directive`를 한 번 반환한다. 충돌·권한 밖·근거 부족이면 `hold`로 기록한다. 같은 사건을 재전송해도 명령을 다시 발행하지 않는다. 반환값은 전달할 내용이며 프로그램은 다른 팀이나 제품을 작동시키지 않는다.
3. **실행 중**　연결된 로컬 작업은 [tracked_action](sillok.py)이 시작과 종료 또는 오류를 기록한다. 별도로 일어난 작업은 `action`으로 연결한다. 강제 종료 뒤에는 `verify`의 `unfinished`와 실제 산출물을 비교한다. 미완료 작업은 임의로 반복하지 않는다.
4. **결과와 반론**　실제 결과, 비용, 독립 검토, 반례를 별도 사건 기록으로 추가한다. 반론·철회가 들어오면 원래 사건의 재사용을 막고 필요한 경우 새 사건이 옛 사건을 가리킨다.
5. **학습 후보**　독립 확인과 창립자의 명시적인 용도별 허락이 있는 정제본만 로컬에서 내보낸다. 이 저장소에는 승인된 실제 학습 자료가 들어 있지 않다.

## PC에서 쓰는 법

Python 3.11 이상 표준 라이브러리만 사용한다. [해총 브랜치 ZIP](https://github.com/hibi89/hackathon-command-center-2026/archive/refs/heads/hae-chief.zip)을 풀고 저장소 루트에서 실행한다. 기본 장부는 Git, 모델, 인터넷, Docker, 유료 API 없이 동작한다. 별도 선택 기능인 공개 GitHub 조회에는 인터넷이 필요하다.

```powershell
python -X utf8 chief/queue_check.py
python -X utf8 chief/sillok/sillok.py public
python -X utf8 chief/sillok/sillok.py init
python -X utf8 chief/sillok/sillok.py timeline hq-03
python -X utf8 chief/sillok/sillok.py verify
```

처음 두 명령은 읽기 전용이다. `init`은 처음 한 번만 실행한다. Windows 기본 보관함은 `%LOCALAPPDATA%\.hae-sillok`이고 해당 변수가 없으면 사용자 홈 아래에 둔다. 다른 위치를 쓰려면 명령 앞에 `--home 경로`를 붙인다. 저장소 안은 거부한다. 새 공개판을 받으면 `sync`로 빠진 공개 사건만 로컬에 추가한다. 로컬에서 외부로 전송하지 않는다.

**가상 연습은 별도 폴더에서** 진행한다. 아래 마지막 줄은 합성 행동을 재생한다. 실제 사내 주문을 처리하는 명령은 없다.

```powershell
$demo = Join-Path $env:TEMP ("sillok-" + [guid]::NewGuid())
python -X utf8 chief/sillok/sillok.py --home $demo init
python -X utf8 chief/sillok/sillok.py --home $demo record chief/sillok/example-decision.json
python -X utf8 chief/sillok/sillok.py --home $demo record chief/sillok/example-action.json
python -X utf8 chief/sillok/sillok.py --home $demo timeline practice-01
```

## 빠진 기록 찾기

- `python -X utf8 chief/queue_check.py`는 기존 건의 점검과 함께 공개 [판단 기록](../LOG.md), [조직 체제](../ORGANIZATION.md), 답변·결정 파일의 현재 내용과 실록의 연결을 확인한다. 차이가 있으면 파일명과 종료 코드 2를 돌려준다.
- `python -X utf8 chief/sillok/sillok.py capture`는 위 파일의 경로와 변경 지문만 로컬에 남긴다. 미연결 원문을 읽고 이유를 보완할 때까지 누락을 표시한다. 변경 발견만으로 판단 근거를 꾸며내지 않는다.
- `python -X utf8 chief/sillok/sillok.py watch`는 사용자가 직접 켜 둔 동안 60초 간격으로 같은 사본을 살핀다. Ctrl+C로 멈춘다. GitHub에서 자동으로 받아오지 않는다. 두 번의 확인 사이에 변경했다가 되돌린 내용은 놓칠 수 있다.
- 전체 대화나 다른 프로그램의 행동을 감시하지 않는다. 다른 AI나 모바일 방은 [본부 절차](../RUNBOOK.md)에 따라 사건 번호와 근거를 직접 남긴다. 진입점을 거치지 않은 행위까지 자동 기록된다고 가정하지 않는다.

## 단절과 복구

`backup`은 원본 사건 전체를 현재 보관함에 UTF-8 JSONL로 보존한다. 학습용 내보내기와 섞지 않는다. 백업 파일과 출력된 `tip`을 서로 다른 신뢰 가능한 위치에 보관한다. 복원은 비어 있는 새 위치에서만 허용한다.

```powershell
python -X utf8 chief/sillok/sillok.py backup
python -X utf8 chief/sillok/sillok.py --home $newHome restore $backupFile --tip $savedTip
python -X utf8 chief/sillok/sillok.py --home $newHome verify --tip $savedTip
```

세 변수에는 새 폴더, 백업 파일 경로, 따로 보관한 마지막 값을 넣는다. 전체 사본을 잃으면 공개판에서 공개 이력만 복구할 수 있다. 파일은 평문이다. 접근 통제와 기기·백업 암호화는 사용 환경에서 담당한다. 해시 연결은 내용·순서 대조에 쓰며 작성자 인증이나 관리자에 대한 불변성 보장은 없다.

## 재현

```powershell
python -X utf8 -m unittest discover -s chief/sillok -v
```

합성 사건과 임시 보관함에서만 시험한다. [세부 규격](CONTRACT.md)에 저장 범위, 승인자, 철회, AXI의 읽기 전용 시험 순서와 한계를 남겼다.
