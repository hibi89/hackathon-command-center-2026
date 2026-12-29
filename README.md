# HAE · 개인 PC에서 목표를 받아 결과물까지 만드는 업무 자동화

**해총 설계안 1.0** · `hae/workplace` · 2026-12-29 KST · 설계 단계  
사용자 한 명, 개인 PC 한 대. 업무마다 다른 목표를 자연어로 맡긴다. 검수는 귀가 후 별도 요청 시 진행한다.

> “이번 주 부서별 실적을 지난주랑 비교해서 금요일 4시까지 팀장 보고용 한 장이랑 계산 근거 엑셀로 만들어 줘. 목표에 못 미친 부서부터 보여 줘. 보내지는 마.”

이 한 문장이 업무의 시작이다. 사용자는 자료를 찾을 수 있는 범위를 처음에 정해 둔다. 매번 어떤 파일을 열지, 어떤 함수를 쓸지, 노드를 어떻게 이을지 정할 필요가 없다. **최종 목적물의 조건에서 거꾸로 계획을 짜고, 내 PC 안에서 실행하고, 결과물을 다시 열어 부족한 부분을 고치는 것**이 목표다.

## 사용자에게 보이는 네 장면

1. **맡긴다.** HAE에 한 문장으로 부탁한다. 처음 맡기는 일도 허용된 자료와 사용할 수 있는 도구를 찾아 계획한다.
2. **알아서 만든다.** AI가 LA의 CLI를 통해 쓸 수 있는 기능을 알아내고 실행 흐름을 구성한다. LA가 허용 범위 안에서 자료 읽기, 계산, 작성, 저장을 수행한다.
3. **필요할 때만 답한다.** “두 기준표 중 이번 달에 적용할 판본을 확인할 수 없어요. 금액 계산은 끝냈고 등급 표시만 남았습니다.”처럼 막힌 판단과 영향만 보여 준다.
4. **받는다.** 완성 파일을 바로 열고 수치의 출처와 미해결 항목을 확인한다. 사용자가 원하면 다음 회차에 같은 방식을 재사용한다. 실제 발송·등록은 별개로 허용 범위를 확인한다.

## 설계도 읽는 순서

| 궁금한 것 | 문서 |
|---|---|
| 자연어 한마디가 어떻게 실제 파일까지 이어지나 | [한 건을 끝까지 따라가기](workplace/DAILY.md) |
| HAE·LA가 원래 시스템과 어떻게 연결되나 | [구성요소와 실행 책임](workplace/ARCHITECTURE.md) |
| AI가 어떤 구조로 계획하고 CLI를 쓰나 | [목표 명세와 LA 연결 계약](workplace/CONTRACT.md) |
| 처음 보는 일도 가능한가 | [다섯 가지 직무 사례와 범용성의 기준](workplace/RECIPES.md) |
| 잘못 만들거나 PC가 꺼지면 어떻게 되나 | [자율 수행 한도와 복구](workplace/RECOVERY.md) |
| 다음 Codex 방에서 무엇부터 만들까 | [구현 순서와 향후 인수 조건](workplace/BUILD.md) · [인계문](HANDOFF.md) |

## 유지하는 원형과 새로 만드는 부분

- [HAE 원형](https://github.com/hibi89/HAE/blob/d7e50d11a17328f45c6626a285378cbd0d1b0aab/docs/ECOSYSTEM_CANONICAL.md)의 자연어 접점과 [Lightning Azent](https://github.com/hibi89/HAE/blob/0d9f9dbdab1087c109f0da4719bebe98aaa80734/packages/lightning-azent/README.md)의 실행 엔진을 우선한다. n8n에서 볼 수 있는 자동화 기능을 작은 동작으로 분해해 AI가 조합하기 쉽게 만든다는 발상을 이어 간다. n8n 설치와 실행 서버를 필수로 두지 않는다.
- [해총 통합 설계](https://github.com/hibi89/hackathon-command-center-2026/blob/d7db157d9daf28d8d4b6544f5adb9c0d96855df9/hae/SYSTEM.md)와 [기존 설계 인계](https://github.com/hibi89/hackathon-command-center-2026/blob/b0b0e50486ba19a482ba1d99b2cc4b6149698fcb/chief/BRIEF_HANDOFF.md)를 직장인의 개인 업무에 적용한다. SMAX², AXI·AXNODE와 제품별 부품을 연결해 재사용한다.
- **이번에 새로 설계한 부분**은 결과물 기준의 역순 계획, 자연어 정정, 부분 재실행, 결과물 자체의 합격 판단과 개인별 반복 사용이다. 기존 LA의 지원 동작과 새 부품을 구분한다.
- **아직 실행할 수 있는 완제품은 아니다.** 기존 LA 명령행의 실행 범위는 합성 데이터다. 업무 실자료, Windows 현장 사용, 문서 생성과 전체 연동은 미검증이다. 회사가 허용한 개인 PC·자료·도구 범위 안에서만 실사용을 검토한다.

이 공개 브랜치에는 설계와 가상 사례만 둔다. 개인 PC의 실제 자료, 회사명, 업무 경로, 계정과 메모는 올리지 않는다.

[해총 본부](https://github.com/hibi89/hackathon-command-center-2026/blob/hae-chief/chief/NOW.md) · [이전 본부 첫 화면](https://github.com/hibi89/hackathon-command-center-2026/blob/b0b0e50486ba19a482ba1d99b2cc4b6149698fcb/README.md)
