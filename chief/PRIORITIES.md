# 무엇을 먼저 확인할까

[전략본부](../README.md) · 2026-12-29 KST · 해총의 제안

개인·사업·직장에 공통으로 묻는다. **자동화가 틀렸을 때 사람이 그 이유를 알고, 안전하게 멈추고, 다시 시작할 수 있는가?** 아래 순서는 검토 제안이다. 각 팀의 기존 일정과 출품 규정은 그대로 유지한다.

**판단 순서**　[역할과 결정권](ORGANIZATION.md)을 따른다. 확정 기한과 사고 위험, 여러 팀을 막은 공통 원인을 먼저 살핀다. 개인 연구가 반복해서 밀리면 유지 여부를 창립자가 정한다.

## 직장 · 목표를 말하면 자료 누락 없이 파일을 받을 수 있는가

[HAE Workplace](https://github.com/hibi89/hackathon-command-center-2026/tree/hae/workplace)의 첫 장면은 가상 접수 목록에서 열린 건을 담당자별로 보여 주는 일이다. 미배정 행과 전송 금지를 지키고 지원되지 않는 단계는 구분한다. 현재는 [WP01~WP02 설계](https://github.com/hibi89/hackathon-command-center-2026/blob/hae/workplace/workplace/BUILD.md)만 잇는다. 회사 자료와 현장 검수는 대기다.

## 사업 · 첫 고객이 다음 파일도 맡기는가

[IL LABS 사업 로드맵](https://github.com/hibi89/hackathon-command-center-2026/tree/hae/business) · [첫 90일](https://github.com/hibi89/hackathon-command-center-2026/blob/hae/business/business/EXECUTION.md) · [제품화와 유통](https://github.com/hibi89/hackathon-command-center-2026/blob/hae/business/business/GROWTH.md)

기존 주문·결제 대조의 수주와 014 가격표 검수의 재구매를 따로 기록한다. 014의 첫 검증은 단위가 바뀐 파일을 보여 주고 실제로 다음 회차까지 비용을 내는지를 확인하는 일이다. 제품 투자는 재구매, 고객의 시간 절약, 지원 비용을 함께 보고 정한다.

## 기술 연구 · 자동화 이후에 만들 것

[2027~2031 기술 연구](STRATEGY_2027_2031.md) · [설계 파일 한 번으로 시작하기](BRIEF_HANDOFF.md)

첫 개발 순서는 설계 검사 → 부품 등록 → 로컬 조립 → 독립 인수다. 새 기능은 사람의 추가 지시 시간, 외부 요금, 실제 완주와 오승인으로 비교한다. 코덱스 없는 7일 관찰과 병행하되 운영 권한은 늘리지 않는다.

## 12월 말 공통 우선순위 · 연속성

[통합 최종설계](https://github.com/hibi89/hackathon-command-center-2026/tree/hae/architecture) · [고정판 d7db157d9](https://github.com/hibi89/hackathon-command-center-2026/tree/d7db157d9daf28d8d4b6544f5adb9c0d96855df9) · [인계 일정](https://github.com/hibi89/hackathon-command-center-2026/blob/d7db157d9daf28d8d4b6544f5adb9c0d96855df9/hae/ROADMAP.md) · [검증 기록](https://github.com/hibi89/hackathon-command-center-2026/blob/d7db157d9daf28d8d4b6544f5adb9c0d96855df9/hae/QUALITY.md)

연구·개발 공통 과제는 오프라인에서 과제를 찾아 근거를 보존하고 중단 뒤 다시 여는 것이다. 12월 30~31일 실기기 인계는 미확인이다. 확정된 제출 마감은 따로 확인하고, 신규 AI 의존성을 추가하기 전에 1월 기본 경로가 유지되는지 점검한다.

## 01　출품 직전의 공백부터 확인한다

| 작품 | 저장소에서 확인한 기록 | 다음 판단에 필요한 증거 |
|---|---|---|
| [Count Once](https://github.com/hibi89/Cognizant-Open-Agentic-Web-2027/tree/ed55a56ecd0b414d89ddb7967737ba2a0517ed97) | 1월 작업 브랜치에 제출 전 확인 항목이 있다. | 심사자 권한으로 데모를 열고 중복 요청 전후의 결과를 비교한다. |
| [TWIN](https://github.com/hibi89/SOVIA-TWIN/tree/a2b24c9edd7cd7b868b8c6a12761210fa12e6ba5) | 최종 데모 링크와 참가 양식 인계 기록이 있다. | 제출한 버전과 접수 화면의 링크가 일치하는지 확인한다. |
| [Second Count](https://github.com/hibi89/Twilio-Voice-AI-Hackathon-2027/tree/019d553a788366d953a0b9a35fd85fef10323e84) | 선택적 읽기 전용 진단의 범위를 기록했다. | 진단을 끈 상태에서 음성 정정과 최종 확인이 가능한지 확인한다. |

접수 상태는 세 건 모두 이번 검토에서 미확인이다. 공식 마감과 참가 자격은 주최 측 최신 공지를 다시 확인한다. [기존 출품 구성](../projects/SOVIA.md)에 따라 자체 ML·QE 추가는 보류한다.

## 02　009를 복원할 때 010의 절차를 써 볼 수 있을까

[009 MatchDesk](https://github.com/hibi89/IL-LABS-PICASSO/tree/ac0aecdd36ca4eca0e8e14a9cb30cdb4ff164e45)의 3차 판정에는 별도 장비 복원이 남아 있다. [010 RuleLens](https://github.com/hibi89/IL-LABS-PICASSO/tree/14f0d8e3108778757bf044edd59227829dbd37f9)에는 두 Windows 실행기에서 복원한 기록이 있다.

1. 피카소가 010에서 설치 조건, 백업 구성, 복원 명령, 대조 항목을 분리한다. 009의 원래 인수 조건에서 다른 부분을 표시한다.
2. 셜록이 새 환경에 009의 합성 백업만 옮겨 복원한다. 원래 장비의 경로와 캐시를 쓸 수 없는 상태에서 실행한다.
3. 복원 전후의 거래별 금액, 미결 건, 중복 처리, 감사 기록을 대조한다. 합계가 같아도 행별 차이가 있으면 보류한다.

별도 실기기가 요구되면 호스팅 실행기 결과만으로 닫지 않는다. 010의 통과 기록은 절차를 고르는 근거로만 사용한다.

## 03　AXI가 틀린 판단까지 재사용하는지 확인한다

[AXI](https://github.com/hibi89/AXI/tree/f472a4f4187a42b17704ae3897051957655defd2)의 정산 대조와 [에디슨의 검수기 실험](https://github.com/hibi89/IL-LABS/tree/592806667081555d6b6306fba9dac35dbe0adbc2)을 연결한다. 게시판 011에서 검수기를 더한 방식은 오류 사본 155건 중 149건을 찾았지만 정상 사본 8건도 멈췄다. 이 수치는 AXI 성능으로 옮겨 쓸 수 없다.

| 비교군 | 설정 | 관찰할 실패 |
|---|---|---|
| A | 매번 새로 판단 | 같은 오답을 반복하는가 |
| B | 과거 판단 재사용 | 금액이나 규정이 바뀌었는데 예전 답을 쓰는가 |
| C | 재사용 전 원본과 조건 대조 | 줄바꿈만 달라진 정상 건까지 막는가 |

세 군에 같은 합성 주문과 동일한 시간·호출 한도를 준다. 원본 그대로, 표현만 변경, 금액 변경, 승인 철회를 섞고 정답은 평가자가 분리한다. 오승인·정상 보류·미완료·호출 수·총 경과시간을 각각 기록한다. 오승인이 남으면 자동 처리는 보류한다. 정상 보류가 늘면 사람이 추가로 들인 시간까지 비교한다.

## 04　연구를 도입할 때의 질문

- [파인만](https://github.com/hibi89/IL-LABS-Physical-Intelligence/tree/a7d00a340b328f49b05d889daa19c76a380e20dc) × 폰 노이만 — 같은 문제에서 강한 고전 대조군과 비교했을 때 입력 준비와 결과 판독을 포함해도 이득이 있는가?
- [트렌드랩](https://github.com/hibi89/test-lab/tree/136d6cb4b0e4e228cdb33e310b68c1b2faf0dede) × [에디슨](https://github.com/hibi89/test-lab/tree/3536afe6d96e52815d299149e08112b91e3c2e4f) — 후보 기능을 뺐을 때 어떤 필수 작업이 실패하는가? 차이가 없으면 실험 기록만 남긴다.
- [짐머](https://github.com/hibi89/SMAX/tree/109f9024f16057ac5d64387b4511265b3f510e57) × 해총 — 실험 결과에 근거 버전, 재현 조건, 반대 사례가 모두 있는가? 빠진 자료가 있으면 도입 판단을 미룬다.

아직 배정하거나 실행한 실험은 없다. 재검토할 때는 [판단 기록](LOG.md)에 결과와 판단을 바꾼 근거를 함께 남긴다.
