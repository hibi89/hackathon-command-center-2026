# SOVIA · 출품 설계와 기술 근거

2026-12-26 · [현행 구성 원칙](https://github.com/hibi89/IL-LABS-SOVIA/blob/main/docs/ENGINE-SCOPE.md) · [고정 커밋](../data/sovia-portfolio.json)

자체 ML과 QE를 미제출·신규 과제의 개발, 선택 기능, 검수 자동화, 배점과 발표에서 제외한다. 대회 필수 모델과 각 작품의 일반 시험은 유지한다. 단순 기준선과 같은 비용으로 비교하고 각 엔진을 뺐을 때 필수 과업이 실패한다는 증거가 생긴 뒤 별도 승인으로 재검토한다. 기제출본 TRACEBACK, AFTERIMAGE, ONE QUESTION, LAST FLEX, KEEPWORD는 당시 자료를 보존한다. 아래 목록은 설계 참조이며 접수나 자격 증빙으로 쓰지 않는다.

|설계|초점|자체 ML·QE|확인할 점|
|---|---|---|---|
|[Sentry · TRACEBACK](https://github.com/hibi89/SOVIA-TRACEBACK/blob/da9fe4a8fb80eca0372c8af0b3d7c01568958fe4/docs/BLUEPRINT.md)|중복 주문이 발생한 재시도 추적|기제출 당시 계획 보존|실제 Sentry 화면과 공급사 영수증 대조|
|[Fly.io · TWIN](https://github.com/hibi89/SOVIA-TWIN/blob/78558c000d057d62c66983f49c73f95bcc03d377/docs/BLUEPRINT.md)|원본과 수정본의 부분 환불 비교|제외|개막 확인 후 격리·재시작·정리 시험|
|[Cognizant · Count Once](https://github.com/hibi89/Cognizant-Open-Agentic-Web-2027/blob/d2f92398d473aaf635e7719029ee9730bb1234d1/docs/BLUEPRINT.md)|수량이 같아도 공급사 변경 탐지|제외|서명 오류 구별과 정정 업무 비교|
|[Twilio · Second Count](https://github.com/hibi89/Twilio-Voice-AI-Hackathon-2027/blob/e93555d121084ebb28f201e28fc0ae251c1c7658/docs/BLUEPRINT.md)|통화 중 정정과 지연 동의 분리|제외|실통화와 재연결 후 단일 저장 확인|
|[Arbitrum · Order Gate](https://github.com/hibi89/Arbitrum-Robinhood-Buildathon-2027/blob/463558137d8450cc5507edd21857149a3f3de161/docs/BLUEPRINT.md)|동일 총액의 지급 대상 변경 통제|제외|지정 테스트넷 영수증 검증|
|[Nebius · RuleLens](https://github.com/hibi89/Nebius-AI-Builder-2027/blob/f302f310f1367d8576b00257d9bdd0154d2e07fe/README.md)|규정 변경 전 검토 업무량 비교|제외|추가·제외 건수와 시간 가정 검산|
|[MACHINE AGE · SOVIA BOA](https://github.com/hibi89/Machine-Age-2027/blob/825fa357b1ab719ff2ff31b897480c2b54d0a708/REQUIREMENTS.md)|업무 통제와 승인 지연 경보|제외|관제 단절과 기한 경계 확인, 학생 자격 미충족 시 출품 제외|
|[Cloud9](https://github.com/hibi89/Cloud9-x-JetBrains-Skys-The-Limit-Hackathon-2026/blob/c4ea6dd8abbea5b6d096557577c6dca0cd254ede/DESIGN.md)|중복 없는 5인 배치 탐색|기제출 당시 계획 보존|동일 밴과 변경 밴을 구분|
|[AWS](https://github.com/hibi89/AWS-Amplify-Your-Ideas-2026-2027/blob/82f8d54305680e2daf33e1c4789718409ee4e8a0/DESIGN.md)|사업 약속을 회귀 조건으로 변환|기제출 당시 계획 보존|약속 위반 사례 재현|
|[Kaggle](https://github.com/hibi89/Kaggle-GovTech-Match-AI-Hackathon-2026-2027/blob/549381e96320f34a07845f5f74fc80aa22adddf9/DESIGN.md)|필수 조건과 인용 근거 대조|제외|도시 조건 변화 검산|

## 출품 전 기술 설명

1. 심사자가 재현할 문제 한 건을 정한다. 대회 기술이 개입하는 단계, 입력과 결과, 실패 시 동작을 영어로 설명한다.
2. 실제 실행 의존성은 소스와 실행 절차로 입증한다. SOVIA에서 가져온 원리는 해당 설계와 구현 지점을 연결한다. 검수 도구는 검증 절차로 분리한다. 연구 아이디어를 실제 서비스 연동으로 소개하지 않는다.
3. 같은 조건의 기준선, 사례 수, 개선과 손해, 미검증 한계를 기록한다. 실측, 합성, 가정을 구분한다. 구현하지 않은 기능이나 모델을 홍보하지 않는다.
4. README, 출품 본문과 영상 의뢰 자료가 같은 버전과 수치를 쓰는지 확인한다. 영상은 사용자가 별도 전달한다. 기존 제출물은 유지한다.
