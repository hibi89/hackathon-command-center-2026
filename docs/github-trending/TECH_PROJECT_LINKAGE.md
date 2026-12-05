# 기술 → 기존 프로젝트 연계 누적 원장

> 정본: `github-trending-daily` · `docs/github-trending/TECH_PROJECT_LINKAGE.md`
> 이 원장은 **조사 시점의 제안**을 보존한다. 프로젝트 실제 도입, 기능 구현, Windows 실기기 PASS, 상업 사용권 확보를 뜻하지 않는다.
> 매일 보고의 **모든 유의미한** 연계 행을 날짜별로 누적한다. 동일 `날짜 + 기술 원본 URL + 적용 프로젝트 + 활용 기능`의 중복 행은 만들지 않으며, 변경된 근거는 기존 행을 삭제하지 않고 날짜와 상태를 붙여 추가한다.
> 기본 필드: 조사일 · 적용 프로젝트 · 기술/원본 URL · 활용 기능 · 비교/도입 판단 · 검증 상태. 기술/제품 설명과 라이선스·비용은 독립 검증을 구분한다.
> 상품화 관련 검토는 [PRODUCT_IDEAS.md](PRODUCT_IDEAS.md), 원본 저장소 조사 이력은 [RESEARCH_HISTORY_INDEX.md](RESEARCH_HISTORY_INDEX.md), 날짜별 전체 조사는 [2026-12 DAILY](2026-12/DAILY.md)를 따른다.

## 2026-12-04 — 대화 일간 보고의 프로젝트 연계표 보존

출처: 2026-12-04 일간 조사 보고(대화 기록에서 이관). 아래 연계는 기능 기반 제안이며 최신 각 프로젝트 HEAD 비교·종속 라이선스·Windows 설치·실제 도입은 **NOT_RUN**. 12/04 대화 보고의 모든 10개 행을 보존한다.

| 적용 프로젝트 | 참고 기술·원본 URL | 활용 기능(제안) | 도입·비교 판단 | 검증 상태 |
|---|---|---|---|---|
| HAE·LA | [superpowers](https://github.com/obra/superpowers), [CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 자연어 작업 실행 및 개발 절차 | 연구/비교 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| SOVIA | [Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | 승인된 보안 검사 절차 보완 | 연구 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| DBVORA | [diagram-design](https://github.com/cathrynlavery/diagram-design) | DB 구조·관계 시각화 | 연구 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| REA_WEB·FFAX | [stitch-skills](https://github.com/google-labs-code/stitch-skills) | UI 설계·레퍼런스 재현 보완 | 연구 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| KIC | [diagram-design](https://github.com/cathrynlavery/diagram-design) | 기술 근거 시각화 | 연구 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| PayPal | [opensre](https://github.com/Tracer-Cloud/opensre) | 서비스·CI/CD 안정성 분석 | 연구 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| UGREEN | [AFFiNE](https://github.com/toeverything/AFFiNE) | 로컬 문서·지식 관리 | 연구 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| candle_scraper | [firecrawl](https://github.com/firecrawl/firecrawl) | 허가된 웹 데이터 수집 | 권리 확인 후 검토 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| MLA·EAI | [openvino](https://github.com/openvinotoolkit/openvino) | 경량 추론 가능성 검토 | 성능 비교 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| IAE_dev | [CLI-Anything](https://github.com/HKUDS/CLI-Anything) | 도구 실행 통합 | 연구 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |

## 2026-12-05 — 대화 일간 보고의 프로젝트 연계표 보존

출처: 2026-12-05 일간 조사 보고(대화 기록에서 이관). Waza·GroundGraph·DevWorkflow **GitHub 저장소 메타데이터 존재 확인**(2026-12-05 KST), 세 프로젝트 모두 README/LICENSE 원문·종속성·실행/도입은 이번 보완에서 **NOT_RUN**. 다른 기술은 보고 원문 기반이며 이번 보완에서 개별 원본 재검증하지 않았다. 기존 연계표 11개 행과 상세 분석 추가 1개 행을 보존한다.

| 적용 프로젝트 | 참고 기술·원본 URL | 활용 기능(제안) | 도입·비교 판단 | 검증 상태 |
|---|---|---|---|---|
| 해총 | [Waza](https://github.com/microsoft/waza), [DevWorkflow](https://github.com/programinglive/dev-workflow) | SWU 수용조건·개발/검증 증거·체크포인트 관리 | 10개 합성 시나리오 비교시험 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| HAE·LA | [Waza](https://github.com/microsoft/waza), [openworker](https://github.com/andrewyng/openworker) | 에이전트 실행 결과 평가; openworker 세부 기능은 미확인 | 비교시험/조사 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| SOVIA | [Infisical](https://github.com/Infisical/infisical) | 비밀정보·API 키 보호 체계 연구 | 연구 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| DBVORA | [GroundGraph](https://github.com/kyanosq/groundgraph) | 데이터/코드 관계를 근거 있는 그래프로 시각화 | 합성 관계 정확도 비교 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| REA_WEB·FFAX | [openui](https://github.com/thesysdev/openui), [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | UI 생성 보완 및 실브라우저 오류 검사 | 연구 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| KIC | [GroundGraph](https://github.com/kyanosq/groundgraph) | 기술 주장·근거 관계 연결 | 연구 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| PayPal | [Waza](https://github.com/microsoft/waza), [Infisical](https://github.com/Infisical/infisical) | 테스트 증거·민감정보 관리 체계 | 연구 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| UGREEN | [DevWorkflow](https://github.com/programinglive/dev-workflow) | 작업 계약·절차 및 체크포인트 관리 | 기존 체계 대체 없이 부분 비교 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| candle_scraper | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 허가된 수집 및 브라우저 동작 검사 | 접근권한 확인 후 검토 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| MLA·EAI | [CodeGraph](https://github.com/codegraph-ai/CodeGraph), [Waza](https://github.com/microsoft/waza) | 코드 탐색·AI 기능 회귀평가 | 합성 검증 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| IAE_dev | [Adaptive AI Orchestrator](https://github.com/1Dhiraj/adaptive-ai-orchestrator) | 로컬 에이전트 실행·작업 자동화 구조 연구 | 연구 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |
| REQ Evidence Auditor | [GroundGraph](https://github.com/kyanosq/groundgraph) | REQ→코드→테스트 근거 관계 및 누락 탐지 (12/05 상세분석 항목) | 합성 요구사항 20개 비교 후보 | NOT_RUN (제품별 최신 코드/실행/상업권 독립검증) |

## 다음 일간 실행부터 필수 기록

1. 해당 날짜의 `DAILY-YYYY-MM-DD` 보고에서 발견한 기술별로 적용 프로젝트와 구체적 활용 기능을 **보고서와 이 원장에 모두** 기록한다. 신규 후보가 없으면 `NO_CHANGE`로 표기한다.
2. 공식 Trending 순위/스타·소스 내용 검증과 **기술→프로젝트 활용 제안**을 혼동하지 않는다. 실제 코드 비교·LICENSE 원문·설치·상품 판매가 실행되지 않았으면 `NOT_RUN`으로 명시한다.
3. 다른 날짜에 동일 기술을 재평가해도 신규 증거나 활용 제안이 달라질 때만 해당 날짜에 추가하고, 이전 기록·출처 링크는 보존한다.
4. `PRODUCT_IDEAS.md`의 SKU/상품화 기록과 연계표를 분리해, 연구 후보를 임의 신규 크몽 상품/도입 확정으로 표시하지 않는다.
5. 최신 브랜치 HEAD·blob SHA 확인 → 중복 검사 → 필요한 행만 추가 → GitHub commit SHA 및 **원격 readback** 확인. 실패한 파일은 `GITHUB_SYNC_PENDING`으로 보고한다.
