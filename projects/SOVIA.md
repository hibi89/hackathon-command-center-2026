# SOVIA · 해커톤 7개 확정 구성

2026-12-25 · 참가 및 준비 대상의 설계 기준이다. 각 링크는 검토한 설계 버전을 가리킨다. 대회 등록 여부, 구현 완료율, 제출 여부는 이 목록으로 판정하지 않는다.

|작품 및 설계|시연에서 확인할 것|ML 적용 계획|다음 검증|
|---|---|---|---|
|[Sentry · TRACEBACK](https://github.com/hibi89/SOVIA-TRACEBACK/blob/da9fe4a8fb80eca0372c8af0b3d7c01568958fe4/docs/BLUEPRINT.md)|중복 주문이 발생한 재시도 추적|조건부 조사 순위|실제 Sentry 화면과 공급사 영수증 대조|
|[Fly.io · TWIN](https://github.com/hibi89/SOVIA-TWIN/blob/a66b68ef96b3afa9f805e2ff25361bdc47230ca5/docs/BLUEPRINT.md)|원본과 수정본의 부분 환불 비교|조건부 추가 시험 순위|개막 확인 후 격리·재시작·정리 시험|
|[Cognizant · Count Once](https://github.com/hibi89/Cognizant-Open-Agentic-Web-2027/blob/1d98c5dc33cc0141bc0174c93106339d2e4a5ce3/docs/BLUEPRINT.md)|수량이 같아도 공급사 변경 탐지|추가 없음|서명 오류 구별과 정정 업무 비교|
|[Twilio · Second Count](https://github.com/hibi89/Twilio-Voice-AI-Hackathon-2027/blob/0fd41e7d47a1d6079b610bbbb064f9a5ea78e290/docs/BLUEPRINT.md)|통화 중 정정과 지연 동의 분리|추가 없음|실통화와 재연결 후 단일 저장 확인|
|[Arbitrum · Order Gate](https://github.com/hibi89/Arbitrum-Robinhood-Buildathon-2027/blob/60c157637c97c1333d3abb36e111c623e9342e05/docs/BLUEPRINT.md)|동일 총액의 지급 대상 변경 통제|추가 없음|지정 테스트넷 영수증 검증|
|[Nebius · RuleLens](https://github.com/hibi89/Nebius-AI-Builder-2027/blob/2141415229df72c35b89aa609682b19d8953797a/README.md)|규정 변경 전 검토 업무량 비교|검토 시간 예측|조항 추출과 검토 시간 오차 비교|
|[MACHINE AGE · SOVIA BOA](https://github.com/hibi89/Machine-Age-2027/blob/beba20def67bbf09e0ee7a102f03a6f3025550d8/REQUIREMENTS.md)|업무 통제와 승인 지연 경보|승인 지연 예측|관제 단절 복구와 경보 실익 비교|

## 작업 순서

1. TRACEBACK에서 실제 추적 화면과 공급사 기록을 대조한다. TWIN은 개막과 허용 범위를 확인한 뒤 구현한다.
2. Count Once, Second Count, Order Gate는 공통 구매 사례를 사용하되 서로의 실행과 제출에 의존하지 않는다. 모의 실행, 실통화, 지정 네트워크 증거를 각각 분리한다.
3. RuleLens와 BOA는 단순 기준과 예측 후보를 같은 조건에서 비교한다. ML이 없어도 규정 판정과 승인은 일치해야 한다.

## 공통 기준

필수 시험을 먼저 실행하고 QE의 추가 반례는 별도 집계한다. 확인되지 않은 사례는 보류한다. 기존 자산과 대회 기간 신규 작업을 기록하고 심사 자료에 해당 작품의 증거만 쓴다.

[SOVIA 분석 기준](https://github.com/hibi89/IL-LABS-SOVIA/blob/main/docs/ML-ANALYSIS.md) · [저장소와 고정 커밋 목록](../data/sovia-portfolio.json)
