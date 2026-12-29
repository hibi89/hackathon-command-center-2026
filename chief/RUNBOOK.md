# 해총 운영 안내

## 총괄의 세 트랙 운영

[최신 인계판](NOW.md) · [모바일과 Codex에서 시작·마감하는 방법](THREE_TRACKS.md) · [역할과 결정권](ORGANIZATION.md)

전화기와 PC에서 같은 원격 판본을 확인한다. 인계판에는 각 트랙의 마지막 근거·보류·다음 행동 한 건만 남기고, 날짜별 재현 기록과 이전 결론은 링크로 보존한다. 다른 방에서 먼저 저장한 정보가 있으면 그 변경부터 대조한다. 일반 대회·제품 지시와 해총방 단독 ㄱ의 기존 대상은 유지한다.

[전략본부](../README.md) · [프로젝트 지도](MAP.md) · [판단 기록](LOG.md)

## AI왕조실록 · 지시가 생긴 순간부터

[운영법](sillok/README.md) · [형식과 공개판 마감](sillok/CONTRACT.md) · [공개판](sillok/public.jsonl)

1. 해총이 지시·보류·의견을 정하면 사건 번호를 잡고 당시 사실, 대안, 위험, 결정 근거, 기대 결과와 재검토 조건을 남긴다. 기존 답변과 결정함의 원문은 유지한다. 본부의 결정 요약과 관련 문서의 지문을 실록에 연결한다.
2. 각 행동을 같은 사건에 잇고, 결과가 없는 지시는 대기로 남긴다. 반론·기각·실패도 기록한다. 이미 끝난 사건의 근거가 바뀌면 이의를 남기고 새 사건에서 이전 사건을 연결한다.
3. `python -X utf8 chief/queue_check.py`로 원문 누락을 확인한다. 실행할 수 없으면 현재 원격의 사건과 파일을 대조해 미확인 범위를 말한다. 쓰기 불가 시 미반영임을 알리고 다음에 재개한다. 조회만 하는 회차는 새 기록을 만들지 않는다.
4. 개인 메모·원본·사적 근거는 공개하지 않는다. 로컬 기록을 원격에 자동 복사하지 않는다. 독립 근거와 창립자 동의가 없는 자료는 모델에 넘기지 않는다.

## 멤버 참여와 검수

[참여 방법](sillok/TEAM.md)에서 지정한 형식으로 본부의 공개 가능한 변경을 표시한다. 일반 보고의 누락·중복·모순은 해총, 기술 판본과 재현은 셜록이 담당한다. 해총 결정의 검수는 [RUM 검수판](https://github.com/hibi89/RUM/blob/review/hae-chief/STATUS.md)에서만 확인한다. 다른 사람의 승인이나 이전 판본의 판정을 가져오지 않는다. 반론을 지우지 않는다. 로컬 장부가 있을 때 `python -X utf8 chief/sillok/team.py report`는 네트워크 없이 읽는다. 조회 실패는 미확인으로 표시한다.

## 설계 판본 관리

[통합 최종설계](https://github.com/hibi89/hackathon-command-center-2026/tree/hae/architecture) · [고정판 d7db157d9](https://github.com/hibi89/hackathon-command-center-2026/tree/d7db157d9daf28d8d4b6544f5adb9c0d96855df9) · [인계 일정](https://github.com/hibi89/hackathon-command-center-2026/blob/d7db157d9daf28d8d4b6544f5adb9c0d96855df9/hae/ROADMAP.md) · [검증 기록](https://github.com/hibi89/hackathon-command-center-2026/blob/d7db157d9daf28d8d4b6544f5adb9c0d96855df9/hae/QUALITY.md)

해총 점검 시 건의·답변·결정함과 함께 `hae-plan/*`의 변경을 확인한다. 통합판과 다르면 새 자료의 근거, 선행 작업, 영향받는 팀, 반대 사례부터 검토한다. [판본 비교 절차](https://github.com/hibi89/hackathon-command-center-2026/blob/d7db157d9daf28d8d4b6544f5adb9c0d96855df9/hae/QUALITY.md)를 사용한다. 진척이 없으면 문서와 커밋을 반복하지 않는다. 설계 승인, 구현 후보, 독립 인수, 운영 승인, 실제 적용을 구별한다.

## 건의 점검 순서

멤버 누구나 해총에게 직접 묻는다. 짐머는 SMAX² 운영과 음향을 조율한다. 독립 인수는 셜록, 해총의 결론에 대한 독립 의견은 RUM이 맡는다. 안건별로 주 트랙·결과 책임자·다음 행동을 확인한다. 원문이 있으면 링크와 달라진 사실만 덧붙인다.

최신 hae-chief에서 [팀 건의함](inbox/README.md)과 [답변함](answers/README.md)의 파일명을 대조한다. 로컬 작업 사본에서는 `python chief/queue_check.py`로 미답변과 원문 누락을 찾는다. 답변이 있는 건도 그 뒤의 보완 내용을 확인한다. [결정 요청](decisions/README.md)은 각 파일에서 실제 결정 상태를 읽는다.

긴급한 손실·마감 위험을 먼저 살핀다. 같은 주제의 건의는 원문을 모두 연결한 뒤 공통점과 의견 차이를 정리한다. 해총이 직접 답할 수 있는 부분은 먼저 답한다. 권한 밖의 결정은 창립자에게 올리고 미결정 상태에서 실행하지 않는다. 자동 감시나 예약 작업은 없다.

## 어디를 먼저 볼까

| 질문 | 확인할 원본 |
|---|---|
| 제품이 실제로 바뀌었나? | [지도](MAP.md)에서 제품 저장소로 이동해 대상 브랜치의 최신 SHA, 변경 파일, 해당 버전의 시험 결과를 대조한다. |
| 팀 간 조정이 필요한가? | [SMAX 운영](https://github.com/hibi89/SMAX/tree/ops/square)과 [IL LABS 게시판](https://github.com/hibi89/IL-LABS/tree/board)에서 담당 범위와 반대 사례를 확인한다. |
| 개발 정책은 무엇인가? | [중앙 정본](https://github.com/hibi89/hackathon-command-center-2026/blob/kmong-productization/docs/strategy/OWNER_DEV_EXECUTION_CANONICAL_20261116.md) · [작업단위](https://github.com/hibi89/hackathon-command-center-2026/blob/kmong-productization/docs/strategy/GPT6_HIGH_STANDARD_WORK_UNIT_20261117.md) · 조사 기준 [35e3b9505](https://github.com/hibi89/hackathon-command-center-2026/commit/35e3b9505c86d0105bf92fed5d3dc4215a93ee5b) |
| 기존 자동화나 조사 기록은 어디 있나? | [원본 main](https://github.com/hibi89/hackathon-command-center-2026/tree/main) · [상품화와 수집](https://github.com/hibi89/hackathon-command-center-2026/tree/kmong-productization) · [일간](https://github.com/hibi89/hackathon-command-center-2026/tree/github-trending-daily) · [주간](https://github.com/hibi89/hackathon-command-center-2026/tree/github-trending-weekly) |
| 대회 진행 상황은? | [출품 구성](../projects/SOVIA.md)에서 작품별 근거로 이동한다. 참가 등록, 제출 접수, 본선, 수상을 따로 기록한다. |

해총은 어떤 판단이 필요한지 정리하고 근거를 연결한다. 짐머가 조율하는 SMAX² 운영 일정, 프로젝트별 구현과 독립 검증은 각 원본에서 관리한다. 전략 제안을 실행 지시로 바꾸지 않는다. 해총 방의 단독 `ㄱ`은 기존 GitHub App → HMAC Webhook → Vercel → Actions → 중앙 원장 자동화 임무에 한정한다.

## 공개 지도 점검

저장소 루트에서 Python 3.11로 실행한다. 첫 명령은 로컬 파일 두 개만 읽는다. 두 번째는 Git으로 지정한 공개 원격의 브랜치 목록만 읽고 원장과 비교한다.

```powershell
python chief/map.py
python chief/map.py --compare AXI
```

- 추가·변경·미관측을 구별한다. 권한 변경이나 네트워크 오류가 있다면 삭제로 판정하지 않는다. 조회 실패나 빈 응답은 오류로 끝난다.
- 지도는 개편 직전의 기준점이다. 이 저장소를 비교할 때 새로 만든 hae-chief가 추가로 표시되는 것이 정상이다. SHA가 같아도 브랜치의 목적까지 같다고 볼 수 없다.
- 새 기준점을 만들 때는 공개 여부와 기본 브랜치를 다시 확인하고 공개 자료만 별도로 수집한다. [public.json](public.json)의 날짜와 저장소별 heads를 수정하고 `python chief/map.py --render`로 지도를 다시 만든 뒤 검사를 반복한다. 이 명령은 로컬 MAP.md만 갱신한다.
- 변경 의도와 시험 증거는 원본에서 별도로 확인한다. 비공개 저장소 목록, 고객 자료, 계정 정보와 대화 원문은 이 공개 브랜치에 기록하지 않는다.

## 다음 인계

1. 최신 원격과 기준 SHA를 대조한다. [상태](../STATUS.md)와 [인계](../HANDOFF.md)의 과거 날짜를 현재 상태로 읽지 않는다.
2. [검토 목록](PRIORITIES.md)에서 새 증거로 판단이 달라진 항목만 갱신하고 [기록](LOG.md)에 이유를 남긴다.
3. 원본 프로젝트와 충돌하면 제품별 최신 설계·코드·검증 근거를 우선 확인한다. 전략본부에서 다른 팀의 완료 판정이나 출시 승인을 대신하지 않는다.

## 과거 기록 복구

분기 기준은 [main 63c22334c](https://github.com/hibi89/hackathon-command-center-2026/tree/63c22334c6e1370ff495f55121ae59fa105208ce)이다. [기존 첫 화면](https://github.com/hibi89/hackathon-command-center-2026/blob/63c22334c6e1370ff495f55121ae59fa105208ce/README.md)과 [기존 인계](https://github.com/hibi89/hackathon-command-center-2026/blob/63c22334c6e1370ff495f55121ae59fa105208ce/HANDOFF.md)를 원문 그대로 열 수 있다. 복구가 필요하면 이전 커밋에서 해당 파일만 비교해 새 커밋으로 복원한다.
