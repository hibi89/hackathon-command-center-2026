# arXiv research — 2026-12

## ARXIV-2026-12-01

run_id: ARXIV-2026-12-01-1130-KST

Official announcement 2026-11-30 (cs.AI/cs.SE recent lists); v1 dates checked on individual abstracts. Full-text audit, GitHub code URL, README, LICENSE original, NOTICE, dependency/model/data rights unverified for all five. No code reuse. cs.DB/cs.CL cross-list only; not exhaustive. Local Windows/GTX1050Ti/16GB, CPU-first, no paid API or VM; estimates are synthetic MVP labor, not measured; integration and independent acceptance excluded. Project mapping based on prior research scope, not fresh product-source audit.

### 1. Merged, but Did It Fix the Issue? Using LLMs to Link GitHub Issues to Their Fixes
- https://arxiv.org/abs/2611.37465 — announced 2026-11-30; v1 2026-11-27 UTC.
- Author evidence and limitations: 1,051 issues / 699 repositories; best setups 92–93% accuracy; no-fix recognition Sonnet 88%, Qwen3-4B 53%. Dataset-specific, not independent reproduction.
- Proposed local application and gates: HAE/REQ Evidence Auditor: bind issue, diff, test and SHA; merged is not PASS. 8–16h for schema, rules, fixtures; test false positives and no-fix cases.

### 2. AMoRE: An agentic framework for end-to-end metamorphic testing of web applications
- https://arxiv.org/abs/2611.37418 — announced 2026-11-30; v1 2026-11-27 UTC.
- Author evidence and limitations: Five sites, 100 attempts, 63 compiled relations, 48 executed successfully; preliminary, execution is not proof of correctness.
- Proposed local application and gates: FFAX/REA_WEB: manually seed relations and compile deterministic Playwright checks; 8–16h for fixtures and runner; test state reset, authorization and false oracles.

### 3. MultiVerse: A Trustworthy Tool-Use Benchmark for Real-World Task Delegation under Harnesses
- https://arxiv.org/abs/2611.37957 — announced 2026-11-30; v1 2026-11-27 UTC.
- Author evidence and limitations: 35 simulated services, 809 tools; strongest pair 70%, open-weight comparison 52.4%; 29.5% of multi-turn attempts omit necessary user consultation. Simulated benchmark.
- Proposed local application and gates: HAE/MLA: mock tool contracts, missing-approval and missing-input cases; 8–16h for fixtures and verifier; separate infrastructure failure from agent failure. Project page https://multiverse-benchmark.com (code not verified).

### 4. From Code Changes to Slowdowns: An Empirical Study of Performance Regressions in Open-Source Database Kernels
- https://arxiv.org/abs/2611.36905 — announced 2026-11-30; v1 2026-11-27 UTC.
- Author evidence and limitations: Nine systems, 668 regression families; 22 replayed, detectors reached seven, developer benchmarks none. Historical sample, not a product benchmark.
- Proposed local application and gates: DBVORA/DATA2WEB: SQLite synthetic workload matrix, repeated timings and result equality; 6–12h; control warmup, variance and data size; no production writes.

### 5. Memory Matters, but Retrieval Is Not Enough: An Empirical Study of Memory Systems
- https://arxiv.org/abs/2611.35997 — announced 2026-11-30; v1 2026-11-26 UTC.
- Author evidence and limitations: 40 tasks, 1,440 observations; mean progress 0.238 baseline, 0.316 Mem0, 0.311 Hindsight; strict completion near floor. Model-dependent, no local reproduction.
- Proposed local application and gates: MLA/EAI: SQLite evidence retrieval plus explicit application checks; 8–16h for replay fixtures and metrics; test stale memory, privacy and strict completion. HOLD unchanged.

## Product review
- ARXIV-IDEA-REQ-QA-01 / SVC-07: 2611.37465, 2611.37957; small software teams, independent issue-to-fix evidence matrix and missing-approval test report; KRW 100k–250k / 2–4 days / medium-high; distinguishes merged from verified; existing extension.
- ARXIV-IDEA-WEB-AGENT-QA-01 / SVC-14: 2611.37418; web agencies, standalone Playwright relation suite and report; KRW 100k–250k / 2–4 days / medium-high; deterministic paired runs; existing extension.
- ARXIV-IDEA-SQL-MEM-01 / DBVORA: 2611.36905; DB operators, read-only workload regression report and reproducible fixtures; KRW 100k–250k / 2–4 days / medium; change-directed workloads; existing extension.
- ARXIV-RD-HARNESS-01: 2611.35997 internal memory application checks; no new SKU.
- No new customer problem IDs; full 19 SKU catalog not independently reread. Prices/lead times unvalidated. Customer-authorized local copies only, no secrets, independent acceptance, original preservation, license/NOTICE/dependency/model/data rights review before commercial use. NOT_BUILT / RELEASE HOLD; no registration.

Sources: https://arxiv.org/list/cs.AI/recent ; https://arxiv.org/list/cs.SE/recent


## ARXIV-2026-12-08

run_id: ARXIV-2026-12-08-RECOVERY-1204

Recovery of five candidates first discovered 2026-12-04, absent from index at start HEAD c2640f8a00e21a4061c3f7408633a635bc1e9644. Announcement 2026-12-03 per prior run's official list observation (not independently reconfirmed for each ID today). Individual arXiv abstract and v1 history verified today; full text audit pending. Unless stated, public code URL unverified; README, LICENSE original, NOTICE, dependency/model/data rights unverified for all. No code reuse. Windows GTX1050Ti/16GB CPU-first synthetic MVP estimates based on small rules/schema/fixtures, not measured; integration and independent acceptance excluded. Project mapping is provisional, not a fresh product-source audit.

### MergeReady-Bench: Evaluating and Improving Coding Agents Beyond Test Passing
- https://arxiv.org/abs/2612.02506 — v1 2026-11-30 UTC.
- Author abstract evidence: 900 attempts: 400 solved, 172 merge-ready; seven Vue tasks improved merge readiness 23% to 49% after harness changes. Small intervention sample, judge-dependent. Code https://github.com/relai-ai/agent-eval-loop (repository page accessed; README/LICENSE/NOTICE/dependencies not separately verified).
- Proposed application: HAE/REQ Evidence Auditor: independent scope, test and report checks; 8–16h; fixtures for passing tests with wrong scope.

### Locally Correct, Globally Wrong: The Defects Humans Had to Catch in an Agent-Built System
- https://arxiv.org/abs/2612.04234 — v1 2026-12-02 UTC.
- Author abstract evidence: 95 defects across 57 agent commits; inconsistent sources of truth and incomplete propagation; single deployed system, poster study.
- Proposed application: FFAX/EAI: cross-module contract fixtures and change propagation checks; 8–16h; verify global invariants.

### "I Know Better Than You" : Evaluating Silent Instruction Overrides Across 15 Frontier and Open-Source Language Models in Enterprise Workflows
- https://arxiv.org/abs/2612.03914 — v1 2026-12-02 UTC.
- Author abstract evidence: 2,175 evaluations, 145 prompts, 15 models; pooled two models 36.2% vs other 13 5.8% silent overrides. Prompt suite and judging specific; not universal model ranking.
- Proposed application: HAE/MLA: compare structured approved instructions to output; 6–12h; distinguish legitimate safety refusals from silent edits.

### Safe Continuation in LLM Agents: Runtime and Tool-Contract Boundaries
- https://arxiv.org/abs/2612.02524 — v1 2026-12-01 UTC.
- Author abstract evidence: Controlled three-model analysis: effect-aware interfaces reduced duplicate effects by 0.569 and unsafe commits by 0.500; postcondition checks reduced false terminal claims by 0.278. Fault-specific controlled results.
- Proposed application: MLA/EAI: SQLite operation journal, idempotency and readback; 8–16h; inject timeout after commit, stale read and restart.

### DUNE: Keeping Derived Memories Consistent with Changing Facts
- https://arxiv.org/abs/2612.03740 — v1 2026-12-02 UTC.
- Author abstract evidence: 3,200 two-session scenarios; source update 84.8%, derived update 73.6%. Benchmark-specific; no local reproduction.
- Proposed application: MLA/EAI: dependency graph in SQLite, invalidate derived facts; 6–12h; test cycles, stale facts and deletion.


## ARXIV-2026-12-11

run_id: ARXIV-2026-12-11-RECOVERY-1208

Start HEAD 6da0a5a332f178ac58f8827c36b070478cae3aba. Prior 12/04 five IDs present in all relevant ledgers; no duplicate recovery. Five candidates first discovered 2026-12-08, individual official abstracts and v1 histories checked today. Announcement dates 12/07 for first four and 12/04 for last per prior observation, not independently reconfirmed. Full text audit and local reproduction pending. Except S-Code, public code URL unverified; README, LICENSE original, NOTICE, dependencies/model/data rights unverified for all. No reuse. Windows GTX1050Ti/16GB CPU-first synthetic MVP estimates, not measured; project mapping provisional, no fresh product source audit. Latest 12/10 official cs.AI/cs.SE lists screened partially; follow-up candidates 2612.15434, 2612.14628, 2612.14604, 2612.14398, 2612.15333 not individually verified. cs.DB/cs.CL separate screening pending.

### Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents
- https://arxiv.org/abs/2612.07455 — v1 2026-12-04 UTC.
- Author abstract: success +10.6/+12.0 percentage points at two call budgets, 22–23% fewer calls per solved task; smaller gains on adapted benchmarks. Approval and two independent evaluators for shared skills. Code https://github.com/sai-foundation/s-code (repository page checked; README/LICENSE/NOTICE/dependencies not separately verified).
- Proposed application: HAE/MLA: approved repair lessons with version-bound evidence; 8–16h schema, replay fixtures and approval checks; reject stale or unsafe lessons.

### How Far Is a Local Self-Adaptive Agent from Frontier Models on Scientific Code?
- https://arxiv.org/abs/2612.06859 — v1 2026-12-04 UTC.
- 70 notebooks, 27B/122B models; no significant gain after round eight; error-free but incorrect output gap 8.8–35.7%. Hardware/model mismatch: neither model fits 4GB VRAM.
- Proposed application: MLA/EAI: bounded revision with deterministic output oracle and best-round retention; 8–16h; compare 4B baseline and cap runtime.

### CORE-MAS: Counterfactual, Task-Aware Recoverable Memory for Collaborative LLM Agents
- https://arxiv.org/abs/2612.07503 — v1 2026-12-04 UTC.
- Controlled procurement benchmark: Qwen3-4B fault-weighted accuracy +12.9–23.5 points vs baselines; task-specific storage and fault assumptions.
- Proposed application: MLA/EAI/HAE: SQLite provenance and complementary evidence paths; 10–20h; inject missing records, enforce access restrictions and fail closed.

### Three Types of Cost-Aware LLM Routing
- https://arxiv.org/abs/2612.07500 — v1 2026-12-04 UTC.
- Eight routing methods evaluated with financial cost and estimated energy; similar quality-cost frontiers can differ by objective; no universal savings figure in abstract.
- Proposed application: MLA/FFAX: distinguish per-task cap, marginal gain and shared budget; 6–12h rules and replay; test budget exhaustion and no paid fallback.

### Cost-Effective Maintenance of Requirements-Test Alignment via Quantized LLMs
- https://arxiv.org/abs/2612.06203 — v1 2026-12-03 UTC.
- 433 requirements and 408 tests across four datasets; Mistral-7B GPTQ/AWQ comparable to full precision with GPU memory reduced by more than half; latency not necessarily improved.
- Proposed application: REQ Evidence Auditor/HAE: local candidate trace links with deterministic evidence and human acceptance; 8–16h; test false links, missing requirements and memory limits.

### Product review

- ARXIV-IDEA-REQ-QA-01 / SVC-07 EXTENSION: 2612.06203, 2612.07455; small teams and outsourcing clients; standalone requirement-test evidence matrix and approved repair replay report; KRW 100k–250k / 2–4 days / medium-high; deterministic acceptance instead of model-only links.
- ARXIV-RD-HARNESS-01 internal research: 2612.06859, 2612.07500; hypothetical local automation operators; standalone bounded revision and budget benchmark report; KRW 80k–200k / 2–4 days / medium; best-round selection and budget caps.
- ARXIV-RD-TREEMEM-01 internal research: 2612.07503; hypothetical agent operators; standalone missing-evidence recovery fixtures and report; KRW 100k–250k / 2–5 days / medium-high; permission-aware recovery.
- No new SKU or candidate IDs; full 19 SKU catalog not reread, prices unvalidated. Customer-authorized local copies, original preservation, no secrets, independent acceptance, commercial LICENSE/NOTICE/dependency/model/data rights review required. NOT_BUILT / RELEASE HOLD.


## ARXIV-2026-12-15

run_id: ARXIV-2026-12-15-RECOVERY-1211

Start HEAD 4c2657a8bd148088cd4065204da1e383fd4756f2. Prior 12/04 and 12/08 candidate IDs present in index; 12/11 five candidates individually checked today. Announcement 2026-12-10 per prior official list observation, not independently reconfirmed. All v1 2026-12-09 UTC. Abstract-level evidence only; full text and local reproduction pending. Three linked public repositories accessed; README, LICENSE original, NOTICE, dependencies/model/data rights not separately verified for any. No code reuse. Windows GTX1050Ti/16GB CPU-first synthetic MVP estimates based on rules, schema and fixtures; not measured; integration and independent acceptance excluded. Project mapping provisional.

### Automated Diagnosis and Repair of Failing Tests in Continuous Integration: A Production System
- https://arxiv.org/abs/2612.14604
- Author evidence/limits: 441 failures attempted; 186/280 PRs merged, covering 220 failures; 154 confirmed, 18 recurred, 48 pending. Median nonpass rate 5.8% to 1.6%. Commercial agent costs $3.30/diagnosis and $20.96/merged PR; not free or independently reproduced.
- Proposed application: HAE/REQ Evidence Auditor: repeated deterministic regression and failure signature tracking, 8–16h; distinguish flaky tests from product defects; no CI modification.
- Public code: Code URL unverified.

### Which Rules Govern Which Actions: Specification Modeling of Agent Skills
- https://arxiv.org/abs/2612.14628
- Author evidence/limits: 20 real skills; reviewed specifications yielded 86.4%/87.3% answer accuracy vs 69.2%/72.5% direct source. Human review and manual TLA+ case study limit automation claims.
- Proposed application: HAE SovereignGuard/MLA/EAI: action-rule-evidence matrix, 8–16h; deny unknown actions, test conflicting rules and approval boundaries.
- Public code: https://github.com/luan-xiaokun/remit

### Four-Boundary Assurance for Authorization Compilation Across Data Platforms
- https://arxiv.org/abs/2612.14398
- Author evidence/limits: Ranger matched 122880 generated requests; PostgreSQL and Unity Catalog only eight/four decisions; 157 corrupted artifacts rejected. Parser trusted; narrow fragment admitted none of 226 CedarBench scenarios.
- Proposed application: DBVORA/HAE: compare intended policy, compiled model, runtime and installed state on synthetic fixtures, 10–20h; read-only, deny by default, no live grants.
- Public code: Code URL unverified.

### Multiplicity Amnesia and Paralysis in LLM Data Agents
- https://arxiv.org/abs/2612.15333
- Author evidence/limits: 328 frontier sessions; null false findings 18/28 unassisted vs 0/28 ledger and prompted statistician; planted signal recovery 55.6% vs 13.9%. Alternative BH protocol recovered 69.4% vs ledger 57.2%; no demonstrated added ledger benefit for frontier models. Local study 656 sessions; synthetic credit data and 31B model limit transfer.
- Proposed application: DBVORA/DATA2WEB/candle_scraper: count hypotheses, stratify and correct multiple tests, 8–16h; null/known-signal fixtures, no investment claims.
- Public code: https://github.com/eldridzakis/signal-guard

### Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode
- https://arxiv.org/abs/2612.15434
- Author evidence/limits: 8520 planned cells, six models/five providers; second suite savings 21.8% and 16.6% for two models, absent on first suite. Cache accounting reversed effect for three models; cache breakpoint changed cost 3.4x. No universal savings.
- Proposed application: MLA/FFAX/CPAA: local elapsed time, tokens, success and retry ledger, 6–12h; counterbalance order and separate cost per success; no paid API.
- Public code: https://github.com/Max6617/agent-cost-pitfalls

### Product review
- ARXIV-IDEA-REQ-QA-01 / SVC-07 EXTENSION: 2612.14604, 2612.14628; small teams/outsourcing clients; standalone repeated regression and action-policy evidence report; KRW 100k–300k / 2–5 days / medium-high; distinguishes transient passes and missing approvals.
- ARXIV-IDEA-SQL-MEM-01 / DBVORA EXTENSION: 2612.14398, 2612.15333; DB operators/analysts; standalone read-only authorization and statistical validity report with synthetic fixtures; KRW 150k–400k / 3–6 days / medium-high; detects privilege drift and false discoveries.
- ARXIV-RD-HARNESS-01 internal research: 2612.15434; automation operators; standalone cost-per-success and runtime benchmark report; KRW 80k–200k / 2–4 days / medium; cache/order-aware measurement.
- Existing customer problems retained; no new SKU or candidate IDs. Full 19 SKU catalog and product source not reread. Prices unvalidated. Customer-authorized local copies, original preservation, no secrets, independent acceptance, commercial LICENSE/NOTICE/dependency/model/data rights review required. NOT_BUILT / RELEASE HOLD.

### Follow-up candidates (list-level only, not indexed)
Official cs.DB/cs.CL recent lists partially screened: 2026-12-14 CleanBench 2612.17791, DASC-SQL 2612.17377, Proof-Carrying Claims 2612.18116, Keep the Receipts 2612.18963, 2026-12-11 Merge Without Measure 2612.15556. Individual verification pending. Sources https://arxiv.org/list/cs.DB/recent and https://arxiv.org/list/cs.CL/recent. New cs.AI/cs.SE lists not separately screened today.


## ARXIV-2026-12-18

run_id: ARXIV-2026-12-18-RECOVERY-1215

Start HEAD 16ad57b9d99f57544f063e7efead04a34bc02234. Prior five 12/04 IDs all present in three ledgers; prior 12/15 candidate five absent from index, verified first, then four additional 12/17 papers selected. Prior announcement dates from previous official list observation, not independently reconfirmed today; current four announcement dates checked in official lists. Earlier v1 dates on some December IDs transcribed as shown, not inferred from ID. All nine abstract/v1 checked, selected HTML sections checked for code URLs; no full-text audit or local reproduction. Sources https://arxiv.org/list/cs.AI/new, https://arxiv.org/list/cs.SE/new, https://arxiv.org/list/cs.DB/new, https://arxiv.org/list/cs.CL/new (17 Dec listings partially screened; 15–16 Dec not exhaustively reviewed). Five linked repositories' READMEs fetched; original LICENSE retrieved for four; no NOTICE retrieved, absence not established; dependency licenses and all model/data rights unverified. No code reused. Windows GTX1050Ti/16GB CPU-first synthetic MVP estimates for top five based on small schemas, rules and test fixtures (38–76h total); actual integration and independent audit excluded. Catalog mappings provisional; no latest product source or final design audit.

### Proof-Carrying Claims: Claim-Level Verification for LLM Data Statements
- https://arxiv.org/abs/2612.18116 — discovered 2026-12-15; announced 2026-12-14 (prior list observation); first submission 2026-12-11; v2 2026-12-16 UTC.
- Author evidence / limits: Four models on 1000 questions produced mechanically acceptable claims on 87–95% of first attempts. On 315 false statements with correct numbers, PCC accepted zero; numeric-only verification accepted 79%. Guarantees conditional on five assumptions, declared vocabulary and selected records; no guarantee for source selection or free text.
- Proposed application / code evidence: DATA2WEB/DBVORA/HAE: deterministic record-bound claim frames, unit/entity/date/direction checks and refusal on missing evidence; 8–16h; fixtures with correct numbers but wrong entities or comparison. Code URL unverified.

### Think harder, not hotter? Temperature and reasoning effort in LLM unit test generation
- https://arxiv.org/abs/2612.25263 — discovered 2026-12-18; announced 2026-12-17 (official cs.SE new list); first submission 2026-12-14 UTC.
- Author evidence / limits: 41730 generations, 107 single-function Python bugs, six models. Highest effort vs no reasoning improved strict bug detection 1.8–4.2x, green detection 1.2–1.4x; lowest effort beat extra nonreasoning samples in 17/20 equal-token strict comparisons. Vendor effort settings differ; fixed-code prompts, not general agent performance.
- Proposed application / code evidence: HAE/FFAX/REQ Evidence Auditor: compare known-bug regression checks and equal-budget sample strategies; 6–12h; independent hidden fixtures, no paid calls, local 4B performance unknown. Code https://github.com/simonleunig/llm-test-generation-temperature-reasoning; README read, LICENSE/NOTICE/requirements fetch produced no file result, rights unverified.

### Keep the Receipts: A Justification Ledger Helps Open LLMs Approach Frontier Performance on Dialogue Revision
- https://arxiv.org/abs/2612.18963 — discovered 2026-12-15; announced 2026-12-14 (prior list observation); first submission 2026-12-11 UTC.
- Author evidence / limits: 1065 revision scenarios. Baseline frontier models identify new values in 74–81% but correct complete states only 9–11%. Ledger extractor emits 4–52x fewer output tokens in restate/revert; near-frontier result requires oracle dependency slots; inferred links yield JGA 0.33–0.71. Only two open models significantly beat own tuned baseline on single revisions.
- Proposed application / code evidence: MLA/EAI/HAE: SQLite declared dependencies, retract/restore and preserve unrelated fields; 8–16h; wrong inferred links, cycles, rollback and deletion tests. Authors promise release; actual code URL unverified.

### CleanBench: A Real-World Benchmark for Unsupervised Data Cleaning
- https://arxiv.org/abs/2612.17791 — discovered 2026-12-15; announced 2026-12-14 (prior list observation); first submission 2026-12-11 UTC.
- Author evidence / limits: 1000 real tables, 1409 human-labeled erroneous cells among 364804 cells; README reports errors in 168 tables and 842 ambiguous cells. Benchmark, not universal repair accuracy; labeling uses model candidates and human verification.
- Proposed application / code evidence: DATA2WEB/PREP/DBVORA: read-only anomaly report, repair preview and abstention on ambiguous values; 8–16h; clean-table false-positive and injected known-error tests. https://github.com/kckevinchen/cleanbenchfull README and MIT LICENSE original read; requirements manifest read, dependency licenses unverified; NOTICE not retrieved; third-party table rights separate.

### Merge Without Measure: Entity Resolution and Deduplication in Six Agent-Memory Systems
- https://arxiv.org/abs/2612.15556 — discovered 2026-12-15; announced 2026-12-11 (prior list observation); first submission 2026-09-02 (as official v1 metadata displays) UTC.
- Author evidence / limits: Six pinned systems, 15/16 applicable accountability criteria negative and one partial. Benchmark grader experiment aggregate 78.2% vs 80.8%, p=0.83; opposite outcomes across current-value and lookback strata. No reviewed memory system executed; source review not runtime benchmark.
- Proposed application / code evidence: MLA/EAI: reversible merge journal with explicit false-link budget; 8–16h; same-name/different-entity fixtures, history and restore tests. https://github.com/mnemoverse/merge-accountability README and Apache-2.0 LICENSE original read, NOTICE/requirements not retrieved; third-party excerpts not automatically relicensed.

### DASC-SQL: Difficulty-aware and Structure-controllable Approach for Efficient Text-to-SQL Data Synthesis
- https://arxiv.org/abs/2612.17377 — discovered 2026-12-15; announced 2026-12-14 (prior list observation); first submission 2026-09-14 (as official v1 metadata displays) UTC.
- Author evidence / limits: 3169 synthetic examples, eight AST complexity dimensions, seven benchmarks, one-GPU QLoRA. Authors report equal-data improvement; exact accuracy not checked; single GPU does not mean 4GB VRAM.
- Proposed application / code evidence: DBVORA/HAE: AST-stratified read-only SQL fixtures and execution-equivalence checks; no fine-tuning or production SQL, code URL unverified.

### TRIDENT: Post-Selection Evidence Accountability for Token-Efficient RAG
- https://arxiv.org/abs/2612.25259 — discovered 2026-12-18; announced 2026-12-17 (official cs.CL new list); first submission 2026-11-05 (as official v1 metadata displays) UTC.
- Author evidence / limits: Three multi-hop QA benchmarks; contract-specific familywise error control and token-budgeted evidence selection; abstract has no universal savings percentage. Calibration depends on deployed retrieval policy.
- Proposed application / code evidence: MLA/EAI/HAE: fixed evidence selection budget, abstain on unsupported facets; https://github.com/tomzhang97/trident README and Apache-2.0 LICENSE original read; NOTICE/requirements not retrieved; dependency/model/data licenses unverified.

### RSIGraph: A Recursively Self-Improving Planner for Scalable Graph Reasoning
- https://arxiv.org/abs/2612.25152 — discovered 2026-12-18; announced 2026-12-17 (official cs.AI new list); first submission 2026-10-09 (as official v1 metadata displays) UTC.
- Author evidence / limits: Task-specific graph partitioning with specialized agents and aggregation; authors report improvements especially on larger graphs, exact numbers not checked; graph tasks are not software development DAGs.
- Proposed application / code evidence: HAE/CPAA: compare dependency-preserving deterministic partitioning against baseline; no claims of parallel workers or speed gains. Code URL unverified.

### Text Editing with Character IDs: Collaboration Made Simple
- https://arxiv.org/abs/2612.25200 — discovered 2026-12-18; announced 2026-12-17 (official cs.DB new list); first submission 2026-10-14 (as official v1 metadata displays) UTC.
- Author evidence / limits: Immutable character identifiers and reconciliation. HTML evaluation trace 182315 inserts and 77463 deletes; single-user replay, not concurrency performance.
- Proposed application / code evidence: FFAX/REA_WEB: optional stable annotation/diff anchors, compare with existing offset-based method; https://github.com/mweidner037/articulated README and MIT LICENSE original read; package.json read, dependency licenses unverified; NOTICE not retrieved.

### Product review
- ARXIV-IDEA-REQ-QA-01 / SVC-07 EXTENSION: 2612.25263, 2612.18116; outsourced software clients and small teams; standalone hidden regression suite and claim-to-evidence matrix; KRW 100k–300k / 2–5 days / medium-high; measure real defect detection, not coverage alone.
- ARXIV-IDEA-SQL-MEM-01 / SVC-08 and SVC-01/02 adjacent EXTENSION: 2612.17791, 2612.17377, 2612.18116; DB operators and spreadsheet users; standalone read-only anomaly report, repair preview and SQL fixture pack; KRW 100k–300k / 2–5 days / medium-high; abstain on ambiguity and preserve originals.
- ARXIV-RD-TREEMEM-01 / SVC-11,13 adjacent internal research: 2612.18963, 2612.15556, 2612.25259; automation operators; hypothetical standalone dependency/merge rollback and evidence fixture report; KRW 80k–250k / 2–5 days / medium-high; no new SKU. 2612.25152 and 2612.25200 remain research references for planning and UI anchors.
- Compared all 19 ranked service IDs and packages in data/kmong_service_catalog_20261113.json, blob 93da57450d009039591fdd656fdf2477ab650384. Existing customer problems retained; zero new candidate IDs/SKUs. This dated catalog is not current listing evidence. Product source and final designs not independently audited; no implementation/registration. Estimates unmeasured. Customer-authorized local inputs only, no secrets, reversible changes, independent acceptance, commercial code/NOTICE/dependency/model/data rights required. NOT_BUILT / RELEASE HOLD.


## ARXIV-2026-12-22

run_id: ARXIV-2026-12-22-1130-KST

Start HEAD 4a1a013a323a267fba80bccebdc330b2f19609ba. README and AUTOMATION_RUNBOOK read. Existing 58 unique indexed IDs and prior 12/04 five recovered IDs confirmed in research/index; previous 12/18 report has no explicit pending candidate IDs. Ten previously unindexed papers (nine first announcements, one revised older paper) selected from official 12/21 cs.AI/cs.SE/cs.CL/new, cs.DB/new and cs.DB/recent 12/18; cs.SE/recent also opened. Sources https://arxiv.org/list/cs.AI/new https://arxiv.org/list/cs.SE/new https://arxiv.org/list/cs.CL/new https://arxiv.org/list/cs.DB/recent . Lists partially screened, not exhaustive 12/15–21. Dates are arXiv list announcement vs UTC v1. Abstract/v1 evidence and selected HTML/repository sections, not full audit or local reproduction. Ranking based on local implementability, scope/security, completion cost and product relevance. MVP estimates for top five total 44–88h, CPU-first synthetic Python/SQLite/fixture design, not measured; actual integration and independent verification excluded. No new product code or external model calls. Catalog-based product mapping, not fresh product implementation audit.

### NVIDIA-Labs Open Computer Agent (NOCA): Secure, Scalable Computer Use
- https://arxiv.org/abs/2612.29645 — announced 2026-12-21; v1 2026-12-17 UTC; first ledger discovery 2026-12-22.
- Evidence/limits: Author report: 90.8% mean partial score on 360 OSWorld 1.0 tasks; 83.0% partial and 44.4% full success on 108 OSWorld 2.1 tasks. Different suites and metrics; not proof of security or local performance. Separate model proposals from host authorization, observation-bound actions and reconciliation.
- Proposed application: HAE/LA approval-execution, SOVIA retrospective audit, EAI: 12–24h synthetic state machine with fake GUI controller, stale observation, duplicate effect and unknown-outcome tests. Full OpenShell/container architecture incompatible with current no-VM/WSL/Docker constraint; do not install.
- Code/rights: https://github.com/NVIDIA/NOCA — rendered README, root Apache-2.0 LICENSE original and NOTICE read, third-party notice selected section read; complete dependency/model/data rights not verified.

### Dependencies Discovered During Work: Evidence from Public Jira Histories and a Replay of Declared, Readiness-Aware Development Paths
- https://arxiv.org/abs/2612.29455 — announced 2026-12-21; v1 2026-12-16 UTC; first ledger discovery 2026-12-22.
- Evidence/limits: 16 repositories, 2.7M tickets, 71,292 links; discovered prerequisites associated with 78.5% of recorded blocked time. Replay of 150 graphs: readiness gate removes 25% of blocked work, early dependency declaration 44%; ranking 45% and estimated 5.5% lower mean lead time, but interval includes zero and gain disappears with past-only effort estimates. Observational/replay not causal proof for SWU.
- Proposed application: CPAA/HAE: 8–16h dependency discovery log, DAG updates and historical replay; distinguish approval-blocked tasks, detect cycles and compare actual blocked hours with baseline.
- Code/rights: Aggregate results DOI linked in abstract; author code URL, README/LICENSE/NOTICE/dependencies unverified.

### IMPRINT: Rethinking Retrieval for Long-Term Conversational Agent Memory
- https://arxiv.org/abs/2612.30095 — announced 2026-12-21; v1 2026-12-18 UTC; first ledger discovery 2026-12-22.
- Evidence/limits: Rare-token weighted inverted index and online consolidation; no LLM indexing calls or GPU at query. LoCoMo (27 sessions), LongMemEval (500 sessions): up to +15.8 Recall@3 and +3.9 QA-F1 versus best prior memory system; benchmark-specific, not universal accuracy improvement.
- Proposed application: MLA/EAI and SVC-06 local evidence retrieval: 6–12h SQLite FTS5/exact identifiers plus IDF scoring; evaluate rare ID, Korean aliases, semantic paraphrases, ACL and revoked memories; hybrid fallback only if validated.
- Code/rights: Author code URL unverified after HTML link check; README/LICENSE/NOTICE/dependencies unverified.

### AI-Powered Text-to-SQL System for Large Databases
- https://arxiv.org/abs/2612.28376 — announced 2026-12-18; v1 2026-12-17 UTC; first ledger discovery 2026-12-22.
- Evidence/limits: 68 tables, 1,078 columns, 50 held-out questions; trained Qwen2.5-3B achieves 92% table selection and 98% business-rule compliance. Training used credits with reported USD 1–2 cost, not guaranteed free, not execution accuracy and not generalizable to arbitrary schemas.
- Proposed application: DBVORA read-only schema diagnosis and DATA2WEB: 10–20h CPU-first hybrid schema retrieval, typed intent and deterministic SELECT compiler; no training, real DB or grants; reject ambiguous queries, writes, injection and missing tenant filter.
- Code/rights: Code URL, README/LICENSE/NOTICE/dependencies unverified.

### Zero2Repo: A Benchmark for Real-World Vibe Coding
- https://arxiv.org/abs/2609.38269 — announced 2026-12-21 (replacement/v4); v1 2026-09-29 UTC; first ledger discovery 2026-12-22.
- Evidence/limits: v4 revised 12-18 and listed as replacement 12-21. 43 tasks, 9 languages, 9,680 tests, 1,032 runs; best pass@1 35.7%, 24 tasks unsolved. Explicit requirement omissions common. README separately displays expanded 64-task/1,728-attempt benchmark, best 30.2%; different dataset, do not mix. Not a new first publication.
- Proposed application: SVC-07/FFAX/REA_APP/REA_WEB/HAE P2: 8–16h independent hidden acceptance on small approved synthetic projects; no post-submission repair in evaluation; verify every REQ, clean offline fixture. No containers or paid model calls.
- Code/rights: https://github.com/Gradient-Data/Zero2Repo — rendered README and Apache-2.0 metadata checked, original LICENSE access failed, NOTICE/dependencies/third-party tasks/trajectory rights unverified; full harness requires containers/credentials.

### Canaries in the Harness: Investigating Instruction Compliance in Coding Agents
- https://arxiv.org/abs/2612.30697 — announced 2026-12-21; v1 2026-12-18 UTC; first ledger discovery 2026-12-22.
- Evidence/limits: 311 completed GPT-4.1 mini runs, 42 tasks; omitted commit 85% with canary failure vs 39% otherwise; little separation on three judgment rules. Signal for triage, not independent audit.
- Proposed application: HAE/SOVIA/SVC-07: deterministic rule checks and escalate judgment rules; no hidden instructions in customer repos without approval.
- Code/rights: Author code URL unverified after HTML link check; README/LICENSE/NOTICE/dependencies unverified.

### Newer Models, Same Mistakes: Measuring Package Hallucination Across Successive Language Model Releases
- https://arxiv.org/abs/2612.29676 — announced 2026-12-21; v1 2026-12-17 UTC; first ledger discovery 2026-12-22.
- Evidence/limits: 25 releases across six model families, nine prior studies; new releases not consistently safer; 241 names later registered on PyPI, not proof that registrations were malicious. Use provenance and approved registry before installation.
- Proposed application: FFAX/REA_APP/HAE: verify dependency identity/version against approved manifest, never auto-install unknown package; read-only report.
- Code/rights: Author code URL unverified after HTML link check; README/LICENSE/NOTICE/dependencies unverified.

### Differential Conformance Testing for Semantic Layer Resolution Across Data Catalogs (lookml-conformance)
- https://arxiv.org/abs/2612.29548 — announced 2026-12-21; v1 2026-12-17 UTC; first ledger discovery 2026-12-22.
- Evidence/limits: 22 selected public LookML repositories; 41 multi-file cases across 8 categories; four tools pass 19–78% of applicable cases. LookML-specific benchmark, not general DB accuracy.
- Proposed application: DBVORA/DATA2WEB/PREP: compare cross-file schema/lineage to reference, detect successful ingestion with incorrect mappings; synthetic fixtures only.
- Code/rights: https://github.com/looker-open-source/lookml-conformance — rendered README and original Apache-2.0 LICENSE checked; NOTICE/dependency/model/data rights unverified.

### Inspectable Control for Structure-Preserving Software Regeneration
- https://arxiv.org/abs/2612.30947 — announced 2026-12-21; v1 2026-12-18 UTC; first ledger discovery 2026-12-22.
- Evidence/limits: 2,000 preprocessed 64-token Python functions: top-level code locking raises parse rate 45.3% to 59.1%; parseability is not semantic correctness; learned VQ-VAE not reproduced.
- Proposed application: FFAX/REA_APP: independently implement AST scope/invariant check rather than train latent model; preserve behavior outside scope.
- Code/rights: Code URL, README/LICENSE/NOTICE/dependencies unverified.

### TriAD: A Tri-Mode Autoregressive-Diffusion Language Model
- https://arxiv.org/abs/2612.29567 — announced 2026-12-21; v1 2026-12-17 UTC; first ledger discovery 2026-12-22.
- Evidence/limits: Qwen3-8B, seven decoding benchmarks, one H200 batch size 1: 5.47x mean decode-phase speedup vs greedy AR. Not end-to-end or GTX1050Ti result.
- Proposed application: MLA/EAI: research watch only; no training or installation; compare total latency and memory if compatible release becomes available.
- Code/rights: https://github.com/GATECH-EIC/TriAD — README says Coming soon; no LICENSE shown at root, original LICENSE/NOTICE/dependencies/model/data rights unverified.

### Product review
- ARXIV-IDEA-REQ-QA-01 / SVC-07 EXTENSION: 2609.38269, 2612.30697, 2612.29676, 2612.30947; outsourced software clients and small teams; standalone hidden acceptance matrix, package provenance and scope report; KRW 120k–350k / 2–5 days / medium-high; independent acceptance and manifest checks, no code modification.
- ARXIV-IDEA-SQL-MEM-01 / SVC-08 and SVC-01/02 adjacent EXTENSION: 2612.28376, 2612.29548; DB operators; standalone read-only SQL intent/rule and lineage fixture report; KRW 100k–300k / 2–5 days / medium-high; deterministic compiler and reference comparisons, no real database without approval.
- ARXIV-RD-HARNESS-01 / SVC-12 and 13 adjacent internal research: 2612.29645, 2612.29455, 2612.30095; automation operators; hypothetical standalone action approval/recovery and memory retrieval QA report; KRW 100k–300k / 3–6 days / medium-high; external acceptance, rare identifier recall; SVC-06/11 overlap also noted. Not a new listing.
- All 19 ranked service IDs/packages and existing product ledger compared against dated catalog data/kmong_service_catalog_20261113.json blob 93da57450d009039591fdd656fdf2477ab650384. No new customer problem IDs or SKU. Prices/lead times estimates only, no market validation. Local authorized/synthetic inputs, originals unchanged, no secrets, separate commercial code/NOTICE/dependency/model/data rights review, explicit acceptance. No implementation, launch, registration. NOT_BUILT / RELEASE HOLD.
