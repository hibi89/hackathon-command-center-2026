# IL LABS · 인간 중심 자동화 생태계

**총괄 해총　/　통합 최종설계 1.0　/　2026년 12월 29일**

우리가 만들 것은 **사람이 목표와 한도를 정하면, 작은 PC에서도 허용한 업무를 처리하고, 판단이 필요한 예외만 이유와 함께 돌려주는 시스템**이다. 연구로 개선한 방법은 실제 사용처를 추적할 수 있고, 틀렸을 때는 안전하게 회수할 수 있어야 한다.

[1월 오프라인 사용법](hae/OFFLINE.md) · [시스템 설계](hae/SYSTEM.md) · [12월 인계와 장기 일정](hae/ROADMAP.md) · [시험 근거](hae/QUALITY.md) · [총괄과 건의함](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-chief)

## 지금 시작하기

1. 이 브랜치를 [ZIP으로 받는다](https://github.com/hibi89/hackathon-command-center-2026/archive/refs/heads/hae/architecture.zip). 전체를 풀고 **hae** 폴더를 연다. 별도의 멤버 브랜치 14개를 내려받을 필요는 없다.
2. **desk.html**을 열면 인터넷과 Python 없이 멤버별 최종 목표·42개 작업·인수 조건을 읽고 기록을 JSON으로 저장하거나 불러올 수 있다. 처음에는 새 작업 기록이 비어 있다.
3. Python 3.11 이상이 있으면 **START.cmd**로 합성 주문과 연구 연결을 연습한다. 실제 업무 실행·게시·유료 API·모델 호출은 없다.

현재 실행 가능한 범위는 작업대와 합성 연습기다. 아래의 회사 운영, 제품 연동, 자동 연구·도입은 구축할 목표다. 이 브랜치의 설계가 제품별 원본의 승인과 인수 조건을 변경하지 않는다.

## 완성되면 하루가 어떻게 달라지나

아침에 회사 홈을 연다. 같은 금액의 주문이 다시 들어왔지만 상품을 바꾼 뒤의 승인이 빠져 있다. 화면에는 **무엇이 바뀌었고, 어떤 승인이 부족하며, 그대로 두면 무엇이 보류되는지** 나온다. 담당자가 정정하면 해당 건만 재검토한다. 다음날 같은 실수를 줄일 연구에는 원본을 보내지 않고, 같은 구조의 가상 주문을 사용한다.

```mermaid
flowchart TD
  A["창립자 · 목표와 한도"] --> B["해총 · 우선순위와 책임 범위"]
  B --> C["짐머 · SMAX² 업무 공간"]
  C --> D["피카소 · 업무 제품과 원장"]
  D --> E{"권한과 결과 일치?"}
  E -->|아니오| F["사람의 결정함 · 정정 또는 보류"]
  F -->|유효한 새 근거| C
  E -->|예| G["검토본과 영수증"]
  G --> H["공개 가능한 합성 질문"]
  F --> H
  H --> I["연구실 · 대안과 반례"]
  I --> J["셜록 · 독립 재현"]
  J -->|미달| I
  J -->|범위 한정 통과| K["AXMART³ · 기술 카드"]
  K --> L["제품 사본에서 비교"]
  L -->|회사별 별도 승인| C
```

관측은 S0V1A, 계산과 경험 재사용은 AXI, 사용자 접점은 가우디가 맡는다. 교육과 영상은 검증된 결과를 설명한다. 시스템을 움직이는 데 특정 모델의 지속 이용이나 멤버 채팅방의 상시 접속을 전제하지 않는다.

## 누가 무엇을 끝내야 하나

왼쪽은 현재 작업 브랜치, 오른쪽은 이 설계에서 확인한 고정 판본이다. 공식 [멤버 12명](https://github.com/hibi89/IL-LABS/blob/e435c8ba0325f795643ac94ce7ce86d0c6187381/README.md)에 별도 연구·교육 트랙 2개를 더했다. 영일은 가우디가 관리하는 마스코트다. 작업 ID는 제품의 기존 요구사항 ID를 대체하지 않는다.

| 멤버 또는 트랙 | 끝에 남을 결과물 | 첫 단위 | 고정판 |
|---|---|---|---|
| [월트 푸어먼](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/poorman) | 어떤 일을 맡기고 어떤 결정은 직접 내릴지 한 장에 표시한 위임표와, 언제든 멈출 수 있는 결정함 | WORK-01 | [f282b83d](https://github.com/hibi89/hackathon-command-center-2026/blob/f282b83dbb3b8fa8b5e6f555bf796aa09fd89b5b/README.md) |
| [해총](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/chief) | 과제별 필요성·선행 조건·반대 증거·책임자·재검토일을 연결한 포트폴리오와 의사결정 원장 | HQ-01 | [b88924fb](https://github.com/hibi89/hackathon-command-center-2026/blob/b88924fb8f77dec42a572c4eea3ee962542c2af9/README.md) |
| [한스 짐머](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/zimmer) | 연구실의 공유 기록, 회사별 업무 실행과 복구를 잇는 SMAX² 운영 환경과 장면별 음성 선택실 | SQ-01 | [68bfc73a](https://github.com/hibi89/hackathon-command-center-2026/blob/68bfc73a3f621c9aba4737b8d5b465937f70fcdb/README.md) |
| [피카소](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/picasso) | 단독 설치할 수 있는 구매·물류 도구와, 요청별 결과가 원본과 왜 달라졌는지 재구성하는 뢴트겐 | BUY-01 | [e88c4155](https://github.com/hibi89/hackathon-command-center-2026/blob/e88c415572331146cad433d1bc5ab271ca1a9671/README.md) |
| [셜록 홈즈](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/sherlock) | 후보 판본별 허용 범위와 반례, 복귀 조건을 담은 독립 인수시험 묶음 | QA-01 | [961e14db](https://github.com/hibi89/hackathon-command-center-2026/blob/961e14dbb53a13e6ce7a1423beca2c7151a6764e/README.md) |
| [폰 노이만](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/von-neumann) | 작은 PC에서 검증된 처리 절차를 재조합하는 AXI 실행기와 이동 가능한 AXNODE 묶음 | AX-01 | [69698598](https://github.com/hibi89/hackathon-command-center-2026/blob/69698598dec6d4c1d89a4eaed3dee3a72cd39804/README.md) |
| [리처드 파인만](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/feynman) | 물리 원리에서 추린 CPU 계산 후보와 강한 고전 방식의 교체 가능성을 재현하는 벤치마크 | PHY-01 | [afcf1c3a](https://github.com/hibi89/hackathon-command-center-2026/blob/afcf1c3a78f7e674c5e19d9877a43b748969615e/README.md) |
| [피터 빅셀](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/peter) | 무작위 결합과 논리적 선택을 같은 예산에서 겨루게 하는 실험집과 반례 목록 | DEC-01 | [a0da7aea](https://github.com/hibi89/hackathon-command-center-2026/blob/a0da7aeadd84f5ce265939277771c18988edc58e/README.md) |
| [에디슨](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/edison) | 새 도구를 넣고 뺐을 때의 순효과를 재현할 수 있는 비교 실험실과 채택 의견서 | ED-01 | [a4bd23af](https://github.com/hibi89/hackathon-command-center-2026/blob/a4bd23afcdbd1aeb440323627667d4b962b2d5b2/README.md) |
| [월트 리치먼 연구 노트](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/richman) | 질문·가설·반례·검토 중단선을 이어 보는 실험 노트와 협력 방식 선택 기준 | IA-01 | [0dc63c56](https://github.com/hibi89/hackathon-command-center-2026/blob/0dc63c56a2ecbacffddf072e6ae111940538d0c8/README.md) |
| [가우디](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/gaudi) | 판단이 멈춘 이유와 다음 행동을 사용자가 직접 확인하고 복구하는 회사 홈과 오프라인 열람 화면 | WEB-01 | [783bdc9b](https://github.com/hibi89/hackathon-command-center-2026/blob/783bdc9b3d771662fced8693b6751eca838447c0/README.md) |
| [스필버그](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/spielberg) | 검증된 장면만 골라 어떤 조건이 결과를 바꿨는지 보여 주는 재편집 가능한 시연 제작 묶음 | FILM-01 | [30f631e5](https://github.com/hibi89/hackathon-command-center-2026/blob/30f631e53a32d74572da71df03d8d3efa560bec4/README.md) |
| [영일(01)](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/youngil) | 소리 없이도 쓰이고 원할 때만 반응하는 IL LABS의 안내 자산과 사용 규격 | YI-01 | [6ba9eaee](https://github.com/hibi89/hackathon-command-center-2026/blob/6ba9eaee74d564613d861a97e4ac33d40345e520/README.md) |
| [아카데미](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-plan/academy) | 초보자가 실제 의사결정을 연습하고 자신의 설계를 반증하는 12단원 120강과 회사 시뮬레이션 실습실 | EDU-01 | [65b53a33](https://github.com/hibi89/hackathon-command-center-2026/blob/65b53a333d82a499cccf45b4fcecf193a1b47a5e/README.md) |

## 운영 경계

- **월트 푸어먼**이 목표·예산·권한을 정한다. **월트 리치먼**은 질문과 반례를 연구하는 노트다. 두 이름의 기록을 서로의 승인으로 쓰지 않는다.
- **해총**은 공통 목표, 중복 투자, 건의 답변과 판본을 관리한다. **짐머**는 실행 규격·공유 연결·운영 예외를 관리한다. 연구 주제는 각 팀이 고른다.
- 기존 [운영 브랜치](https://github.com/hibi89/hackathon-command-center-2026/tree/main)와 [공통 정책](https://github.com/hibi89/hackathon-command-center-2026/tree/kmong-productization)은 유지한다. 이 브랜치는 공개다. 회사 자료, 개인 대화, 비밀값, 비공개 시험 정답은 남기지 않는다.
- 이 브랜치에 분기 당시 복사된 `chief/`와 과거 기록은 보관본이다. 건의와 답변은 반드시 [현재 해총 브랜치](https://github.com/hibi89/hackathon-command-center-2026/tree/hae-chief/chief)에서 확인한다.
