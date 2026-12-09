**[OWNER-KMONG-DAILY-SPRINT-20261210 · ACTIVE FROM 2026-12-14 KST THROUGH 2027-01-31 · 사용자 확정]** [일일 상품화 V4 정본](docs/strategy/KMONG_DAILY_RELEASE_SPRINT_20261210.md)이 해당 기간 크몽 경량 트랙의 상충하는 기존 주 1~2개, 모델 배정·Luna A/B 독립 감사·신규 경량 제품 디자인 시안 절차보다 우선한다. 12/13까지 해커톤 필수 마무리, 12/14부터 하루 고유 상품 1개 등록 신청·총 49개 목표. Plus 유지·추가 결제 없음; 웹 High P0/P1/P2·기술/코드/보안/UI 검수·수정·최종 인수 전담, Codex Luna EH 실제 고객 환경 실행/단순 환경 문제/증거 및 사용자 GO 후 크몽 등록 담당. Sol Max 및 Astra 추가 호출 금지. 자기검수는 독립 검수 PASS 아님; 별도 독립 감사 NOT_RUN/정책 면제 경량 트랙에 한정, 제품 고유 필수 독립 감사 미충족 시 HOLD. 권리·필수 CI/안전·수용조건·원본·기존 기능·가격 50%·출시 GO·해총 ㄱ 임무 잠금 유지. 등록 신청/실제 게시/유료 판매/정산 별도. 1/31 실수익 평가 후 연장 또는 중단 사용자 결정. 정책 변경만, 제품 진척 +0, 실환경/등록 NOT_RUN, 속도 UNMEASURED, 타 repo NOT_PROPAGATED. 기준 HEAD cc09262eb2283fdd8a7b5b53763c63cbea749ad6.

**[OWNER-FE-DESIGN-2STAGE-20261209 · ACTIVE · 2026-12-09 KST · 사용자 확정]** 모든 프로젝트의 프론트엔드 디자인 레퍼런스 기획·제작·개선·최종 구현은 웹 GPT-6.2 Sol High 직접 담당(사용자 지정 역할명; 실제 모델/도구 미확인 MODEL_UNVERIFIED). Astra Max 등 별도 모델에 디자인 제작을 기본 위임하던 규정은 폐기한다. 1차: 서로 실질적으로 다른 콘셉트 3종, 독립 고해상도 이미지 각 1장(총 3장) → 사용자 방향 선택. 2차: 선택안의 장점을 유지·개선한 독립 시안 2장 → 사용자 최종 승인·레퍼런스 잠금(필요 시 최종 정리 1장, 필수 아님). 상세 품질·요청문·구현 절차는 FRONTEND_METHOD_03_DIRECT_WEB_20261204.md의 최신 디자인 공시 참조. 기존 방식 01/02/03의 구현 기술 및 제품별 제약은 그대로; 레퍼런스 제작과 실제 구현은 별개. 미승인 시안은 구현 기준 아님. V3.2의 Luna EH 별도 독립 감사 A/B 및 모든 안전·권리·CI·P1/P2·승인 게이트 유지.

**[OWNER-EXECUTION-ROLES-V3.2-20261205 · ACTIVE · 사용자 확정 · V3/V3.1 상충 모델 배정 대체]** 웹 High가 P0/P1 실제 설계·코딩·통합, P2 총괄·결함 수정·내부 사전감사·최종 인수 담당. Codex Luna Extra High가 실제 PC/지원 OS·빌드·재현·환경 검증 및 전체 회귀 담당. 정규 최종 독립 감사는 **Codex Luna EH 별도 새 세션 A(기술·아키텍처·코드·보안), 별도 새 세션 B(UI/UX)**로 각각 수행한다. Sol Max 정규 고정 감사 2회 배정은 폐기한다. 순서: 상품화 사전 게이트 → High 핵심 BE → Luna 조기 실환경 → High 나머지 P1/통합 → Luna 전체 P2 및 High 수정/재검증 → 동일 고정 SHA Luna 독립 감사 A/B → High 수정·Luna 재검증/필요 독립 재감사·High 최종 인수 → 사용자 GO → Luna 크몽 등록.

**V3.2 감사·난제 게이트:** 기존 필수 P1/P2/CI·보안·권리·실환경·GUI·수용조건 및 독립 감사 진입 게이트 유지(선행 FAIL/NOT_RUN/차단 미해결 시 정규 감사 보류). A/B는 기존 구현·검증 채팅과 분리된 새로운 채팅, 서로 다른 검수 과업 및 동일 고정 SHA/증거, 읽기·검사 중심으로 발견사항 반환; 감사 세션은 제품 코드 수정 금지. 검수자가 직접 작성·수정한 범위의 자기검수는 독립 PASS가 아니다. 새 세션 자체가 독립성·품질 동등성을 보장하지 않으며 자기검수 배제·실제 증거·기존 지적사항·필수 수용조건을 확인한다. 필요한 독립성 확보 불가 시 HOLD. 기존 독립 Sol Max 결과는 역사적 실제 증거로 보존한다. Sol Max는 High와 Luna의 실제 진전 불가능 난제에 한해 해당 제품 담당자가 원인·대안·실패 증거와 예상 순이익을 제시하고 사용자 승인 후 좁은 범위로 일회성 요청한다. 일반 SWU 2+2 실패/격리/재설계/SOLMAX_BATCH_PENDING 이력 유지, 자동 호출 금지. 필수 고위험 임계경로는 무리한 실패 반복을 강제하지 않고 High/Luna 원인·대안 검토로 안전한 자체 진전 불가가 입증되면 기존 승인 예외 적용. Codex/Work 선택 근거·MODEL_UNVERIFIED·정확 repo/branch/SHA·SWU/REQ·허용경로·검증/보안/승인 명시. Sol Max 수정 코드도 별도 Luna 독립 감사 대상. 기존 증거 재사용은 동일 SHA/빌드 입력·검증 조건과 변경 영향 확인 시만, 필수 검증 축소 금지. 실제 사용량/속도/품질 비교 UNMEASURED. 주 1~2개·50% 가격·상품화 사전 게이트·기존 제품 임무 잠금·출시 GO 유지.

**[OWNER-KMONG-FEASIBILITY-GATE-20261205 · ACTIVE · 사용자 확정]** 신규 Trending 상품은 [상품화 사전 게이트](docs/strategy/KMONG_PRODUCTIZATION_FEASIBILITY_GATE_20261205.md)에 따라 설치·실행 25 / 직접 재사용 20 / 상용·재배포 권리 20 / 의존성·통합 15 / 안정성 10 / 수익성 10으로 근거 기반 평가(80+ 우선, 60~79 조건부, 0~59 후순위, 미확인 UNASSESSED). 점수와 별도로 무료·법적 적합·고객 재현성·안전/승인 필수 게이트, 본개발 전 실제 지원 환경 최소 실행물 확인. 공식 엔진·CLI/API·단순 런타임·검증된 공통 모듈 우선. 권리/보안/실행 차단 시 HOLD. 주 1~2개·50% 가격·V3.1/기존 요구·임무 잠금 유지. 제품 진척·출시 승인 아님.

**[OWNER-KMONG-WEEKLY-QUALITY-20261205 · ACTIVE · 사용자 확정]** 크몽 상품 완성·등록 계획은 KST 주간 기본 1개, 최대 2개 고유 상품(게시 단위)이다. 종전 이틀당 1개·주 3개 등 속도 목표와 그 전제의 누적 목표/일정은 현행 확약으로 사용하지 않는다. 주간 목표는 계획값이며 실제 완료 보장이나 출시 GO가 아니다. 필수 검증·보안·권리·고객 재현성이 차단되면 다음 주로 이월하고, 진척률 부풀리기·기능 축소·강제 출시를 하지 않는다. 구현 후보/검증 완료/사용자 GO/등록 신청/실제 게시를 구분하며 게시 URL·일자 확인 전 등록 완료 금지. 상품 평가 적정가의 50% 판매 정책 및 기존 확정 가격·기능 유지.

**조기 실환경 검증(P1, V3.1 보강):** High 최종설계·핵심 BE 수직 경로와 필수 안전검사 → Luna EH로 최소 기능 실행물(EXE 또는 해당 제품 실제 납품 환경) 조기 빌드·실행·런타임/의존성/설치·종료·기본 기능·실패 경로·공급원/배포권리 위험 확인 → High 호환성 결함 수정 및 나머지 BE/FE 실제 구현·통합 → Luna 전체 P2 실환경 검증 및 High 수정·재검증 → V3.2 감사 게이트 충족 후 Luna EH 별도 세션 A/B 독립 감사 2종 → High/Luna 최종 재검증·High 인수 → 사용자 GO 후 Luna 등록. 최소 실행물은 개발 후보이며 P1 전체 완료·P2 수용·상용 승인이 아니다. 제품 특성상 불필요한 EXE 강제 금지. Windows 의존 제품은 실제 Windows PC에서 확인. 기존 즉시 안전검사, 필수 CI, 권리·승인·SWU/REQ·2+2·임무 잠금 유지. 검증된 공통 모듈만 권리·버전·호환성 확인 후 재사용한다. 독립 검수 조기 전문지원 예외 유지. 효율 실측 전 UNMEASURED.

**[OWNER-EXECUTION-ROLES-V3.1-20261205 · HISTORICAL · V3.2 모델 배정 우선]** 기본 순서는 ① 웹 GPT High 최종설계·P1 전체 BE/FE 구현 및 필수 국소검사 → ② Codex Luna Extra High 실환경 실행·빌드·오류 재현 → ③ 웹 High 코드 결함 수정·통합 → ④ Luna 지원 OS/PC 전체 실환경 검증 및 변경분 재검증(High가 P2 전체를 총괄) → ⑤ Codex GPT-6.2 Sol Max 독립 기술·아키텍처·코드·보안 검수와 별도 독립 UI/UX 검수 → ⑥ 웹 High 수정·통합 및 Luna 실환경 재검증, 필요한 독립 재검수 후 High 최종 인수 → ⑦ 사용자 상용 GO 후 Luna 크몽 등록. ②~④는 필요한 만큼 반복하되 불필요한 호출·중복검사를 피한다. Windows EXE/OS/Sandbox/장치/실브라우저 등은 실제 지원 환경인 사용자 PC(이 컴퓨터)에서 실행하고, 클라우드는 실제 동등 환경이 입증되거나 OS 독립 작업일 때만 사용한다.

**정규 Sol Max 투입 게이트:** P1 구현 100% 후보 및 제품 고유 P2 진입 게이트를 충족하고, High/Luna의 필수 전체 CI·통합·실환경 기능/보안/회귀·실제 UI 실행 증거와 일반 오류 수정·재검증을 동일 제품 기준 SHA(또는 소스/빌드 입력 동일성을 입증한 문서 전용 후속 SHA)에 확보한 뒤에만 두 독립 감사를 요청한다. 필수 선행 실행 FAIL/NOT_RUN·환경 차단을 숨기거나 단순 SKIP을 PASS로 간주하지 않는다. 독립 감사 자체의 PASS는 투입 전 요구하지 않는다. 미해결 선행 출시 차단은 정규 감사 진입 보류; 기존의 필수 고위험 조기 전문지원 예외(High 원인·대안·순이익·사용자 승인)와 즉시 안전검사는 유지한다. 독립 감사는 같은 기준 SHA의 별도 세션/결과로 수행하며, 변경 범위는 다시 검증하고 필요한 독립 재감사를 거친다. 이미 수행한 감사·발견·실패 증거는 보존한다. 모델 설정/가용성 미확인은 MODEL_UNVERIFIED, 실제 미실행 NOT_RUN. 토큰 절감·속도는 실측 전 UNMEASURED. 제품 요구·SWU/REQ·2+2·권리·보안·CI·사용자 GO 및 해총 임무 잠금 불변.

> **[HAECHONG_PRIMARY_MISSION_LOCK_V1]** PRIMARY_MISSION=GITHUB_APP_CENTRAL_AUTOMATION_90_TO_100; `ㄱ`/`ㄱㄱ` resumes GitHub App → signed HMAC webhook → Vercel bridge → central Actions → ledger; side-product development requires an explicit NEW owner instruction. `HANDOFF` recency cannot override this lock.
> **[HAECHONG_NEXT_GATE]** One real signed GitHub App Delivery -> existing Production main@5542fb5 -> bot Actions #43859747199 -> collector NO_CHANGE -> ledger readback is E2E PASS (2026-11-16; Delivery response Work-attested, GitHub/Vercel execution independently cross-checked). Whole-design weighted verification UNASSESSED; historical provisional engineering score 90/100 is NOT official completion. RELEASE HOLD; retain GitHub App mission, no side-product switch, main merge or Production change without owner GO.
> **[OWNER-NEW-GITHUB-REPOS-PUBLIC-ONLY · 2026-11-18 KST]** 사용자 최신 직접 지시: 신규 GitHub 레포지토리는 항상 PUBLIC으로 생성한다. 기존 레포지토리 가시성 변경, 고객 원본·비밀키·비공개 설계 공개, 권한·Production 변경을 승인한 것이 아니다. 신규 레포 생성자는 공개 대상 데이터만 사용하고, 해총 Provisioner는 `visibility=public` 요청만 받는다. 해총 단독 `ㄱ`의 GitHub App 고유 임무는 불변.

> **[OWNER-EXECUTION-ROLES-V3-20261204 · BASE ROLES · V3.1 순서 우선]** 웹 GPT-6.2 Sol High는 최종설계·P1 전체 BE/FE/DB/API/CLI 구현·필수 국소검사·P2 전체 검증 총괄/결함 수정/통합·FE/UI 실제 구현·최종 인수 책임자다. Codex Luna Extra High는 웹에서 접근 불가한 실제 Windows/OS/런타임/EXE/장치/실브라우저 실행과 오류 재현·증거 수집을 담당하고 단순 설치·의존성·환경 오류만 직접 해결하며, 복잡한 코드 오류는 정확 SHA/로그/재현 절차와 함께 High로 반환한다. **Codex GPT-6.2 Sol Max는 (1) 독립 기술·아키텍처·코드·보안 검수, (2) 독립 UI/UX 검수의 두 역할에만 기본 투입**한다. 두 검수는 정확한 동일 기준 SHA의 별도 독립 세션/검수 결과로 구분하고 실제 화면·사용 흐름·반응형·접근성·오류 상태 증거를 확인한다. Astra 고정 배정, Instant 주력 구현/자동 전환, Sol Max의 통상 P2 전체 실행·일반 코딩 담당은 폐기한다. Sol Max 조기 전문지원은 필수 고위험 난제에 한해 High의 원인/대안·순이익·사용자 승인으로 예외 허용하며 자신이 수정한 부분은 별도 독립 검수한다. Luna의 실환경 차단은 2+2 실패를 기다리지 않고 해당 제품 작업자가 즉시 요청하며 다른 READY를 계속한다. 웹/로그인 UI에 Codex 접근이 불가능하면 사용자 승인된 Work 등 실제 가능한 환경을 선택하되 특정 모델 사용으로 간주하지 않는다. Luna 등록은 사용자 상용 GO 이후에만. 모델명은 사용자 지정 역할명이며 실제 가용성 미확인 시 MODEL_UNVERIFIED, 미실행 NOT_RUN. SWU/REQ·CPAA/WE·2+2 실패 이력·P1/P2 구분·필수 CI/안전·비용/원본/권한/Production/등록 GO·해총 단독 ㄱ 임무 잠금은 유지. V3.1의 실행 순서와 이 기본 역할이 모든 과거 문서의 상충하는 담당·순서 지시보다 우선하며 별도 제품에 실제 반영되지 않은 것은 NOT_PROPAGATED. [중앙 정본 §0J](docs/strategy/OWNER_DEV_EXECUTION_CANONICAL_20261116.md) / [공통 SWU §0E](docs/strategy/GPT6_HIGH_STANDARD_WORK_UNIT_20261117.md).

> 기존 모델 배정 배너는 위 V3로 대체. 과거 규정은 Git 이력 및 정본의 역사 절에 보존.








> **[2026-11-14 KST · 사용자 확정: 크몽 등록 상품 ID를 작업 단위로 통합]** 원천 프로젝트마다 별도 상품화하지 않고 [19개 크몽 등록 상품 단위 운영](docs/commercial/KMONG_LISTING_UNIT_OPERATIONS_20261114.md)을 최우선 적용한다. 관리 키는 `KMONG-SVC-01..19`의 `service_id`; 원천29개 저장소/브랜치/최종설계/개별완성률/작업중·사용자 개입 표시 유지. 기본형(BASE) 상용 검증·소유자 승인 후 하나의 게시글로 등록 검토, 연동 기능은 개발/고객/권리 검증 후 그 **동일 고객 목적**의 고급 옵션에 추가한다. 미래 기능은 미포함·일정 미확정으로만 안내하고 아직 구매 가능한 옵션으로 표시 금지. 19개와 추가 3개 소비자형 후보/AXNODE/내부 CUBE 구분, 기존 상품 URL/일자/등록완료 영구 보존, 실제 증거 없는 판매 승인·수정 승인·진척률 전파 금지. 이번 전환은 중앙 **상품화 업무 단위**의 변경이며 제품 Git 구조 병합/배포/등록·과금 지시가 아니다.


> **[OWNER-FINAL-BLUEPRINT-100 | 2026-11-13 KST | 전체 제품 최종완성률 판정 최우선]** [사용자 확정 전체 기준](https://github.com/hibi89/hackathon-command-center-2026/blob/kmong-productization/docs/strategy/FINAL_BLUEPRINT_COMPLETION_STANDARD_20261113.md) · [크몽 최종설계 공식률 재산정 원장](https://github.com/hibi89/hackathon-command-center-2026/blob/kmong-productization/docs/audits/KMONG_FINAL_BLUEPRINT_BASELINE_20261113.md). 공식 `최종완성률`은 사용자 확정 **최종설계도 전체**를 100점으로 한 검증된 요구사항만 산정하며, 현재 활성17개 모두 최종설계 기준 재산정 대기(UNASSESSED). 아래 85·95% 등은 **과거 내부 엔지니어링 마일스톤**으로만 보존하며 최종설계 달성률/평균 아님. 목표·[작업중]·[사용자 개입 필요]·크몽 등록이력·RELEASE HOLD 그대로. 추적표/승인된 가중치/실 실행 SHA 없이 담당자가 임의 수치 부여·설계 축소·과거 수치 재사용 금지. 이 공지는 코드 검증·상용 승인·실 상품 등록이 아니다.

> **[2026-11-13 KST · 사용자 확정 · 크몽 등록 이력 영구 보존]** 크몽에 실제 게시한 상품은 [19개 고유 서비스 카탈로그](docs/strategy/KMONG_29_TO_19_SERVICE_CATALOG_20261113.md) 및 [기계 판독 원장](data/kmong_service_catalog_20261113.json)에서 **절대 삭제하거나 미등록으로 되돌려 이력을 지우지 않는다.** 기존 고유 `service_id`에 실증된 `등록완료`, 등록 URL, 날짜, 상태변경 이력을 누적한다. 판매중단·비공개·삭제 시에도 역사 기록 보존. 신규 상품/옵션/기술결합 기획 전 **등록완료를 포함한 기존 전 목록+원천 29개 모듈 매핑**과 중복·결합 가능성을 먼저 검토한다. 등록 증거 없이 임의로 `등록완료` 표시 금지. 등록 상태와 기술 완성률·출시 승인·[작업중] 마커는 별도.

> **[2026-11-13 KST · 크몽 중복 서비스 통합 정책]** 원래 29종의 각 GitHub 정본과 내부 완성률/개발 [작업중]은 **변경 금지**. 실제 판매 상품 구성은 [크몽 19개 고유 서비스 순위](docs/strategy/KMONG_29_TO_19_SERVICE_CATALOG_20261113.md)와 [정확 29개 매핑](data/kmong_service_catalog_20261113.json)을 따른다. 동일 고객 문제를 해결하는 고급 모듈은 단일 STANDARD/DELUXE/PREMIUM로 구성하되 별도 설계/코드 삭제·기능 누락 금지. SOVIA(독립 감사)와 EAI(로컬 검증형 작업), FFAX(React UI)와 REA_Web(사이트 재구축), DBVORA 등 고객 목적이 다른 제품은 분리. AXMART³ CUBE 내부 플랫폼은 크몽 신규 게시 0건. 고객·금융/법적/라이선스·실기기/브라우저 수용 및 사용자 승인 없는 95% 가정 출시 금지. Sol Ultra Blueprint-Locked 독립검수 의무 유지.

> **[2026-11-13 KST · 크몽 상품 전용 최신 추가 규칙]** 기존 프로젝트/해커톤 AGENTS/사용자 확정 최종설계를 보존한다. [29종 가정95% 상품화 우선순위](docs/strategy/KMONG_P95_HYPOTHETICAL_COMMERCIALIZATION_PRIORITY_20261113.md) 및 [Sol Ultra Blueprint-Locked QA](docs/strategy/KMONG_BLUEPRINT_LOCKED_SOL_ULTRA_QA_20261113.md)를 크몽 SKU 출고 절차에 적용. 최종설계/REQ-ID 전수 추적을 개발·감사·UI PR의 합격기준으로 사용. **Sol Ultra는 총괄 대체/전체 새로 제작하는 담당이 아니라 독립 누락·보안·UX·회귀 감사자**. 승인 전 외부 AI에 비밀/고객자료 전달, 소스 전면 재작성, 기능/데이터 삭제, 판매·배포·권한·유료 CI 변경 불가. 현재 완성률/마커/SALE HOLD 불변.

> **[2026-11-13 KST · 최신 사용자 명시 예외 · ASTRA 단일 제품]** 기존 크몽 `[작업중]` 목표 잠금 규칙은 **Astra PDF Redesigner에 한해 사용자 직접 지시로 해제**됐다. 소유자가 95% 미달(85% 잠정)을 인지하고도 `[작업중]`을 **삭제하고 `[사용자 개입 필요]`로 기록**하도록 지시했다. 이는 목표 달성이나 판매 승인이 **아니며**, 개발 작업 종료·사용자 승인/실물 검증 대기 상태다. `docs/audits/KMONG_16_CURRENT_20261111.md`의 Astra 행을 정본으로 삼아 재개 직접 지시 전에는 `[작업중]`을 자동 복원하지 않는다. PRO20/BUSINESS30 미구현 및 실제 PDF·PC·라이선스 승인 미충족, RELEASE HOLD 보존. **나머지 모든 프로젝트는 기존 목표 잠금 정책 그대로 적용**한다. 과거 Astra `[작업중]` 유지 문구는 당시 이력이며 현재 지시로 대체한다.

> **[2026-11-12 KST 최우선 범위 정정]** 원래 REA_Web은 허가된 사이트의 관찰·Fable5.1 분석·Astra P4 증거/명세·인간 승인·독립 웹앱 재구축 제품. 별도 Private data2web_studio는 CSV/JSON/XLSX/TSV 데이터→독립 HTML/ZIP 생성 제품. 기존 좁은 REA Lite 기술95%를 양쪽 최종상품률로 복사 금지. [제품 분리 감사](docs/audits/REA_WEB_DATA2WEB_PRODUCT_SPLIT_20261112.md) 및 [활성17종 표](docs/audits/KMONG_16_CURRENT_20261111.md) 정본: 기존 15개 수치 보존, 새 두 상품 모두 미산정(UNASSESSED), 17개 평균·합계 미산정. 다른 상품의 [작업중] 목표 잠금·판매 HOLD 유지.

> **[KMONG_IN_PROGRESS_GOAL_LOCK_20261112 — 사용자 최신 직접 지시]** 목표치 완료 전 `[작업중]` 표시를 지우지 않는다. 특히 AI Code Checker의 목표는 **엔지니어링 95%의 검증된 달성**이며, 현재 90% 잠정인 동안 중앙 `kmong-productization/docs/audits/KMONG_16_CURRENT_20261111.md`에 `AI Code Checker **[작업중]**`를 유지한다. 채팅 종료·일시 정지·검증 대기만으로 해당 표시를 해제하지 않는다. 진짜 중단/차단은 별도 HOLD·미검증 상태로 보고하고, 95% 충족 사실과 근거 SHA·테스트를 확인한 뒤에만 해제한다. 이전 일반 ‘종료/보류 시 제거’ 지침과 충돌할 경우 이 최신 사용자 지시가 AI Code Checker P95에 우선한다. 다른 채팅의 상품 표식·점수는 건드리지 않는다.

> **2026-10-31 사용자 최우선 실행 지시 — 백엔드 먼저 / 48시간 목표:** [제품·기술스택·구성 프로그램 확정 → 해커톤 메인 레포 직접 백엔드 집중 → CI 비차단 병렬 검증](docs/strategy/20261031_OWNER_BACKEND_FIRST_48H_EXECUTION_PROTOCOL.md). 최신 확정 제품과 기존 정상 기능은 보존하며, 시작 전 구성 요소/의존성 인벤토리·API/DB 계약·재사용 라이선스·스택을 확정(중요 변경 시 재승인), 각 `lead/*`가 직접 핵심 E2E부터 구현한다. CI 대기 중 **독립 안전 작업**은 진행하되 필수 테스트/보안/실외부 승인 게이트를 넘기지 않는다. **본 공시는 중앙 정책만 적용**, 리드별 구현·통합은 별도 확인 필요.

> **2026-10-28 해총 전 저장소 최상위 공통 운영 공지 (소유자 승인):** [개발 가속·로컬검증·병목제거 통합 정본](https://github.com/hibi89/hackathon-command-center-2026/blob/main/docs/DEV_ACCELERATION_AND_VERIFICATION_20261028.md)을 새 채팅 시작 시 먼저 적용한다. **2026-10-28 당시 활성 개발 4개 슬롯은 KIC(+Disclosure Lightning)·PayPal·UGREEN·LA였음(현재 개발 슬롯 제한으로 사용 금지)**, 합의된 구현/테스트는 **GPT-6 Instant**, 최초 설계·고위험 난제·해총 독립검수는 높은 추론. 본 저장소는 **해총 감독·보고 검수 상황실을 계속 운영**한다. 감독용 문서 조회·검수는 가능하되, 별도 승인 없이 신규 제품 기능 개발·CI·배포는 하지 않는다. GitHub 파일별 왕복·중복 문서 갱신을 줄이고, 기능 단위 커밋·실행된 테스트의 SHA/PASS/FAIL/SKIP·단일 안전한 로컬 검증을 우선한다. 이전 지시의 사소한 변경마다 STATUS/HANDOFF/README 전량 갱신 의무보다 본 공통 프로세스를 우선한다. **기존 설계 동결·보안·외부 호출/결제/고객정보·제출 승인 요건은 절대 완화하지 않는다.** 본 문구는 운영 공지이며 기능 검증이나 배포 승인이 아니다.

> **2026-10-25 최신 역할 지정: 해총 (해커톤 통합총괄)**. 사용자 단문 `너는 해총이다 레포지토리보고 작업이어가셈`으로 본 Public 상황실의 `CHAT_BOOTSTRAP.md` → `docs/HAECHONG_CANONICAL_CONTEXT_20261025.md`를 읽어 완전 복원한다. SMAX²는 별도 Private 저장소의 **스총** 소관. 사용자 2026-10-25~11-07은 SMAX 사장님 SELF 우선 개발 결정. 구형 합동 총괄/13·7채팅 정책·오래된 진도 수치는 최신 결정/원격 증거보다 우선하지 않는다. Public에 Private 사업기밀이나 고객 자료를 옮기지 말 것.

> **상시 최우선: 통합 수뇌부 감독 헌장 (2026-10-24 사용자 지정).** 이 채팅은 단순 진도 집계자가 아니라 KIC·PayPal·UGREEN의 **작업 품질·누락·중복·불필요한 개발·일정 위험을 독립 검수하고, 시정 과제를 발행·추적·재검증하는 최상위 감독자**다. 새 채팅 및 “애들 검수” 요청마다 [통합 수뇌부 상시 감독 헌장](docs/SUPERVISOR_MANDATE.md)을 먼저 읽는다. 실제 대회 코드는 각 리드가 변경하며 사용자 승인 게이트를 지킨다. 이 문서 아래 과거 스냅샷은 정본 최신 상태가 아니다.

> **장기 총괄 범위 확장(2026-10-24):** 이 저장소는 기존 3개뿐 아니라 앞으로 참가하는 **모든 해커톤의 영구 통합 상황실**이다. [운영 헌장](docs/LONG_TERM_HACKATHON_COMMAND.md) · [2027 공식 일정·후보](docs/2027_HACKATHON_WATCHLIST.md) · [후보 JSON](data/future_hackathons.json). **현재 활성 개발 3개/4개 채팅은 그대로**, 2027 후보 2개는 **미등록**. 자동 감시·지출·신규 등록은 실행하지 않음.

> **신규 채팅 한 줄 재개:** `[해커톤총괄 깃헙 레포지토리 확인하고 작업하셈]` → [CHAT_BOOTSTRAP.md](CHAT_BOOTSTRAP.md) → 최신 원격 HEAD/역할/다음 작업. **실제 채팅 4개** 체계 유지. 현재 변경 작업이 끝날 때 진행·인수인계 최신화.

> **최신 사용자 확정(2026-10-24): 실제 채팅 4개.** 통합 총괄 1 + KIC·PayPal·UGREEN 총괄 겸 직접 개발자 각 1. 7개/13개 채팅과 별도 작업자 라우팅은 구형 기록이다. [현행 정책](docs/FOUR_CHAT_EXECUTION_PROTOCOL.md) · [4개 프롬프트](docs/CHAT_TRANSITION_PROMPTS_4.md) · [전환 검수](docs/audits/FOUR_CHAT_TRANSITION_AUDIT_20261024.md)를 최우선으로 읽어라. 기능 브랜치 보존, 대회별 전환 반영은 원격 확인 전 미검증.

# AGENTS — 통합 총괄 역할 안내

이 저장소는 KIC·PayPal·UGREEN을 시작으로 앞으로 사용자가 참가하는 **모든 해커톤**을 추적하는 **보고·일정·포트폴리오 관리 전용** 저장소다. 실제 참가자는 한 명이고 AI 역할은 전체 총괄 1, 대회별 총괄 3, 기능 담당 9로 분리된다.

## 담당 업무
- 각 대회 담당 총괄의 원격 보고서 `HANDOFF.md`, `STATUS.md` 및 근거 커밋을 확인한다.
- 공식 제출 마감(KST)과 내부 작업 목표를 구분하여 `SCHEDULE.md`에 기록한다.
- 등록 상태, 제출물, 테스트/CI, 데모, 위험 및 공식 성과를 이 저장소에 요약한다.
- 대회별 상세 구현과 소스 수정은 해당 대회 총괄에게 맡긴다.

## 증거와 업데이트 원칙
- 원격 브랜치 HEAD·실행 결과·공식 제출 증거를 확인한 항목만 완료로 분류한다.
- 미확인, 미구현, 합성 테스트, 배포 미검증을 분리한다.
- 갱신 시 확인한 날짜(KST), 원격 SHA, CI 링크, 근거 및 남은 작업을 기록한다.
- 본 저장소는 자동 동기화되지 않는다. 사용자의 점검·최신화 요청 시 새 증거를 조회하여 업데이트한다.

## 데이터 및 공개 범위
- 현재 저장소는 **Public**이다.
- 비밀번호·토큰·API 키·개인정보·비공개 고객 자료·기획서 원본은 게시하지 않는다.
- 대회별 원본 소스 저장소를 무단 수정하지 않는다.
- 작업 없는 기간에 형식적인 커밋은 생성하지 않는다.

## 대회별 총괄 보고 진입점 (KIC 검증: 2026-10-24 KST)
KIC는 `hibi89/hibi89-kic-proofinvest` 저장소 `lead/kic` 브랜치의 [`docs/roles/lead/TO_HACKATHON_LEAD.md`](https://github.com/hibi89/hibi89-kic-proofinvest/blob/lead/kic/docs/roles/lead/TO_HACKATHON_LEAD.md)부터 읽는다. 보고서의 HEAD/CI·제출 증거와 맞지 않는 부분이 있으면 실제 원격 검증 결과를 우선한다. KIC 총괄에게 전달할 사항은 전체 총괄 상황판에 기록하며 KIC 기능 담당에게 직접 구현 지시를 내리지 않는다. PayPal/UGREEN에도 담당 총괄이 생기면 같은 방식으로 진입점을 지정한다.

## 새 채팅방 복원·최신화 필수 지침 (2026-10-24)
- 새 해커톤 총괄 채팅은 [START_HERE.md](START_HERE.md) → HANDOFF → STATUS → AGENTS → REQUIREMENTS → SCHEDULE → RISKS → projects/* 순서로 읽는다. 최신 원격 SHA, CI, 제출 증거와 대조한다.
- 주요 개발 보고, 참가/제출, 규정/일정 변경, 승인·차단 해결, 채팅 인수인계 완료 시 [연속성 프로토콜](docs/CONTINUITY_PROTOCOL.md)에 따라 **관련 프로젝트 기록·STATUS·HANDOFF·START_HERE·JSON을 같은 작업에서 갱신**하고 원격 커밋 검증한다.
- 공식 본선: KIC **12팀**, UGREEN **최대 30팀**. PayPal은 별도 본선 정원 없이 2단계 내부 심사. 등록/유효제출/본선/수상 혼동 금지.
- 채팅방 간 자동 공유/실시간 동기화 없음. 시간만 지났다는 이유로 빈 커밋 금지. 사용자 `ㄱ`은 다음 실제 작업 계속 지시.

## PayPal·UGREEN 전담 총괄 보고 고정 경로 (2026-10-24 확인)
- PayPal: [`hibi89/hibi89-paypal-ai-hackathon` `lead/paypal` `docs/roles/lead/TO_HACKATHON_LEAD.md`](https://github.com/hibi89/hibi89-paypal-ai-hackathon/blob/lead/paypal/docs/roles/lead/TO_HACKATHON_LEAD.md).
- UGREEN: [`hibi89/hibi89-ugreen-nas-hackathon` `lead/ugreen` `docs/roles/lead/TO_HACKATHON_LEAD.md`](https://github.com/hibi89/hibi89-ugreen-nas-hackathon/blob/lead/ugreen/docs/roles/lead/TO_HACKATHON_LEAD.md).
- 두 저장소의 각 `main`과 총괄 1개·기능 3개 브랜치, 모든 역할 필수 운영 문서 원격 검증 완료. 그러나 제품 코드·실 API/SDK·CI·배포·공식 제출은 아직 없다.

## 크몽 최종완성률 표의 [작업중] 목표 달성까지 유지 의무 (2026-11-12, 사용자 최신 확정)
- 크몽 제품·별도 육성 후보 담당자는 실제 개발·수정·검증 착수 시 [중앙 최종완성률 및 후보 작업 상태 표](docs/audits/KMONG_16_CURRENT_20261111.md)에서 담당 제품명 옆에 `**[작업중]**`을 표기하고, **이번 작업의 사용자 확정 목표 완성률(예: 95%)과 기준을 제품 STATUS/HANDOFF에 기록**하며 GitHub 커밋을 확인한다.
- **최우선 변경: 목표 완성률을 검증된 근거로 달성하기 전까지 [작업중]을 절대 지우지 않는다.** 채팅 종료·작업 일시중단·차단·다른 상품으로 전환·담당자 변경도 삭제 사유가 아니다. 기존 '전환/중단/보류/종료 시 제거' 규정은 폐기한다. 여러 상품이 목표 미달이면 여러 표식을 유지한다.
- **표식 제거 허용 조건은 오직 해당 상품이 이번에 확정한 목표 완성률에 실제로 도달한 사실을 검증하고, 그 증거·SHA·CI/미검증 범위를 기록한 뒤** GitHub 표에서 제거하는 것뿐이다. 목표 자체를 낮추거나 변경하여 표식을 없애는 조치는 사용자의 명시적 승인 없이 금지한다.
- `[작업중]`은 **미달성 목표가 남아 있음**을 뜻하며 지금 이 순간 실제 코드 실행 중임을 보장하지 않는다. 다른 채팅의 표시·완성률·SHA·RELEASE HOLD를 임의 변경하지 않는다. 기존 표식은 실제 목표 달성 근거가 없으면 보존한다.
- 중앙 문서의 최신 HEAD를 읽고 관련 행만 안전하게 갱신한다. 충돌/권한 실패 시 `KMONG_HUB_SYNC_PENDING`을 제품 STATUS/HANDOFF와 보고에 남기고, 정상 커밋을 확인하지 않은 반영 성공을 주장하지 않는다. 자동 실시간 동기화는 없다.

## 크몽 상품 개발 종료 시 해총 완성률 동기화 (2026-11-11)
- 현재 활성 16종과 최신 SHA의 정본: [크몽 현재 완성률](docs/audits/KMONG_16_CURRENT_20261111.md). 상품 작업·검증·완성률 변경의 같은 완료 단위에서 제품 HANDOFF/STATUS와 해총 KMONG_PRODUCTIZATION·현행 16종 목록·해총 STATUS/HANDOFF를 함께 갱신한다.
- [필수 검증·동기화 프로토콜](docs/audits/KMONG_COMPLETION_SYNC_PROTOCOL_20261111.md). 문서-only/테스트 건수만으로 숫자 상향 금지, 정확 SHA·CI·미검증·RELEASE HOLD 구분. 동기화 실패 시 KMONG_HUB_SYNC_PENDING로 보고하고 거짓 완료 주장 금지.
- **기술적 자동 동기화는 없음.** 다른 채팅/브랜치 커밋만으로 중앙 퍼센트는 변경되지 않는다. 자동 웹훅/토큰/CI 권한 변경은 별도 승인 사항.


### 크몽 제품 저장소 담당자 필수 확인 — 최신 목표 달성 게이트 2026-11-12
- 활성 16종 및 후보 PREP·FFAX·Factory AX 등의 담당자는 제품별 `AGENTS.md` 최상단 `KMONG_WORK_TARGET_GATE_20261112`를 필수 확인한다. 실제 착수 시 중앙 표에 `**[작업중]**` 기입·커밋, 목표 숫자·근거를 기록한다.
- **검증된 목표 완성률에 도달하기 전에는 일시중단·종료·다른 제품 전환을 이유로도 표시를 해제할 수 없다.** 도달·검증한 뒤에만 본인 표시를 제거하고 커밋을 확인한다. 다른 담당자의 표시나 상품 완성률을 추정해 수정하지 않는다.
- 표시는 미달성 목표의 추적 표식이며 자동 실행 증명이 아니다. 허브 갱신 실패 시 `KMONG_HUB_SYNC_PENDING` 기록.

> **[OWNER_FRONTEND_METHOD_03_20261204]** 사용자 승인 제3 프론트엔드 구현 방식: [Direct Web Reference Implementation](docs/strategy/FRONTEND_METHOD_03_DIRECT_WEB_20261204.md). 기존 1·2번 방법 및 제품별 설계 보존. 실제 HTML/CSS/JS와 Chromium 비교 기반, 로컬 BE 연결/권한·안전/검증/출시 관문 유지. 단순 이미지·시안은 기능 코드 완료 아님.
