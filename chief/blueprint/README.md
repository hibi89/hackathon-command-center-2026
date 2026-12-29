# IL LABS 통합 최종설계 2.0

> [해총 운영 설계 3.0](../LOCAL_FIRST.md)이 현재 우선순위와 책임 기준이다. 아래의 역할·사업 분류와 오프라인 2.0은 이전 설계 자료다.

**2026년 12월 29일 KST · 해총 · 설계 기준판**　[현재 인계판](../NOW.md) · [지시문 작성](direct.md) · [연결 규격](transfer.md) · [입력과 기대 결과](cases.md) · [작업 색인](index.json)

한 사람이 목표와 한도를 정한다. 개인 PC에서 허용된 절차를 수행하고, 중단 뒤 같은 자리에서 이어서, 실제로 다시 열 수 있는 파일과 판단이 필요한 예외를 받는 것이 목표다. 어느 자료가 바뀌었는지, 계산이 어디에서 왔는지, 잘못되면 어느 판본까지 되돌릴 수 있는지 확인할 수 있어야 한다.

**지금은 설계와 인계 단계다.** 검수는 별도 재개 요청을 기다린다. 이 판본으로 업무가 배정되거나 구현률·제품 인수·직장 사용·출시 권한이 바뀌지 않는다.

**[오프라인 작업대 열기](offline-2.0.html)**　GitHub에서 Download raw file로 저장한 뒤 브라우저로 연다. 검색·단계 선택·지시문 복사에 서버가 필요 없다. 2.0 발행 시점의 사본이므로 이후 변경은 이 브랜치의 문서를 따른다. 기존 1.0 작업대의 개인 JSON을 가져오지 않는다.

## 다음 5분에 읽을 것

1. 최신 [해총 인계판](../NOW.md)에서 이번 트랙과 보류를 확인한다. 아래에서 해당 카드 한 장을 연다.
2. High는 직접 선행과 한 카드 전체, Medium은 번호 뒤에 .1, .2, .3 중 하나를 붙여 한 단계만 다룬다. 양쪽 모두 같은 완료 조건을 적용한다. [새 방용 문장과 답변 예시](direct.md)를 참조한다.
3. 실제 제품 변경 전에는 담당 원본의 현재 브랜치, 사용자 지시, 선행 근거와 허용 위치를 다시 확인한다. 판본이 달라졌다면 차이가 영향을 주는 단계만 보류한다.

| 이번 목적 | 처음 볼 카드 | 도착점 |
|---|---|---|
| [개인 ICMA](tracks/personal.md) | [RESUME-01.1](tracks/personal.md#resume-01) · 합성 주문 E에서 판단할 질문 | 설계 한 장으로 로컬 제작·검증·복구를 잇고, 낯선 문제에서 스스로 고른 연구 방법을 반증한다. |
| [IL LABS 사업](tracks/business.md) | [PF-01.1](tracks/business.md#pf-01) · 가상 단가표 네 행 | 검토 시간을 줄이는 대행의 실제 재구매와 수익성을 확인한 뒤 필요한 범위만 구매팀 도구로 이전한다. |
| [직장 HAE](tracks/workplace.md) | [WP01.1](tracks/workplace.md#wp01) · 발송 없이 열린 접수 정리 | 한 문장으로 시작해 검산 가능한 보고서와 근거 파일을 받고, 후속 변경과 복구를 마친다. 가상 설계만 허용한다. |

### 한 건이 연결되는 길

```mermaid
flowchart TD
  U["사용자 · 목표와 금지 조건"] --> H["HAE · 목표와 성공 조건"]
  H --> P["계획 후보와 지원 공백"]
  P --> L["LA · 지원 목록과 위임 대조"]
  S["SMAX² · 점유와 재개 규칙"] --> L
  L --> X["허용된 연산과 업무 부품"]
  AX["AXI · 검증된 AXNODE"] --> X
  L --> D["필요할 때만 DBVORA 업무 DB"]
  X --> V["원본과 재열기 대조"]
  D --> V
  V --> R["완성 파일 또는 부분본과 예외"]
  R --> H
  L -.-> A["SOVIA · 실제 행동과 위임 대조"]
  C["연구 · 독립 합성 반례"] --> T["비관여자 재현과 사용 조건"]
  T --> M["AXMART³ · 철회 가능한 후보판"]
  M -.-> AX
```

파일이 없어도 원인이 보이게 한다. 예를 들어 열린 요청 두 건은 읽었는데 출력 부품이 없으면, 읽은 두 행과 만들지 못한 파일을 나눠 보여 준다. 수정 요청은 새 판본으로 받고 기존 마감·상한·발송 금지를 유지한다. [실제 필드와 실패 시 복구 순서](transfer.md)에 따라 누락된 단계와 후속 결과만 다시 연다.

## 역할별 최종 산출물

공식 명단의 12항목에는 창립자와 마스코트가 포함된다. 연구 노트와 교육을 더해 14개 역할 설계다. 아래 각 이름을 열면 세 트랙에서 기여할 범위와 전달 대상이 나온다. 역할 이름으로 작성자나 실제 담당 수락을 추정하지 않는다.

| 역할 | 끝에 남길 것 | 세 단위 |
|---|---|---|
| [월트 푸어먼](roles/poorman.md) | 어떤 일을 맡기고 어떤 결정은 직접 내릴지 한 장에 표시한 위임표와, 언제든 멈출 수 있는 결정함 | [WORK-01](roles/poorman.md#work-01) · [WORK-02](roles/poorman.md#work-02) · [WORK-03](roles/poorman.md#work-03) |
| [해총](roles/chief.md) | 과제별 필요성·선행 조건·반대 증거·책임자·재검토일을 연결한 포트폴리오와 의사결정 원장 | [HQ-01](roles/chief.md#hq-01) · [HQ-02](roles/chief.md#hq-02) · [HQ-03](roles/chief.md#hq-03) |
| [한스 짐머](roles/zimmer.md) | 연구실의 공유 기록, 회사별 업무 실행과 복구를 잇는 SMAX² 운영 환경과 장면별 음성 선택실 | [SQ-01](roles/zimmer.md#sq-01) · [SQ-02](roles/zimmer.md#sq-02) · [SQ-03](roles/zimmer.md#sq-03) |
| [피카소](roles/picasso.md) | 단독 설치할 수 있는 구매·물류 도구와, 요청별 결과가 원본과 왜 달라졌는지 재구성하는 뢴트겐 | [BUY-01](roles/picasso.md#buy-01) · [BUY-02](roles/picasso.md#buy-02) · [BUY-03](roles/picasso.md#buy-03) |
| [폰 노이만](roles/von-neumann.md) | 작은 PC에서 검증된 처리 절차를 재조합하는 AXI 실행기와 이동 가능한 AXNODE 묶음 | [AX-01](roles/von-neumann.md#ax-01) · [AX-02](roles/von-neumann.md#ax-02) · [AX-03](roles/von-neumann.md#ax-03) |
| [리처드 파인만](roles/feynman.md) | 물리 원리에서 추린 CPU 계산 후보와 강한 고전 방식의 교체 가능성을 재현하는 벤치마크 | [PHY-01](roles/feynman.md#phy-01) · [PHY-02](roles/feynman.md#phy-02) · [PHY-03](roles/feynman.md#phy-03) |
| [피터 빅셀](roles/peter.md) | 무작위 결합과 논리적 선택을 같은 예산에서 겨루게 하는 실험집과 반례 목록 | [DEC-01](roles/peter.md#dec-01) · [DEC-02](roles/peter.md#dec-02) · [DEC-03](roles/peter.md#dec-03) |
| [에디슨](roles/edison.md) | 새 도구를 넣고 뺐을 때의 순효과를 재현할 수 있는 비교 실험실과 채택 의견서 | [ED-01](roles/edison.md#ed-01) · [ED-02](roles/edison.md#ed-02) · [ED-03](roles/edison.md#ed-03) |
| [월트 리치먼 연구 노트](roles/richman.md) | 질문·가설·반례·검토 중단선을 이어 보는 실험 노트와 협력 방식 선택 기준 | [IA-01](roles/richman.md#ia-01) · [IA-02](roles/richman.md#ia-02) · [IA-03](roles/richman.md#ia-03) |
| [가우디](roles/gaudi.md) | 판단이 멈춘 이유와 다음 행동을 사용자가 직접 확인하고 복구하는 회사 홈과 오프라인 열람 화면 | [WEB-01](roles/gaudi.md#web-01) · [WEB-02](roles/gaudi.md#web-02) · [WEB-03](roles/gaudi.md#web-03) |
| [스필버그](roles/spielberg.md) | 검증된 장면만 골라 어떤 조건이 결과를 바꿨는지 보여 주는 재편집 가능한 시연 제작 묶음 | [FILM-01](roles/spielberg.md#film-01) · [FILM-02](roles/spielberg.md#film-02) · [FILM-03](roles/spielberg.md#film-03) |
| [영일(01) · 가우디 관리](roles/youngil.md) | 소리 없이도 쓰이고 원할 때만 반응하는 IL LABS의 안내 자산과 사용 규격 | [YI-01](roles/youngil.md#yi-01) · [YI-02](roles/youngil.md#yi-02) · [YI-03](roles/youngil.md#yi-03) |
| [아카데미](roles/academy.md) | 초보자가 실제 의사결정을 연습하고 자신의 설계를 반증하는 12단원 120강과 회사 시뮬레이션 실습실 | [EDU-01](roles/academy.md#edu-01) · [EDU-02](roles/academy.md#edu-02) · [EDU-03](roles/academy.md#edu-03) |
| [셜록 홈즈](roles/sherlock.md) | 후보 판본별 허용 범위와 반례, 복귀 조건을 담은 독립 인수시험 묶음 | [QA-01](roles/sherlock.md#qa-01) · [QA-02](roles/sherlock.md#qa-02) · [QA-03](roles/sherlock.md#qa-03) |
| [RUM 독립 헌장](https://github.com/hibi89/RUM/blob/72b150176ea9ebafd5b3994e08370c6523798af2/CHARTER.md) | 해총 판단의 원본·반례·누락·권한을 대조해 창립자에게 직접 의견을 낸다. 자체 관여분은 회피한다. | 본부 배정 대상에서 제외 |

### 독립 검토와 진행 관리

**RUM의 위치**　해총은 선택지와 반대 근거, 사용한 원본과 적용 범위를 남긴다. RUM은 요청된 검수에서 원본 판본, 이해충돌, 누락, 승인 범위를 별도로 대조하고 창립자에게 직접 보고한다. [사건 이력과 반론](https://github.com/hibi89/RUM/tree/review/hae-chief)은 RUM이 관리한다. 해총은 검수 요청·판정·수정·철회 기록을 대필하지 않는다. 독립 판정자가 관여자라면 미실시 상태를 유지한다.

**작업 제안과 결정**　멤버가 위임 안에서 방법을 선택한다. 예를 들어 014와 WP05에 같은 출력 결함이 있으면 해총은 HQ-02에서 실제로 같은 부품판인지 먼저 확인한다. 공통 수정은 한 곳에 제안하고, 가격표의 문자 품번과 보고서의 목표 합계는 각각 다른 합성 자료와 판본에서 다시 확인한다. 짐머는 복구·점유가 얽힐 때 참여한다. 문제없는 연구는 그대로 둔다.

### 작업번호로 바로 찾기

- 개인　[RESUME-01](tracks/personal.md#resume-01) · [BRIEF-01](tracks/personal.md#brief-01) · [PART-01](tracks/personal.md#part-01) · [BUILD-01](tracks/personal.md#build-01) · [ACCEPT-01](tracks/personal.md#accept-01)
- 사업　[PF-01](tracks/business.md#pf-01) · [PF-02](tracks/business.md#pf-02) · [PF-03](tracks/business.md#pf-03) · [PF-04](tracks/business.md#pf-04)
- 직장　[WP01](tracks/workplace.md#wp01) · [WP02](tracks/workplace.md#wp02) · [WP03](tracks/workplace.md#wp03) · [WP04](tracks/workplace.md#wp04) · [WP05](tracks/workplace.md#wp05) · [WP06](tracks/workplace.md#wp06) · [WP07](tracks/workplace.md#wp07) · [WP08](tracks/workplace.md#wp08) · [WP09](tracks/workplace.md#wp09) · [WP10](tracks/workplace.md#wp10)

역할 42개에 개인 5개, 사업 4개, 직장 10개를 연결했다. **61개 번호와 183개 세부 단계는 찾기 위한 구분이다.** 예컨대 PF-01의 검토표는 BUY-01의 후보 근거가 될 수 있다. 같은 파일·시간·실적을 두 번 세지 않으며 이 수치를 제품 완성률의 분모로 쓰지 않는다. 개인의 BRIEF·PART·BUILD·ACCEPT와 WP 번호는 기존 설계에서 가져왔다. RESUME-01과 PF-01~04는 이 판본에서 붙인 연결 번호다.

## 무엇을 마치면 다음 투자로 넘어가는가

아래는 공통 부품을 연결해 인수할 순서다. 이미 위임된 독립 작업이나 개인 연구의 시작 허가로 쓰지 않는다. 카드의 선행은 해당 활동에 필요한 자료이고, 여기의 관문은 여러 부품을 묶어 판단할 때 확인한다.

| 구간 | 연결할 기존 작업 | 확인해야 할 장면 |
|---|---|---|
| G0 · 권한과 재개 | WORK-01, HQ-01, SQ-01 | 목표·사본·금지·복구 위치를 식별한다. 재전달과 보완을 구별한다. |
| G1 · 첫 검토본 | AX-01, BUY-01, WEB-01, QA-01 | E1에서 네트워크·모델 없이 3→8과 중복 방지를 확인한다. E2에서 상품이 같아도 승인판이 다른 주문을 보류하고 해당 건만 정정한다. |
| G2 · 사용처 연결 | BUY-02·03, SQ-02, AX-02, WEB-02, QA-02, WORK-02 | 견적과 실제 출고를 분리한다. 관측 하나가 끊겨도 남은 근거를 찾고 철회 영향을 따라간다. |
| G3 · 제한 도입 후보 | SQ-03, QA-03, AX-03, WORK-03, HQ-02·03 | E3은 회사별 격리, E4는 기술 철회와 직간접 사용처 복구다. 통과 뒤에도 도입 결정은 별도다. |
| 연구 | DEC·PHY·ED·IA 각 01~03 | E5는 미지 입력에 같은 예산으로 정정·새 오답·위험한 확정·과잉 보류와 총비용을 비교한다. 검증된 후보만 G2 사본에 건넨다. |
| 설명·교육 | WEB-03, YI·FILM·EDU 각 01~03 | E6에서 처음 보는 사람이 구두 도움 없이 근거를 찾고 다른 업무의 복구를 설명한다. 무음·자산 제거 뒤에도 핵심 경로를 유지한다. |

### 현황을 잘못 읽지 않는 법

- 합성 연습의 Linux 기록은 [검증 당시 범위](https://github.com/hibi89/hackathon-command-center-2026/blob/d7db157d9daf28d8d4b6544f5adb9c0d96855df9/hae/QUALITY.md)다. 실기기·장기 운전·미지 평가·통합 인수는 각각 별도 근거를 요구한다.
- 014의 가격 검토를 사람이 해 볼 수 있어도 제품 구현·입금·두 번째 결제는 각기 다른 사실이다. WP의 LA·SOVIA·DBVORA 전담자가 확인되지 않은 칸은 미배정으로 둔다. 해총은 목표와 공백을 조정한다.
- 멤버가 수행한 결과는 해당 제품·연구 원본에 한 번만 남긴다. [해총 실록](../sillok/README.md)에는 선택과 근거만, 해총에 대한 독립 검수는 RUM에만 둔다. 셜록은 제품 기술 검증을 맡는다. 자동 호출·수집·권한 확대는 없다.

**설계 기준 원본**　[변경 전 본부](https://github.com/hibi89/hackathon-command-center-2026/tree/a5a364b5c1347df95c466a8a494e9d8d58d64b8f) · [통합 1.0과 역할 14개](https://github.com/hibi89/hackathon-command-center-2026/tree/d7db157d9daf28d8d4b6544f5adb9c0d96855df9) · [사업](https://github.com/hibi89/hackathon-command-center-2026/tree/048c7407eb08ae9c6c022ed90eadcc6b18ba567f) · [직장](https://github.com/hibi89/hackathon-command-center-2026/tree/460e754f955d25c8935bd427fa0f79045186ee86) · [조직 운영 체제](../ORGANIZATION.md) · [세 트랙 운영법](../THREE_TRACKS.md)

설계의 책임·선행·연결은 운영 제안이다. 제품별 원본과 이미 확정된 요구를 유지한다. 변경이 생기면 고정판과 최신판을 대조하고 달라진 연결부터 재검토한다.
