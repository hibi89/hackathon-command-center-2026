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
