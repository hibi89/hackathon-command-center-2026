# arXiv → 크몽 연구 상품 후보 영구 원장

> 본 원장은 **개발·상품화 가설**이다. 크몽 판매/다운로드 권한·상품 등록/실매출/완성률을 뜻하지 않는다. 기존 `KMONG-SVC-01..19` 및 29 원천/등록 이력은 중앙 `data/kmong_service_catalog_20261113.json`이 정본. 동일 고객문제를 신규 SKU로 중복 생성하지 않는다. 공개 논문·저자 코드·학습 데이터의 상업 이용 권리와 고객 자료 처리권한은 각각 검증 필요.

| 후보 고유 키 / 첫 발견 | 근거 arXiv | 고객·구체 납품물 | 예상 가격 / 기간 / 난이도(모두 추정) | 기존 SKU/독립성 | 차별화·상업/보안 제한·필수 검증 |
|---|---|---|---|---|---|
| ARXIV-IDEA-SQL-MEM-01 · 2026-11-17 | [MEM-SQL 2611.18338](https://arxiv.org/abs/2611.18338), [DB 포렌식 2611.17304](https://arxiv.org/abs/2611.17304) | 사내 DB 관리자·소상공인; **검증 SQL 재사용·읽기전용 자연어 조회 구성, 템플릿, 리포트·복구 가이드** | **15만~40만원 / 2~5영업일 / 중상** | **DBVORA 고급 기능/기존 상품 연계**. 별도 신규 SKU 아님 | 재검증된 SQL 재사용, 고객 DB 외부전송 없이 로컬 우선. SQL injection/쓰기 차단·권한·스키마 변경·SQLite 합성 데이터/실고객 승인·코드/데이터/모델 상업권 검증. 현재 NOT_BUILT·RELEASE HOLD |
| ARXIV-IDEA-REQ-QA-01 · 2026-11-17 | [SatisFix 2611.16289](https://arxiv.org/abs/2611.16289), [Hierarchical Code Graphs 2611.17388](https://arxiv.org/abs/2611.17388) | SW 외주 발주자·작은 개발팀; **최종요구 REQ-ID 대 코드/테스트/SHA 증거, 누락·회귀·오탐 보고서** | **10만~35만원 / 2~4영업일 / 중상** | **기존 KMONG-SVC-07 코드 검수 고급 옵션**. 신규 SKU 아님 | 에이전트 자기합리화 탐지와 시점 누출 방지. 승인 코드 로컬 처리·원본 무변경·수용 매트릭스·객관적 재검증·소스/고객 권리 필요. 현재 NOT_BUILT·RELEASE HOLD |
| ARXIV-IDEA-WEB-AGENT-QA-01 · 2026-11-17 | [WebArena-Pro 2611.17955](https://arxiv.org/abs/2611.17955), [Web Hallucination 2611.18514](https://arxiv.org/abs/2611.18514) | 쇼핑몰·웹 제작사; **허가 사이트의 브라우저 에이전트 QA 시나리오·재현 증거·수정 우선순위 보고** | **12만~35만원 / 2~5영업일 / 중상** | **기존 KMONG-SVC-14 REA_WEB/SITECRAFT 고급 옵션**. 신규 SKU 아님 | '없는 UI 요소 클릭' 방어, 실제 P2 브라우저 테스트. 인증/로그인·고객 데이터/웹 서비스 허가·외부 평가 데이터/모델 상업권·로그 삭제 기준 필요. 현재 NOT_BUILT·RELEASE HOLD |

## 연구 기반 내부 기술 후보 (크몽 게시 예정 목록과 분리)
- **ARXIV-RD-HARNESS-01 (2026-11-17):** [ModHarness-RL](https://arxiv.org/abs/2611.18533) + [CoReMem](https://arxiv.org/abs/2611.17316)에서 가져온 '검증된 실행 기록·문맥 압축·가치 평가' 원리. My Local AI/EAI/HAE에 우선 적용 가능성을 연구하지만 현재 미구현; 고객 상품 아님.
- **ARXIV-RD-TREEMEM-01 (2026-11-17):** [TreeAgent](https://arxiv.org/abs/2611.13946) 구조 보존 문맥 분할 아이디어. EAI/REA_WEB/DATA2WEB 관련. 소스 Apache-2.0 메타데이터만 확인; LICENSE/NOTICE/데이터 별도 검증 필요.

## 운영 불변조건
- 예상 판매가격·납기는 시장 검증 전 가설이며 매회 허위 매출/상품 게시 상태 갱신 금지.
- 실제 새 아이디어를 발견해도 기존 19 SKU/현재 원장의 후보와 고객 목적이 동일하면 **EXTENSION**으로 연결만 하고 중복 후보 ID 생성 금지.
- 기존 후보를 재검토하면 최초 발견일·원본 URL·이전 판단을 보존하고 일자별 재검토 메모만 누적한다.
- 고객 개인/비공개 자료 공개, 유료 API, 권한/상용 출시/크몽 등록은 사용자 별도 승인 필요.


## 2026-11-20 연구 재검토 — ARXIV-2026-11-20-1130-KST
- **기존 ARXIV-RD-HARNESS-01 확장:** [SCH 2611.24357](https://arxiv.org/abs/2611.24357) 상태/증거 분리 및 [Timeout Cascades 2611.24324](https://arxiv.org/abs/2611.24324) 무료 우선 라우팅을 MLA/EAI/HAE/SOVIA/FFAX 내부 옵션으로 검토. 기존 고객문제 중복으로 **신규 SKU/후보 ID 생성 0**.
- **기존 ARXIV-IDEA-REQ-QA-01 재검토:** [SCAFFOLD 2611.23990](https://arxiv.org/abs/2611.23990)의 버전·권한·근거 유효성 원칙을 SVC-07 검수 옵션에 추가 검토. 개념 논문, 구현/검증 없음. 추정 12~35만원·3~6일·중상.
- **기존 ARXIV-IDEA-WEB-AGENT-QA-01 재검토:** [Visual Audit 2611.24867](https://arxiv.org/abs/2611.24867)의 동일 관찰 예산 비교를 SVC-14/REA_WEB 옵션으로 검토. 추정 12~35만원·2~5일·중상.
- **GateWatch 2611.24619:** MLA/SOVIA 규칙 기반 모니터링의 연구 참고만. Gemma/vLLM/SAE 실험 수치는 GTX1050Ti에서 미재현. 모델·데이터·의존권리 미확인.
- **고객 인수/권리:** 로컬 합성 QA, 원본 불변, 명시적 권한, 민감정보 비전송, LICENSE/NOTICE/모델/데이터 상업권리 개별 확인 필수. 신규 19 SKU 변경·크몽 등록·출시·실구현 **없음**.


## 2026-11-24 research review — ARXIV-2026-11-24-1130-KST
- ARXIV-IDEA-REQ-QA-01: [2611.27112](https://arxiv.org/abs/2611.27112), [2611.26666](https://arxiv.org/abs/2611.26666), [2611.27829](https://arxiv.org/abs/2611.27829): existing SVC-07 option, independent policy enforcement and version-bound evidence/contract checks; KRW 120k–350k / 2–5 days / medium-high.
- ARXIV-RD-HARNESS-01: [2611.27090](https://arxiv.org/abs/2611.27090): recovery test pack and state reconciliation, existing internal research only, MLA/EAI HOLD; hypothetical KRW 100k–300k / 2–5 days / medium-high.
- ARXIV-IDEA-SQL-MEM-01: [2611.26665](https://arxiv.org/abs/2611.26665): DBVORA read-only ledger consistency audit extension; KRW 150k–400k / 3–6 days / medium-high.
- Existing customer problems retained, no new candidate IDs/SKUs. Full catalog not independently re-read. Prices unvalidated. Customer-authorized local data, disposable fixtures, independent acceptance, commercial LICENSE/NOTICE/dependency/model/data rights review required. No code reuse, implementation, registration or release.


## 2026-11-27 research review — ARXIV-2026-11-27-1130-KST
- ARXIV-IDEA-REQ-QA-01: [2611.34617](https://arxiv.org/abs/2611.34617), [2611.34875](https://arxiv.org/abs/2611.34875): SVC-07 early risk-stratified tests and diff-scope report; KRW 100k–300k / 2–4 days / medium-high. Full independent acceptance remains mandatory.
- ARXIV-IDEA-SQL-MEM-01: [2611.32636](https://arxiv.org/abs/2611.32636): DBVORA invariant test extension, read-only report; KRW 100k–300k / 2–5 days / medium-high.
- ARXIV-RD-HARNESS-01: [2611.34624](https://arxiv.org/abs/2611.34624), [2611.34327](https://arxiv.org/abs/2611.34327): memory replay and budget comparison, internal research only; KRW 80k–250k / 2–4 days / medium, MLA/EAI HOLD.
- No new customer problem IDs or SKU. Full catalog not reread; prices unvalidated. Customer-authorized local data, independent acceptance, commercial LICENSE/NOTICE/dependency/model/data rights review required. No implementation, registration or release.


## 2026-12-01 research review — ARXIV-2026-12-01-1130-KST
- ARXIV-IDEA-REQ-QA-01 / SVC-07: 2611.37465, 2611.37957; small software teams, independent issue-to-fix evidence matrix and missing-approval test report; KRW 100k–250k / 2–4 days / medium-high; distinguishes merged from verified; existing extension.
- ARXIV-IDEA-WEB-AGENT-QA-01 / SVC-14: 2611.37418; web agencies, standalone Playwright relation suite and report; KRW 100k–250k / 2–4 days / medium-high; deterministic paired runs; existing extension.
- ARXIV-IDEA-SQL-MEM-01 / DBVORA: 2611.36905; DB operators, read-only workload regression report and reproducible fixtures; KRW 100k–250k / 2–4 days / medium; change-directed workloads; existing extension.
- ARXIV-RD-HARNESS-01: 2611.35997 internal memory application checks; no new SKU.
- No new customer problem IDs; full 19 SKU catalog not independently reread. Prices/lead times unvalidated. Customer-authorized local copies only, no secrets, independent acceptance, original preservation, license/NOTICE/dependency/model/data rights review before commercial use. NOT_BUILT / RELEASE HOLD; no registration.


## 2026-12-08 recovery review — ARXIV-2026-12-08-RECOVERY-1204
- ARXIV-IDEA-REQ-QA-01 / SVC-07 EXTENSION: 2612.02506, 2612.04234, 2612.03914; small teams and outsourcing clients; independent merge-readiness and cross-module contract report; KRW 100k–300k / 2–4 days / medium-high; detects scope drift despite passing tests.
- ARXIV-RD-HARNESS-01 internal research: 2612.02524; hypothetical automation operator recovery test pack with fault-injection evidence, KRW 100k–300k / 2–5 days / medium-high; distinguishes committed effects from retries.
- ARXIV-RD-TREEMEM-01 internal research: 2612.03740; hypothetical local agent operator memory consistency report and replay fixtures, KRW 80k–200k / 2–4 days / medium; dependency invalidation rather than retrieval alone.
- No new IDs/SKUs; full 19 SKU catalog not reread, prices unvalidated. Customer-authorized local copies, no secrets, original preservation, independent acceptance and commercial LICENSE/NOTICE/dependency/model/data rights review required. NOT_BUILT / RELEASE HOLD.


## 2026-12-11 research review — ARXIV-2026-12-11-RECOVERY-1208

- ARXIV-IDEA-REQ-QA-01 / SVC-07 EXTENSION: 2612.06203, 2612.07455; small teams and outsourcing clients; standalone requirement-test evidence matrix and approved repair replay report; KRW 100k–250k / 2–4 days / medium-high; deterministic acceptance instead of model-only links.
- ARXIV-RD-HARNESS-01 internal research: 2612.06859, 2612.07500; hypothetical local automation operators; standalone bounded revision and budget benchmark report; KRW 80k–200k / 2–4 days / medium; best-round selection and budget caps.
- ARXIV-RD-TREEMEM-01 internal research: 2612.07503; hypothetical agent operators; standalone missing-evidence recovery fixtures and report; KRW 100k–250k / 2–5 days / medium-high; permission-aware recovery.
- No new SKU or candidate IDs; full 19 SKU catalog not reread, prices unvalidated. Customer-authorized local copies, original preservation, no secrets, independent acceptance, commercial LICENSE/NOTICE/dependency/model/data rights review required. NOT_BUILT / RELEASE HOLD.


## 2026-12-15 research review — ARXIV-2026-12-15-RECOVERY-1211
- ARXIV-IDEA-REQ-QA-01 / SVC-07 EXTENSION: 2612.14604, 2612.14628; small teams/outsourcing clients; standalone repeated regression and action-policy evidence report; KRW 100k–300k / 2–5 days / medium-high; distinguishes transient passes and missing approvals.
- ARXIV-IDEA-SQL-MEM-01 / DBVORA EXTENSION: 2612.14398, 2612.15333; DB operators/analysts; standalone read-only authorization and statistical validity report with synthetic fixtures; KRW 150k–400k / 3–6 days / medium-high; detects privilege drift and false discoveries.
- ARXIV-RD-HARNESS-01 internal research: 2612.15434; automation operators; standalone cost-per-success and runtime benchmark report; KRW 80k–200k / 2–4 days / medium; cache/order-aware measurement.
- Existing customer problems retained; no new SKU or candidate IDs. Full 19 SKU catalog and product source not reread. Prices unvalidated. Customer-authorized local copies, original preservation, no secrets, independent acceptance, commercial LICENSE/NOTICE/dependency/model/data rights review required. NOT_BUILT / RELEASE HOLD.


## 2026-12-18 research review — ARXIV-2026-12-18-RECOVERY-1215
- ARXIV-IDEA-REQ-QA-01 / SVC-07 EXTENSION: 2612.25263, 2612.18116; outsourced software clients and small teams; standalone hidden regression suite and claim-to-evidence matrix; KRW 100k–300k / 2–5 days / medium-high; measure real defect detection, not coverage alone.
- ARXIV-IDEA-SQL-MEM-01 / SVC-08 and SVC-01/02 adjacent EXTENSION: 2612.17791, 2612.17377, 2612.18116; DB operators and spreadsheet users; standalone read-only anomaly report, repair preview and SQL fixture pack; KRW 100k–300k / 2–5 days / medium-high; abstain on ambiguity and preserve originals.
- ARXIV-RD-TREEMEM-01 / SVC-11,13 adjacent internal research: 2612.18963, 2612.15556, 2612.25259; automation operators; hypothetical standalone dependency/merge rollback and evidence fixture report; KRW 80k–250k / 2–5 days / medium-high; no new SKU. 2612.25152 and 2612.25200 remain research references for planning and UI anchors.
- Compared all 19 ranked service IDs and packages in data/kmong_service_catalog_20261113.json, blob 93da57450d009039591fdd656fdf2477ab650384. Existing customer problems retained; zero new candidate IDs/SKUs. This dated catalog is not current listing evidence. Product source and final designs not independently audited; no implementation/registration. Estimates unmeasured. Customer-authorized local inputs only, no secrets, reversible changes, independent acceptance, commercial code/NOTICE/dependency/model/data rights required. NOT_BUILT / RELEASE HOLD.


## 2026-12-22 research review — ARXIV-2026-12-22-1130-KST
- ARXIV-IDEA-REQ-QA-01 / SVC-07 EXTENSION: 2609.38269, 2612.30697, 2612.29676, 2612.30947; outsourced software clients and small teams; standalone hidden acceptance matrix, package provenance and scope report; KRW 120k–350k / 2–5 days / medium-high; independent acceptance and manifest checks, no code modification.
- ARXIV-IDEA-SQL-MEM-01 / SVC-08 and SVC-01/02 adjacent EXTENSION: 2612.28376, 2612.29548; DB operators; standalone read-only SQL intent/rule and lineage fixture report; KRW 100k–300k / 2–5 days / medium-high; deterministic compiler and reference comparisons, no real database without approval.
- ARXIV-RD-HARNESS-01 / SVC-12 and 13 adjacent internal research: 2612.29645, 2612.29455, 2612.30095; automation operators; hypothetical standalone action approval/recovery and memory retrieval QA report; KRW 100k–300k / 3–6 days / medium-high; external acceptance, rare identifier recall; SVC-06/11 overlap also noted. Not a new listing.
- All 19 ranked service IDs/packages and existing product ledger compared against dated catalog data/kmong_service_catalog_20261113.json blob 93da57450d009039591fdd656fdf2477ab650384. No new customer problem IDs or SKU. Prices/lead times estimates only, no market validation. Local authorized/synthetic inputs, originals unchanged, no secrets, separate commercial code/NOTICE/dependency/model/data rights review, explicit acceptance. No implementation, launch, registration. NOT_BUILT / RELEASE HOLD.


## 2026-12-25 research review — ARXIV-2026-12-25-1130-KST
- ARXIV-IDEA-REQ-QA-01 / SVC-07 EXTENSION: 2612.37838, 2612.37761; outsourcing customers/small teams; independently deliver hidden acceptance, delayed-state/restart and blind-review defect report; KRW 120k–350k / 2–5 days / medium-high. Distinguish static success from post-transition correctness; separate grader and scope checks.
- ARXIV-IDEA-SQL-MEM-01 / SVC-08, SVC-01/02 adjacent EXTENSION: 2612.38209, 2612.38777; database operators and data report customers; deliver read-only query contract report, fanout/date/null fixtures and causal fault coverage; KRW 120k–350k / 2–5 days / medium-high. No live access or customer write, no unsupported-query guarantee.
- ARXIV-IDEA-WEB-AGENT-QA-01 / SVC-14 and SVC-10 adjacent EXTENSION: 2612.39766, 2612.39754; web agencies and authorized app owners; deliver multi-step browser workflow trace, persistence/permission checks and independent acceptance report; KRW 120k–350k / 2–5 days / medium-high. Functional behavior and policy, not screenshot similarity only.
- ARXIV-RD-HARNESS-01 internal research only: 2612.39690, 2612.39739; persistent context budget, handoff, deterministic bounded skills; SVC-11/12/13 adjacent. No new customer problem or candidate ID.
- All 19 ranked SKU packages compared against data/kmong_service_catalog_20261113.json blob 93da57450d009039591fdd656fdf2477ab650384 and existing product ledger; dated strategy only, not current live listing evidence. No new SKU or candidate ID. Prices/lead times unvalidated estimates. Authorized local/synthetic data only, original preservation, no secrets, independent acceptance, separate LICENSE/NOTICE/dependency/model/data/reference asset rights; no source reuse until rights cleared. NOT_BUILT / RELEASE HOLD.


## 2026-12-29 research review — ARXIV-2026-12-29-1130-KST
- ARXIV-IDEA-REQ-QA-01 / SVC-07 EXTENSION: 2612.40337, 2612.39844, 2612.40155; outsourcing clients/small teams; standalone executable acceptance contract, mutation and action-effect report with paired configuration fixtures; KRW 120k–350k / 2–5 days / medium-high. Independent oracle and false-pass detection, original unchanged.
- ARXIV-IDEA-SQL-MEM-01 / SVC-08 and SVC-01/02 adjacent EXTENSION: 2612.40654, 2612.39776; DB operators/data preparation clients; standalone read-only evidence triage, near-duplicate preview, synthetic regression and recovery report; KRW 120k–350k / 2–5 days / medium-high. No production severity claim from synthetic tests.
- ARXIV-RD-HARNESS-01 and ARXIV-RD-TREEMEM-01 internal research: 2612.41368, 2612.39825; local AI operators; hypothetical independent fixed-budget harness/memory benchmark and recall/recovery report; KRW 100k–300k / 2–5 days / medium-high; SVC-06/11/12/13 adjacent; no new SKU or candidate ID.
- All 19 ranked services and packages in data/kmong_service_catalog_20261113.json (blob 93da57450d009039591fdd656fdf2477ab650384) and prior idea ledger compared. Dated catalog not current listing evidence. No new customer problem IDs. Estimates only; customer-authorized local inputs or synthetic data, originals preserved, no secrets, independent acceptance, separate commercial LICENSE/NOTICE/dependency/model/data rights review. NOT_BUILT / RELEASE HOLD.


## 2027-01-01 research review — ARXIV-2027-01-01-1130-KST
- ARXIV-IDEA-REQ-QA-01 / SVC-07 EXTENSION: 2612.47484, 2612.47646, 2612.04234 recheck; small teams and outsourcing clients; standalone blind acceptance/oracle and repeated-run variance report with cross-module change propagation and negative tests; KRW 120k–350k / 2–5 days / medium-high. No code modification; no success claim from model judges alone.
- ARXIV-IDEA-SQL-MEM-01 / SVC-08 and SVC-01/02 adjacent EXTENSION: 2612.47646, 2612.47799; DB operators; standalone paired read-only query/output and synthetic partial-commit recovery report, source/target mismatch and NULL/duplicate/date fixtures; KRW 150k–400k / 3–6 days / medium-high. No production DB access or write, no Oracle reproduction claimed.
- ARXIV-RD-HARNESS-01 / SVC-11/12/13 adjacent internal research: 2612.47240, 2612.47799, 2612.48057, 2612.47497; local automation operators; hypothetical standalone loop-budget comparison, typed rule/approval and fault-replay audit package; KRW 100k–300k / 2–5 days / medium-high. No new candidate ID or SKU, no live side effects.
- All 19 services and packages in data/kmong_service_catalog_20261113.json blob 93da57450d009039591fdd656fdf2477ab650384 and existing idea ledger reviewed; dated catalog is not live listing evidence. Prices unvalidated, customer-authorized synthetic/local copies only, original preservation, no secrets, independent acceptance, commercial code/NOTICE/dependency/model/data rights required. NOT_BUILT / RELEASE HOLD.
