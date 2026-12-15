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
