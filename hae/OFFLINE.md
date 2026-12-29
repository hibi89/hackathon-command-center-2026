# 오프라인 작업대 · 처음부터 복구까지

[첫 화면](../README.md) · [12월 인계표](ROADMAP.md) · [시험 기록](QUALITY.md)

## 브라우저 하나로 시작

ZIP을 압축 해제하고 hae 폴더의 **desk.html**을 최신 Chrome 또는 Edge에서 연다. 페이지를 보기 위해 서버나 계정이 필요하지 않다. 외부 GitHub 링크는 온라인일 때만 열린다.

1. 이름이나 단계 ID로 검색한다. 왼쪽의 숫자는 근거를 기록한 단위 수다. 전체 구현률이나 인수율이 아니다.
2. 한 단위의 상태를 고르고, 입력 판본·관찰·다음 행동을 쓴 뒤 **내역에 추가**를 누른다. 실제 고객 정보나 비밀값은 입력하지 않는다.
3. **기록 저장**으로 새 JSON을 내려받고 **기록 불러오기**에서 그 파일을 다시 선택한다. 방금 작성한 것과 일치한다는 표시와 행 수를 확인한다. 파일을 잃으면 메모를 되살릴 서버가 없다.
4. 다음 날 같은 페이지를 열어 저장본을 불러온다. 다른 기록으로 교체하기 전 현재 기록을 먼저 저장한다. 한 파일은 최대 1,000건이다. 한도 전에 저장·대조한 뒤 새 창을 열고 진행 중인 ID별로 이전 파일명, 마지막 근거와 다음 행동만 이월한다. 원본은 보존한다.

HTML 기록, Python 연습 원장, GitHub 건의함은 서로 자동 동기화하지 않는다. 화면이 열리지 않으면 [인계표 끝의 텍스트 양식](ROADMAP.md)을 사용한다.

## Windows에서 합성 연습하기

Python 3.11 이상과 쓰기 가능한 로컬 NTFS 사용자 폴더를 전제로 한다. 관리자 권한, GPU, 별도 패키지 설치, 모델, 인터넷이 필요하지 않다. 원격·공유 폴더에서 실행하지 않는다.

**가장 간단한 방법**　hae 안의 START.cmd를 연다. 자체 검사, 연구 연결 확인, A17 계산, 원장 상태 확인을 차례로 실행한다. 창에 출력한 경로의 HTML을 직접 열어 결과를 본다. 기본 출력은 사용자 홈 아래 IL-LABS-local/hae-v1이다. 운영체제 시작 설정은 바뀌지 않는다.

**한 단계씩 확인**　압축을 푼 루트에서 PowerShell을 연다. Python 명령이 py인 환경에서는 아래 python을 py -3으로 바꾼다. demo01은 예시용 새 작업 폴더다. 이미 연습을 끝낸 폴더라면 새 이름을 쓴다.

```powershell
python -I -S -B -X utf8 hae/check.py
python -I -S -B -X utf8 hae/trace.py hae/exchange.json
python -I -S -B -X utf8 hae/trace.py hae/exchange.json --withdraw b
$work = Join-Path $HOME 'IL-LABS-local/demo01'
python -I -S -B -X utf8 hae/lab.py --work $work run hae/A17.json --limit 3
python -I -S -B -X utf8 hae/lab.py --work $work run hae/A17.json
python -I -S -B -X utf8 hae/lab.py --work $work list
```

정상 경로는 PAUSED 3/8 → COMPLETE 8/8이다. 이미 처리한 입력이면 완료 상태와 기존 관측값을 반환한다. **COMPLETE는 계산 완료**다. 명령 종료 성공과 run-A17.r1-8.json, run-A17.r1-8.html 두 파일의 존재를 따로 확인한다. 저장 충돌 시 계산은 남아도 파일 한쪽이 없을 수 있다.

### 사례별 정답이 다른 이유

| 사례 | 변경점 | 기대값 |
|---|---|---|
| A | 원 주문 재전송 | DUP · 중복 처리 금지 |
| B | 승인 없는 상품 변경 | HOLD |
| C | 주문·상품·판본이 모두 현재 승인과 일치 | REVIEW · 검토 후보 |
| D | 승인 뒤 다른 상품으로 재변경 | HOLD |
| E | 상품은 같지만 승인판이 과거 버전 | HOLD |
| F | 승인한 주문이 다름 | HOLD |
| G | 승인 철회 | HOLD |
| H | 입금액 불일치 | HOLD |

금액 기준도 최초 주문의 재전송·초기 판본 충돌은 먼저 처리한다. 세 방식 모두 정답을 계산 입력에서 제외하고 판정 뒤 비교한다. 공개된 연습 문제와 내장 규칙이다. AI 실험이나 독립 평가, 실제 출고 시스템은 아니다.

## 다음 질문을 직접 추가

1. A17.json을 작업 폴더 **밖에** 새 이름으로 복사한다. study_id와 revision은 영숫자로 시작하고 밑줄·하이픈을 포함해 48자 이내다. 예를 들어 revision을 r2로 바꾼다.
2. 사례 C 하나를 복사해 id를 I로 만들고 주문과 승인 버전을 모두 3으로 맞춘다. 예상은 REVIEW다. 이어서 승인만 2로 되돌린 사본 J를 추가하고 예상은 HOLD로 적는다. 동일 주문 이외에는 이 연습기에서 다루지 않는다.
3. 위 run 명령의 입력 경로만 새 파일로 바꾼다. 최초 8건에 I·J를 추가했다면 전체 10행이다. 원본 r1은 바꾸지 않는다.

오직 합성 연습만 허용한다. UTF-8 JSON 1MiB 이하, 사례 1~2,000개, 고유 ID, P01~P03, 버전 1~99, 승인 버전 2~99 범위다. expires_utc는 UTC다. 동봉 자료는 2028년 1월 1일 00시 UTC에 만료되며 권한의 근거가 아니다. 새 입력 유형에는 별도 검토한 코드가 필요하다.

## 보존·철회와 복구 연습

아래 명령은 앞의 demo01 사본에서만 실행한다. **revoke는 해당 사본의 r1 재개를 막는다.** 철회 연습을 원하지 않으면 그 줄과 다음 재실행 검사는 건너뛴다.

```powershell
python -I -S -B -X utf8 hae/lab.py --work $work note zimmer SQ-01 EVIDENCE A17/r1
$archive = Join-Path $HOME 'IL-LABS-local/history01'
python -I -S -B -X utf8 hae/lab.py --work $work backup $archive
python -I -S -B -X utf8 hae/lab.py inspect (Join-Path $archive 'history.sqlite')
python -I -S -B -X utf8 hae/lab.py --work $work revoke A17/r1
python -I -S -B -X utf8 hae/lab.py --work $work run hae/A17.json
python -I -S -B -X utf8 hae/lab.py --work $work list
```

- backup은 새 폴더에 SQLite 원장의 시점 사본만 남긴다. 원래 코드와 입력, HTML, JSON, 작업대 메모는 따로 보관한다. inspect는 신뢰하는 자기 사본을 같은 코드로 읽어 검사한다. 과거 사본의 COMPLETE는 현재 철회를 무효화하지 않는다.
- 마지막 run은 철회로 STOP해야 한다. list의 REVOKED가 현 사본 상태다. 철회가 다른 PC에 전파되지는 않는다. 옛 사본은 과거 기록으로 읽고, 현재 철회 목록과 대조할 수 없다면 실행 복구를 보류한다. 이전 원장을 현재 것으로 덮지 않는다.
- 정상 중단은 같은 입력과 같은 실행기로 재개한다. 데이터 손상·내용 충돌·코드 변경 시 사본과 출력 폴더를 보존한다. 원인을 확인하고 허용된 새 합성 과제만 새 버전과 빈 폴더에서 시작한다. 강제 초기화 기능은 없다.
- note는 로컬 이력용이다. 상태는 NEXT, WORK, HOLD, EVIDENCE, STOP 중 하나다. 근거는 짧은 ID 또는 A17/r1 형태다. 정식 검증이나 확인된 승인으로 승격되지 않는다.
- trace는 사전에 정의한 합성 교환 기록의 연결 검사다. source를 포함한 경로를 정방향과 역방향으로 표시한다. b를 철회한 연습에서는 b와 c만 WITHDRAWN이어야 한다. 실제 연구자 기여의 증명이나 철회 명령이 아니다.
