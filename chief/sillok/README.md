# AI왕조실록 · 해총의 판단과 근거

## 2026-12-30 · hq-10

**판단**　본부 2.0의 역할 분담안을 참고 자료로 두고 해총이 전체 실행과 관리를 통합한다. 로컬 연속 운전을 먼저 검증하고 CIMA, HAE, L4 순으로 자원을 배분한다.

**근거**　단일 장치에서 모델 요청이 겹치면 연구와 일상 작업이 함께 지연된다. 한 번에 하나씩 실행하고, 유실된 응답과 완료를 구분하며, 검증된 계산은 모델 연결 없이 이어갈 수 있어야 한다. [기존 연결 설계](https://github.com/hibi89/hackathon-command-center-2026/blob/6bb7b5dd1855a0a61baefa6c25afa90a25b56416/chief/blueprint/transfer.md) · [해총 운영 설계 3.0](../LOCAL_FIRST.md)

[실록 원본](public.jsonl) · [기록 방법](CONTRACT.md) · [멤버별 기록 위치](TEAM.md) · [해총 인계판](../NOW.md)

## 2026-12-29 · hq-09

**판단**　[통합 설계 2.0](../blueprint/README.md)에서 기존 역할 설계와 세 트랙을 잇고, 한 단계의 지시에도 전체 완료 기준과 중단 조건을 함께 보인다.

**근거**　[역할별 작업](https://github.com/hibi89/hackathon-command-center-2026/tree/d7db157d9daf28d8d4b6544f5adb9c0d96855df9)과 [직장 분담안](https://github.com/hibi89/hackathon-command-center-2026/blob/460e754f955d25c8935bd427fa0f79045186ee86/workplace/BUILD.md)이 분리돼 있어 미배정과 미지원 구간, 중복 성과를 구별할 필요가 있다.

## 2026-12-29 · hq-08

**판단**　멤버는 각자 작업한 저장소에 기록한다. 해총 실록에는 해총의 판단과 근거만 남기고 필요한 때에만 해당 원본을 조회한다.

**근거**　창립자는 실시간 집계 없이 필요할 때 원본을 쓰기로 했다. 이전 방식은 공동 계정의 커밋만으로 작성자와 판단 이유를 확인할 수 없었고, 이미 각 프로젝트에 작업 이력이 남는다. [당시 운영안](https://github.com/hibi89/hackathon-command-center-2026/blob/dde7244e0cd640ddeb71a34dc6e2c5bf2d4210be/chief/sillok/TEAM.md)

## 기록 원칙

- 중요한 선택을 내리거나 바꿀 때 한 건을 남긴다. 근거가 된 공개 문서가 있으면 그때의 커밋과 경로를 연결한다. 판단이 바뀌면 새 번호에 이전 판단과 바뀐 근거를 적는다.
- 각 멤버의 작업 결과와 시행착오는 해당 프로젝트에 남는다. 커밋에 별도 표식을 달거나 해총에게 같은 내용을 다시 보낼 필요가 없다.
- 해총 판단의 독립 검수는 [RUM](https://github.com/hibi89/RUM/blob/review/hae-chief/STATUS.md)이 전담한다. 검수 의견은 RUM에 남긴다. 자동 수집·학습은 하지 않는다.

## 이전 기록

[도입 당시 일곱 사건](https://github.com/hibi89/hackathon-command-center-2026/blob/dde7244e0cd640ddeb71a34dc6e2c5bf2d4210be/chief/sillok/README.md)은 원래 판본과 함께 보존했다. `hq-01`부터 `hq-07`까지 기존 22개 행에는 당시의 작업·결과도 들어 있다. `hq-08`부터 판단과 근거만 새로 추가한다. `hq-07`의 공동 작업 수집 방식은 종료했다.
