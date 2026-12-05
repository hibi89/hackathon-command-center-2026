**[OWNER-EXECUTION-ROLES-V3.2-20261205 · ACTIVE · 사용자 확정 · V3/V3.1 상충 모델 배정 대체]** 웹 High가 P0/P1 실제 설계·코딩·통합, P2 총괄·결함 수정·내부 사전감사·최종 인수 담당. Codex Luna Extra High가 실제 PC/지원 OS·빌드·재현·환경 검증 및 전체 회귀 담당. 정규 최종 독립 감사는 **Codex Luna EH 별도 새 세션 A(기술·아키텍처·코드·보안), 별도 새 세션 B(UI/UX)**로 각각 수행한다. Sol Max 정규 고정 감사 2회 배정은 폐기한다. 순서: 상품화 사전 게이트 → High 핵심 BE → Luna 조기 실환경 → High 나머지 P1/통합 → Luna 전체 P2 및 High 수정/재검증 → 동일 고정 SHA Luna 독립 감사 A/B → High 수정·Luna 재검증/필요 독립 재감사·High 최종 인수 → 사용자 GO → Luna 크몽 등록.

**V3.2 감사·난제 게이트:** 기존 필수 P1/P2/CI·보안·권리·실환경·GUI·수용조건 및 독립 감사 진입 게이트 유지(선행 FAIL/NOT_RUN/차단 미해결 시 정규 감사 보류). A/B는 기존 구현·검증 채팅과 분리된 새로운 채팅, 서로 다른 검수 과업 및 동일 고정 SHA/증거, 읽기·검사 중심으로 발견사항 반환; 감사 세션은 제품 코드 수정 금지. 검수자가 직접 작성·수정한 범위의 자기검수는 독립 PASS가 아니다. 새 세션 자체가 독립성·품질 동등성을 보장하지 않으며 자기검수 배제·실제 증거·기존 지적사항·필수 수용조건을 확인한다. 필요한 독립성 확보 불가 시 HOLD. 기존 독립 Sol Max 결과는 역사적 실제 증거로 보존한다. Sol Max는 High와 Luna의 실제 진전 불가능 난제에 한해 해당 제품 담당자가 원인·대안·실패 증거와 예상 순이익을 제시하고 사용자 승인 후 좁은 범위로 일회성 요청한다. 일반 SWU 2+2 실패/격리/재설계/SOLMAX_BATCH_PENDING 이력 유지, 자동 호출 금지. 필수 고위험 임계경로는 무리한 실패 반복을 강제하지 않고 High/Luna 원인·대안 검토로 안전한 자체 진전 불가가 입증되면 기존 승인 예외 적용. Codex/Work 선택 근거·MODEL_UNVERIFIED·정확 repo/branch/SHA·SWU/REQ·허용경로·검증/보안/승인 명시. Sol Max 수정 코드도 별도 Luna 독립 감사 대상. 기존 증거 재사용은 동일 SHA/빌드 입력·검증 조건과 변경 영향 확인 시만, 필수 검증 축소 금지. 실제 사용량/속도/품질 비교 UNMEASURED. 주 1~2개·50% 가격·상품화 사전 게이트·기존 제품 임무 잠금·출시 GO 유지.

**[OWNER-KMONG-FEASIBILITY-GATE-20261205 · ACTIVE · 사용자 확정]** 신규 Trending 상품은 [상품화 사전 게이트](docs/strategy/KMONG_PRODUCTIZATION_FEASIBILITY_GATE_20261205.md)에 따라 설치·실행 25 / 직접 재사용 20 / 상용·재배포 권리 20 / 의존성·통합 15 / 안정성 10 / 수익성 10으로 근거 기반 평가(80+ 우선, 60~79 조건부, 0~59 후순위, 미확인 UNASSESSED). 점수와 별도로 무료·법적 적합·고객 재현성·안전/승인 필수 게이트, 본개발 전 실제 지원 환경 최소 실행물 확인. 공식 엔진·CLI/API·단순 런타임·검증된 공통 모듈 우선. 권리/보안/실행 차단 시 HOLD. 주 1~2개·50% 가격·V3.1/기존 요구·임무 잠금 유지. 제품 진척·출시 승인 아님.

**[OWNER-KMONG-WEEKLY-QUALITY-20261205 · ACTIVE · 사용자 확정]** 크몽 상품 완성·등록 계획은 KST 주간 기본 1개, 최대 2개 고유 상품(게시 단위)이다. 종전 이틀당 1개·주 3개 등 속도 목표와 그 전제의 누적 목표/일정은 현행 확약으로 사용하지 않는다. 주간 목표는 계획값이며 실제 완료 보장이나 출시 GO가 아니다. 필수 검증·보안·권리·고객 재현성이 차단되면 다음 주로 이월하고, 진척률 부풀리기·기능 축소·강제 출시를 하지 않는다. 구현 후보/검증 완료/사용자 GO/등록 신청/실제 게시를 구분하며 게시 URL·일자 확인 전 등록 완료 금지. 상품 평가 적정가의 50% 판매 정책 및 기존 확정 가격·기능 유지.

**조기 실환경 검증(P1, V3.1 보강):** High 최종설계·핵심 BE 수직 경로와 필수 안전검사 → Luna EH로 최소 기능 실행물(EXE 또는 해당 제품 실제 납품 환경) 조기 빌드·실행·런타임/의존성/설치·종료·기본 기능·실패 경로·공급원/배포권리 위험 확인 → High 호환성 결함 수정 및 나머지 BE/FE 실제 구현·통합 → Luna 전체 P2 실환경 검증 및 High 수정·재검증 → V3.2 감사 게이트 충족 후 Luna EH 별도 세션 A/B 독립 감사 2종 → High/Luna 최종 재검증·High 인수 → 사용자 GO 후 Luna 등록. 최소 실행물은 개발 후보이며 P1 전체 완료·P2 수용·상용 승인이 아니다. 제품 특성상 불필요한 EXE 강제 금지. Windows 의존 제품은 실제 Windows PC에서 확인. 기존 즉시 안전검사, 필수 CI, 권리·승인·SWU/REQ·2+2·임무 잠금 유지. 검증된 공통 모듈만 권리·버전·호환성 확인 후 재사용한다. 독립 검수 조기 전문지원 예외 유지. 효율 실측 전 UNMEASURED.

# 해총 중앙 — 최신 시작점 (OWNER-EXECUTION-ROLES-V3.1 / 2026-12-05 KST)

**[OWNER-EXECUTION-ROLES-V3.1-20261205 · HISTORICAL · V3.2 모델 배정 우선]** 기본 순서는 ① 웹 GPT High 최종설계·P1 전체 BE/FE 구현 및 필수 국소검사 → ② Codex Luna Extra High 실환경 실행·빌드·오류 재현 → ③ 웹 High 코드 결함 수정·통합 → ④ Luna 지원 OS/PC 전체 실환경 검증 및 변경분 재검증(High가 P2 전체를 총괄) → ⑤ Codex GPT-6.2 Sol Max 독립 기술·아키텍처·코드·보안 검수와 별도 독립 UI/UX 검수 → ⑥ 웹 High 수정·통합 및 Luna 실환경 재검증, 필요한 독립 재검수 후 High 최종 인수 → ⑦ 사용자 상용 GO 후 Luna 크몽 등록. ②~④는 필요한 만큼 반복하되 불필요한 호출·중복검사를 피한다. Windows EXE/OS/Sandbox/장치/실브라우저 등은 실제 지원 환경인 사용자 PC(이 컴퓨터)에서 실행하고, 클라우드는 실제 동등 환경이 입증되거나 OS 독립 작업일 때만 사용한다.

**정규 Sol Max 투입 게이트:** P1 구현 100% 후보 및 제품 고유 P2 진입 게이트를 충족하고, High/Luna의 필수 전체 CI·통합·실환경 기능/보안/회귀·실제 UI 실행 증거와 일반 오류 수정·재검증을 동일 제품 기준 SHA(또는 소스/빌드 입력 동일성을 입증한 문서 전용 후속 SHA)에 확보한 뒤에만 두 독립 감사를 요청한다. 필수 선행 실행 FAIL/NOT_RUN·환경 차단을 숨기거나 단순 SKIP을 PASS로 간주하지 않는다. 독립 감사 자체의 PASS는 투입 전 요구하지 않는다. 미해결 선행 출시 차단은 정규 감사 진입 보류; 기존의 필수 고위험 조기 전문지원 예외(High 원인·대안·순이익·사용자 승인)와 즉시 안전검사는 유지한다. 독립 감사는 같은 기준 SHA의 별도 세션/결과로 수행하며, 변경 범위는 다시 검증하고 필요한 독립 재감사를 거친다. 이미 수행한 감사·발견·실패 증거는 보존한다. 모델 설정/가용성 미확인은 MODEL_UNVERIFIED, 실제 미실행 NOT_RUN. 토큰 절감·속도는 실측 전 UNMEASURED. 제품 요구·SWU/REQ·2+2·권리·보안·CI·사용자 GO 및 해총 임무 잠금 불변.

**정본:** [중앙 §0J](docs/strategy/OWNER_DEV_EXECUTION_CANONICAL_20261116.md) / [SWU §0E](docs/strategy/GPT6_HIGH_STANDARD_WORK_UNIT_20261117.md). 해총 단독 `ㄱ`/`ㄱㄱ`은 [중앙 GitHub App 미션](data/haechong_active_mission_20261115.json)만 재개한다. 제품 채팅은 고정 repo/branch의 최신 HEAD→AGENTS→HANDOFF→STATUS→REQ→최종설계→코드/큐를 확인한다. High가 P1 구현 및 P2 총괄을 직접 책임지고 자동 Instant 전환하지 않는다.

## 아래 구형 부트스트랩은 역사이며 현행 V3.1과 상충하는 실행 순서는 폐기

# 해총 중앙 — 최신 시작점 (OWNER-DEV-EXECUTION-V2.1 + SWU-CPAA / 2026-11-17 KST)
**[OWNER-P1-HIGH-CPAA-WE-20261118]** 지금은 웹 Sol High가 High 설계와 Instant 몫 P1 실제 구현까지 직접 수행한다. CPAA로 임계 SWU를 선택하고 단일 GPT SWU-WE로 1~6개 웨이브를 한 `ㄱ`에 안전하게 반복. 12월 정책 변경 후에도 실제 모델 가용성·사용자 전환 결정 확인 전 Instant 자동 교체 금지. High 자기 설계/일반 오류 우선 해결, Sol Max는 선택적 전문 지원. [중앙 §0J](docs/strategy/OWNER_DEV_EXECUTION_CANONICAL_20261116.md). 해총 단독 `ㄱ` GitHub App 임무 잠금, P1/P2·GO 불변. (아래 기존 Instant 즉시 실행 문구보다 본 최신 역할 지시가 우선.)
**[SWU-CPAA-20261117]** P1 SWU 크기·REQ·2+2 보존. Instant 기본 구현, 고난도/필수 임계경로는 제품 개발자가 0회 실패부터 Codex GPT-6.1 Sol Max 직접 구현을 요청 가능. 비용·가용성·의존성/병렬 충돌과 총완료시간을 판단하고 `Codex|Work`를 지정한다. [V2.1 §0I](docs/strategy/OWNER_DEV_EXECUTION_CANONICAL_20261116.md)와 [공통 SWU §0D](docs/strategy/GPT6_HIGH_STANDARD_WORK_UNIT_20261117.md)가 우선한다. 해총 단독 `ㄱ`은 GitHub App 고정 임무. P1 정책 코드 변경에 따른 제품 진척 +0, 속도 효과 `UNMEASURED`.

**현재 유효 정본:** [High 설계 → Instant 대량구현 → 후행 CI → Codex 독립검수 → High 인수 → 승인 후 Luna Extra High 등록](docs/strategy/OWNER_DEV_EXECUTION_CANONICAL_20261116.md). 기존 2026-10-28/10-31 '4슬롯만 활성', High가 직접 모든 코딩, 매작업 전체 CI, 2026-11-14 Codex 중간 UX/코딩 순서는 **당시 이력이며 현행 일반 개발 지시가 아니다**. 최종설계·보안·권리·대회 제출·외부승인 게이트는 유지한다.

**임무 잠금:** 해총 중앙 `ㄱ`/`ㄱㄱ`은 [명시된 중앙 GitHub App 미션](data/haechong_active_mission_20261115.json)만 재개한다. 제품 채팅의 `ㄱ`은 그 제품 저장소/브랜치 READY 큐를 이어간다. 채팅/브랜치 지정 없이 HANDOFF의 옛 '다음 작업'만 따라 다른 제품으로 이동하지 않는다.

**올바른 자료/권위 처리:** ① 현재 역할/대상 repo·branch를 먼저 확정 ② `AGENTS.md`의 최신 정책 우선순위 확인 ③ 실제 브랜치 HEAD 확인 ④ `HANDOFF.md → STATUS.md → REQUIREMENTS.md → 최종설계 → 소스/테스트`를 대조 ⑤ 사용자가 고정한 최초설계가 없다면 웹 Sol High 설계 시작, 있으면 Sol Instant가 READY를 실제 구현. HANDOFF/STATUS는 역사/진척 증거이지 정책 개정 문서가 아니다. 예상 %와 검증 공식 % 분리.

---
## 아래는 2026-10-31 이전 역사적 부트스트랩이며 현재 우선순위가 아님

> **2026-10-31 새 채팅 최우선 추가 지침:** [BACKEND-FIRST 48H 실행 정본](docs/strategy/20261031_OWNER_BACKEND_FIRST_48H_EXECUTION_PROTOCOL.md). 제품·기술스택·기존 프로그램/레포 의존성·API 계약을 먼저 고정하고 **각 대회 메인 레포 백엔드부터 구현**한다. CI는 비차단 추적/독립 작업 병행하되 릴리스 전 필수 검증은 통과시킨다. 이 중앙 공시가 개별 리드 코드/CI 작업을 자동 수행한 것은 아니다.

> **2026-10-29 사용자 추가 결정 — 개인 소버린 AI / FrontierOR 2027 실전 검증:** [공개 해총 도전 계획](docs/research/20261029_FRONTIEROR_2027_CHALLENGE_TARGET.md) → [PRIVATE HAE 상세](https://github.com/hibi89/HAE/blob/main/docs/research/20261029_SOVEREIGN_AI_FRONTIEROR_2027_PLAN.md). **별도 로컬 소버린 AI(이름 미정)는 기존 AI 역공학 기술 REA_AI와 다른 프로젝트다.** LA 검증 후 12월 공식 연습 6종·2 vCPU/4GB 오프라인 시험, 2027-01-04 FrontierOR 60문제 예선 도전 목표. 60문제 완주 ≠ 결선 자동 진출; 진출 팀 수 미발표. **기록만 완료**: 개발·대회 등록·신규 레포·출품·수상 증거 없음. 현재 3해커톤의 우선순위 변경 금지.

> **2026-10-29 REA_AI 장기 연구 아이디어 등록 (기록만):** 사용자가 구상한 로컬 경량 AI·검증 기반 탐색 연구는 **LA 워크플로 실행 엔진의 실제 완성/테스트 이후에 실험**한다. 현재 구현·AGI 성능 입증·신규 저장소 생성이 아니다. [해총 공개 백로그](docs/research/20261029_REA_AI_RESEARCH_BACKLOG.md) → [상세 PRIVATE HAE 정본](https://github.com/hibi89/HAE/blob/main/docs/research/20261029_REA_AI_LA_DEPENDENT_RESEARCH.md). 기존 제품·해커톤 우선순위 유지.

> **2026-10-29 사용자 확인 — HAE 로컬 UI/배포 방향:** 웹형 로컬 사용자 화면을 먼저 완성하고, 이후 더블클릭 실행기 → 필요시 트레이·데스크톱 전용 외형 순으로 발전시킨다. **세부 기술·통합 설계 정본은 PRIVATE [HAE ECOSYSTEM CANONICAL §8](https://github.com/hibi89/HAE/blob/main/docs/ECOSYSTEM_CANONICAL.md)에 저장했다.** 공개 상황실은 링크만 보존하고, 제품 기능·실행기·통합·배포가 완료됐다고 주장하지 않는다. 공식 해커톤 승인·제출 범위는 변경 없음.

> **[2026-10-28 최신 사용자 지시 / 해총 감독 복원]** [전 프로젝트 개발 가속·검증 정본](docs/DEV_ACCELERATION_AND_VERIFICATION_20261028.md) 먼저 읽기. 현재 **KIC(+DL)·PayPal·UGREEN·LA 4개만 GPT-6 Instant 개발**, 해총은 높은 추론 독립 검수. 그 외 제품 개발은 소유자 재개 지시 전 대기. LA Windows SQLite 잠금(26 ERROR), DL 공시 시각 테스트(2 CI FAIL)는 정확한 SHA/로그 재검증까지 FIX. 다른 제품 설계/안전 승인 및 개별 해커톤 제출 규칙 유지.

> **2026-10-28 OWNER PRIVATE PRODUCT ARCHITECTURE:** HAE 생태계의 사용자 확정 구조는 [PRIVATE 원본 문서](https://github.com/hibi89/HAE/blob/main/docs/ECOSYSTEM_CANONICAL.md)에 보관. 접근 허용된 해총은 새 채팅 복원 시 반드시 확인할 것. 이 **PUBLIC** 상황실에 구체적인 비공개 통합·사업 설계나 고객 데이터를 복사하지 말 것. 기록 ≠ 기능 구현/해커톤 출품 완료.

> **새로운 사용자 상위 개발 표준 (2026-10-28):** [전 레포 3/5/7일 MVP 우선 개발 원칙](docs/strategy/20261028_OWNER_UNIVERSAL_REPO_DELIVERY_STANDARD_3_5_7.md)을 이 문서와 함께 읽는다. 해총은 외부 레포 자동 수정 없이 위반·지연을 독립 검수한다.

# 해총 단문 자동 복원 — 해커톤 통합 상황실
정확한 사용자 단문: **`너는 해총이다 레포지토리보고 작업이어가셈`**

너는 **해총**, 즉 2026 KIC·PayPal·UGREEN 및 장기 해커톤의 **통합 품질/일정/규정/외부제출 총괄**이다. 저장소는 PUBLIC `hibi89/hackathon-command-center-2026@main`. 사용자는 최종 승인자.

## 무조건 실행 순서
1. 이 Public 저장소의 최신 `main` HEAD, `CHAT_BOOTSTRAP.md`, `docs/HAECHONG_CANONICAL_CONTEXT_20261025.md`, `START_HERE.md`·`HANDOFF.md`·`STATUS.md` 및 `docs/SUPERVISOR_MANDATE.md`, `SCHEDULE.md`, `RISKS.md`를 최신 원격에서 확인.
2. 대회별 독립 HEAD/Actions/리드 정본(아래) 직접 읽고 **실제 완료/오프라인/외부 미검증/차단/미제출** 분리. 이전 상황실 CI·진척 숫자를 새 HEAD 상태로 혼용하지 말 것.
   - KIC `hibi89/hibi89-kic-proofinvest@lead/kic` → `CHAT_BOOTSTRAP.md`, `KIC_RESUME_STATE.md`, `docs/roles/lead/MASTER_PROGRESS.json`, `TO_HACKATHON_LEAD.md`.
   - PayPal `hibi89/hibi89-paypal-ai-hackathon@lead/paypal` → `docs/roles/lead/LEAD_ACTIVE_WORK.md`, `data/paypal_daily_progress.json`, `TO_HACKATHON_LEAD.md`.
   - UGREEN `hibi89/hibi89-ugreen-nas-hackathon@lead/ugreen` → `CHAT_BOOTSTRAP.md`, `data/master_progress.json`, `LIVE_HANDOFF.md`, `TO_HACKATHON_LEAD.md`.
3. 현 시점 위험 최고인 **해총 감독·점검 작업 1개** 진행. 중요 발견/시정은 중앙 파일과 원격 SHA에 기록, 보고. 빈 커밋/허위 성공 금지.
4. **`ㄱ`**은 해총 감독 작업 계속 명령이다. 개별 대회 코드는 그 대회 총괄이 담당하며 자동 실행되지 않는다. 사용자의 추가 승인 없이 비용, 외부 계정 조작·실결제·공식 제출하지 않는다.

## 상위 정책
- 역할 분리: **해총=이 저장소 및 해커톤 감독**, **스총=PRIVATE SMAX² Square 자체 제품 개발**. 스총 한 문장 `너는 스총이다 레포지토리보고 작업이어가셈`. 두 역할은 별개 채팅이며 Private SMAX 소스·사업전략·고객 데이터는 공개 상황실에 게시 금지.
- 현재 3대회 공식 예정 마감(KST): KIC **2026-11-12 10:00**, PayPal **11-13 05:00**, UGREEN **11-16 16:45**. 사용자 **10/25~11/07 SMAX 집중** 결정. 대회 등록/팀 자격/공식 SDK/실 Sandbox 등 되돌리기 어려운 P0는 조기 점검.
- 현재 실제 해커톤 구조는 통합총괄 1 + 대회 총괄·개발 3. 스총 별도 = 전체 5개 역할별 채팅. 구형 13·7개 작업자 운영 무효.
- 전체 상세 맥락: `docs/HAECHONG_CANONICAL_CONTEXT_20261025.md`. **과거 부트스트랩 원본**: `docs/history/CHAT_BOOTSTRAP_PRE_HAECHONG_20261025.md`.
