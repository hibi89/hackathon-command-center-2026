# GitHub Trending → 크몽·프리랜서 상품화 후보 누적표

> 아이디어와 예상 가격·기간은 **제안/추정**이며 고객 수요·실판매·실구현 검증이 아니다. 기존 상품과 중복 시 독립 신제품을 무단 생성하지 않는다.

| 후보 | 오픈소스/참고 기술 | 고객 납품물 | 초기 예상 가격(원) | MVP 목표 | 필수 검증 |
|---|---|---|---|---|---|
| 웹사이트 품질 점검 | agent-browser, modern-web-guidance | 브라우저 시나리오·스크린샷·HTML 보고 | 70,000~200,000 | 2~8시간 | 브라우저, 테스트 권한, 재배포 권리 |
| 허가된 웹 데이터 수집 | Scrapling | Windows 실행, CSV/XLSX, 중복 제거·로그 | 70,000~350,000 | 2~4시간 | 대상 사이트 약관·권리·변경 대응 |
| 코드 품질·보안 점검 | Ruff, security-audit-skill, Codex Security(연구) | 정적 분석·근거·검증 상태·보고서 | 50,000~250,000 | 2~5시간 | 오탐, AI 비용, 라이선스, 코드 외부 전송 |
| CSV/Excel 로컬 분석 | Sure(아이디어 참고), auto-ontology(연구) | 오프라인 정제·차트·보고 | 60,000~400,000 | 3~8시간 | CSV 호환성, 금융 데이터 권리, AGPL 코드 비포함 여부 |
| AI 개발환경·스킬 검증 | agent-skills, improve(연구) | 스킬·검수 계획·테스트 실행 설정 | 50,000~250,000 | 2~6시간 | 에이전트 호환, 모델 비용, 코드 비밀 |
| 로컬 음성 녹취·자막 | Handy | 녹취·SRT·한국어 UI | 50,000~250,000 | 2~4시간 | 모델·배포 라이선스, 한국어 정확도 |
| 스마트홈 자동화 | ha-mcp | 기기 연동·자동화 규칙·백업 | 100,000~600,000 | 4~8시간 | 실제 장비·권한·보안 |
| 코드/SQL 구조 분석 | Graphify | 의존성 그래프·HTML 보고 | 100,000~500,000 | 3~6시간 | 언어 지원·의존성 라이선스·성능 |

## 기존 프로젝트 접목 후보(최신 코드 미검증)
- HAE: agent-browser/agent-desktop 승인형 실행, agent-skills 검증, Graphify 구조 이해.
- SOVIA: security-audit-skill/Codex Security 감사 근거, Graphify 관계 분석.
- DBVORA: auto-ontology/Graphify SQL·스키마 탐색.
- REA_WEB: Scrapling(허가된 웹 관찰), modern-web-guidance(품질). **원래 웹사이트 분석·재구축 제품과 DATA2WEB 분리 유지**.
- KIC: daily_stock_analysis, auto-ontology 재무 데이터 관계 분석 참고.
- PayPal WORKNOVA: agent-browser Sandbox UI 회귀 테스트.
- UGREEN FlowPilot: Agent Skills 절차 표준화.
- candle_scraper: LZ4 저장 최적화, Kronos·daily_stock_analysis 분석 연구.

## 상품화 게이트
라이선스 및 전이 의무 확인 → 로컬 무료 운영·모델/API 비용 확인 → 원본·보안·데이터 권리 확인 → MVP → 실제 Windows 설치·오류 복구·회귀 테스트 → 고객 설명서·판매 정책 → 등록 승인. MVP 2~4시간과 상품화 1~2일은 목표이지 보장 아님.

## 통합 상품 원장 및 과거 조사 목록
- **30개 수익화 후보의 상세 정보(각각 고객·납품물·가격/시간 추정·라이선스/제약·연계·보고일)**: [MONETIZATION_IDEAS_MASTER.md](MONETIZATION_IDEAS_MASTER.md)
- **69개 원본 저장소 이력(과거 언급일·URL·미재검증 표기)**: [RESEARCH_HISTORY_INDEX.md](RESEARCH_HISTORY_INDEX.md)
- 향후 신규 후보는 **이 브랜치의 본 PRODUCT_IDEAS.md에 조사일·증거·가설·검증 상태를 날짜별 누적**. 월간 예약이 두 브랜치의 후보를 중앙 마스터로 통합한다.


## 2026-11-13 발견·재검토 (중복 후보는 기존 항목 유지)
- **웹사이트 품질 점검** (기존 후보 보강): 원본 https://github.com/GoogleChrome/modern-web-guidance-src ; 발견일 2026-11-13(이번 색인 확인); 타깃 웹 제작사/쇼핑몰; 납품물 URL 품질 리포트·증거·수정 우선순위; 70,000~200,000원 / 1~2일 추정; 라이선스 미확인·원본 코드 재배포 보류; 차별화 모바일·접근성 재현 증거; 검증: 사이트 허가, README/LICENSE, 브라우저 회귀.
- **AI 개발환경·스킬 검수** (기존 후보 보강): 원본 https://github.com/addyosmani/agent-skills ; 발견일 2026-11-13 재확인; 타깃 개인 개발자; 납품 스킬·검수 체크리스트; 50,000~250,000원 / 1~3일 추정; 라이선스 미확인·원본 스킬 재배포 보류; 차별화 비용·권한·테스트 게이트; 검증: 모델별 호환·비밀 유출·LICENSE.
- **코드 품질·보안 점검** (기존 후보 보강): 원본 https://github.com/openai/codex-security ; 발견일 2026-11-13 재확인; 타깃 소형 SaaS; 납품 근거 기반 취약점 감사; 100,000~300,000원 / 2~4일 추정; 라이선스·상용 이용 조건 미확인, 번들 금지; 차별화 재현 가능한 오탐 분류; 검증: 고객 승인, 민감 코드 외부 전송, README/LICENSE/최근 릴리스.


## 2026-11-14 발견·재검토 (기존 후보 중복 등록 금지)
- **웹사이트 품질 점검** (기존 후보 보강): 원본 https://github.com/GoogleChrome/modern-web-guidance-src 및 https://github.com/ChromeDevTools/chrome-devtools-mcp ; 발견일 2026-11-14 재확인; 타깃 웹 제작사/쇼핑몰; 납품 브라우저 증거·품질 보고서; 70,000~200,000원 / 1~2일 추정; 라이선스 미확인·코드 재배포 금지; 차별화 모바일/접근성·재현 절차; 검증 README/LICENSE, 고객 허가, 회귀 테스트.
- **코드 품질·보안 점검** (기존 후보 보강): 원본 https://github.com/alibaba/open-code-review 및 https://github.com/openai/codex-security ; 발견일 2026-11-14 재확인; 타깃 소형 SaaS; 납품 정적 규칙·오탐 구분 감사; 100,000~350,000원 / 2~4일 추정; 라이선스·API 비용 미확인, 번들 보류; 차별화 증거 기반 위험도; 검증 고객 코드 처리 승인, README/LICENSE, 최근 릴리스, 외부 전송.
- **서버·NAS 가동률 모니터링 설치** (신규 여부는 기존 원장 확인 필요): 원본 https://github.com/louislam/uptime-kuma ; 발견일 2026-11-14; 타깃 소형 사업장/NAS 사용자; 납품 로컬 모니터링·알림 설정·운영서; 120,000~350,000원 / 1~3일 추정; 라이선스·의존성 상용 조건 미확인, 재배포 보류; 차별화 장애 복구 테스트; 검증 보안 설정, 알림 실동작, Windows/NAS 설치.


## 2026-11-15 검증 보강 (기존 후보 갱신 기록; 신규 후보 중복 생성 없음)
- **웹사이트 품질 점검** — 원본 https://github.com/GoogleChrome/modern-web-guidance-src (2026-11-13 최초 관찰, 2026-11-15 검증), https://github.com/ChromeDevTools/chrome-devtools-mcp (2026-11-14 관찰). 타깃 웹 제작사/쇼핑몰; 납품 브라우저 증거·품질 보고서; 가격 70,000~200,000원/기간 1~2일 추정. 차별화 모바일/접근성 재현. 전자 README 확인, API 라이선스 메타데이터 Apache-2.0, 최근 커밋 2026-11-14 확인, latest release 미확인; 후자 라이선스 미확인. 상업 이용 전 LICENSE 원문·의존성·고객 허가 검증.
- **코드 품질·보안 점검** — 원본 https://github.com/alibaba/open-code-review (2026-11-14 관찰, 2026-11-15 검증), https://github.com/openai/codex-security (2026-11-13 관찰). 타깃 소형 SaaS; 납품 코드 위치·오탐 구분 감사; 가격 100,000~350,000원/기간 2~4일 추정. 차별화 재현 증거. 전자 README 확인, API 라이선스 메타데이터 Apache-2.0, 릴리스 v1.13.9 확인; 후자 미검증. 모델 약관·고객 코드 외부 전송·LICENSE 원문 필수 검증.
- **서버·NAS 가동률 모니터링 설치** — 원본 https://github.com/louislam/uptime-kuma (2026-11-14 관찰, 2026-11-15 검증). 타깃 NAS 사용자/소형 사업장; 납품 대시보드·알림·운영서; 가격 120,000~350,000원/기간 1~3일 추정. 차별화 장애 복구 테스트. README 확인, API 라이선스 메타데이터 MIT, 릴리스 2.5.11 확인. LICENSE 원문·의존성·설치 보안·실제 알림 검증 필요.


## 2026-11-16 상품화 검증 업데이트 (기존 후보 3건 갱신, 신규 중복 후보 0)
- **웹사이트 품질·브라우저 감사 (기존 후보)** — 원본 [GoogleChrome/modern-web-guidance-src](https://github.com/GoogleChrome/modern-web-guidance-src) (최초 2026-11-12 기록) + [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) (2026-11-14 관찰). 고객: 쇼핑몰·웹 제작사. 납품: URL별 실브라우저 오류/접근성/성능 증거 및 우선순위 PDF. **7만~20만원 / 1~2일 / 중 (추정)**. 두 원본 모두 2026-11-16 GitHub API LICENSE SPDX **Apache-2.0**, README 파일·최근 커밋·릴리스 조회 완료(본문·종속 라이선스 미감사). 차별화: 모바일 재현/수정 전후 비교. 검증: 고객 허가·민감정보 비수집·Chrome 실증·NOTICE·상표·의존성. 기존 REA_WEB/SVC-14 확장과 중복 가능, 신규 SKU 자동 등록 금지.
- **코드 품질·보안 감사 (기존 후보)** — 원본 [alibaba/open-code-review](https://github.com/alibaba/open-code-review) (2026-11-14 관찰) + [openai/codex-security](https://github.com/openai/codex-security) (2026-11-12 기록). 고객: 소규모 SaaS·개발팀. 납품: 정적 규칙/AI 판정 구분·오탐 재검증·수정 가이드. **10만~35만원 / 2~4일 / 중상 (추정)**. 둘 다 API LICENSE SPDX **Apache-2.0**, README·최근 커밋·릴리스 조회 완료. 차별화: 위치·재현 증거. 검증: 소스 소유자 승인·외부 모델/유료 API OFF·민감정보 보호·LICENSE/NOTICE·모델 서비스 약관·취약점 공개 정책. 기존 SOVIA/코드검수/SVC-07과 중복 주의.
- **NAS·서버 가동률 감시 설치 (기존 후보)** — 원본 [louislam/uptime-kuma](https://github.com/louislam/uptime-kuma) (2026-11-14 관찰). 고객: NAS 운영자·소형 사업장. 납품: 자체 서버 모니터링·알림/복구 테스트·운영서. **12만~35만원 / 1~3일 / 중 (추정)**. API LICENSE SPDX **MIT**, README·최근 커밋·릴리스 2.5.11 조회 완료. 차별화: 로컬 운영·장애 복구 실증. 검증: 설치 권한·실 NAS/Windows·알림/백업 복구·네트워크 보안·라이선스 원문·종속물. 24/7 보장 금지, 기존 UGREEN과 다른 고객 구매 목적. 신규 서비스/등록 여부는 중앙 원장 별도 승인 필요.
- **검증 한계:** 2026-11-16 공식 GitHub Trending 실시간 순위/증가량 미확인. 위는 과거 후보의 원본 GitHub 메타데이터 재확인으로 실제 상업적 수요·재배포 권리·완성품 검증을 뜻하지 않음. 다른 AGPL-3.0/GPL-3.0 프로젝트는 해당 배포·네트워크 의무 검토 전 상용 번들 제외.


## 2026-11-17 일간 발견 — 기존 후보 중복 제거 및 독립 납품 가설 (2026-11-17 KST)

> **추정/제안**이며 상용화 승인 아님. GitHub 공식 Trending 직접 열람 불가; 공식 GitHub 검색 색인 표시 12개 순서만 확인. 오늘의 확정 TOP20 순위가 아님. 이전 30개 후보와 기존 69개 조사 이력, 기존 8개 요약 후보, 11/13~16 추가 기록 모두 보존. 새 후보와 기존 후보의 동일성은 고객 납품물 기준으로 판정한다.

| 독립 판매 후보·중복 판단 | 원본 프로젝트·발견일 | 타깃 고객·납품물 | 가격/기간 추정·난이도 | 라이선스 메타데이터 / 상업 이용 위험 | 차별화·필수 검증 |
|---|---|---|---|---|---|
| **AI 문서·스프레드시트 편집기 설치·맞춤화** (기존 CSV/Excel 로컬 분석 후보와 목적·납품물 다름, **신규 연구 후보 1**) | [dream-num/univer](https://github.com/dream-num/univer), **2026-11-17** | 중소기업 영업·운영팀 / 고객 소유 환경 문서·표 편집기·템플릿·설치·복구서 | **180,000~600,000원 / 2~5일 / 중상** | GitHub API SPDX Apache-2.0. 원문/NOTICE·상용 SDK·추가 모듈·상표·종속물 미감사. 고객 원본·유료 서비스 미사용 | 로컬 우선 업무 템플릿. 실제 브라우저 편집·저장·내보내기·백업/복구·권한·오프라인 동작/라이선스 검증 필수 |
| **에이전트 승인·진행상황 UI** (기존 AI 개발환경·스킬 검증과 다른 UI 납품, **신규 연구 후보 2**) | [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui), [backnotprop/plannotator](https://github.com/backnotprop/plannotator), **2026-11-17** | 자동화 운영팀 / 승인·거부·진행상태·감사 UI 및 합성 데모 | **150,000~500,000원 / 2~4일 / 중상** | API SPDX MIT/Apache-2.0. 원문·NOTICE·종속물·모델/API 서비스 계약 미감사 | 사람이 최종 승인하는 에이전트. 권한 분리·중복실행·감사로그·오류복구·접근성·외부 전송/모델 비용 검증 필수 |
| **AI 스킬 품질·중복 평가 서비스** (**기존 AI 개발환경·스킬 검증 후보의 고급 옵션으로 흡수, 중복 신규 상품 아님**) | [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator), **2026-11-17** | AI 에이전트 개발팀 / 합성 평가 결과·충돌 분석·수정 우선순위 보고 | **100,000~350,000원 / 1~3일 / 중** | API SPDX Apache-2.0. 원문·NOTICE·평가 데이터·모델 약관 미감사 | 합성 데이터·재현 가능한 평가. 스킬 호환·재현성·오탐·민감정보 외부 전송/유료 API 0 검증 필수 |

### 이번 날짜 기존 후보 재사용 및 권리 주의
- 기존 **웹 품질 감사**는 ChromeDevTools/chrome-devtools-mcp + GoogleChrome/modern-web-guidance-src의 SVC-14 고도화 참고. 기존 **코드 보안 감사**는 alibaba/open-code-review + elementalsouls/Claude-BugHunter의 SVC-07 고도화 참고. 신규 중복 SKU 추가 금지.
- [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills)는 REA_WEB/FFAX UI 고도화 참고; [ggml-org/ggml](https://github.com/ggml-org/ggml)는 로컬 추론 연구, [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills)는 KIC/candle_scraper 분석 체크리스트 참고.
- [Tencent/LoopForge](https://github.com/Tencent/LoopForge)는 HAE/AX Dev Factory 워크플로 연구에 적합하나 GitHub SPDX **NOASSERTION**으로 라이선스·상업 재배포 권리 미확인. 원문 검증 전 소스 통합/재배포 보류.
- 위 3개 TOP 추천 중 신규 연구 후보는 2개, 기존 후보 기능 보강 1개. 실제 크몽 판매 등록·중앙 원장 변경·구현·고객 수요 검증·배포는 **하지 않음**. 이 문서는 브랜치 내 후보 아이디어만 누적.


## 2026-11-18 일간 조사 — 신규 독립 후보 및 기존 후보 중복 방지

> **공식 11/18 Trending TOP20 순위 미확인.** 아래는 2026-11-18 GitHub 저장소 메타데이터 재조회 기반의 **연구 아이디어**이며 매출·고객 수요·구현·라이선스 원문 검증·판매 등록은 미확인. 기존 2026-11-13 후보 30개와 이후 기록은 보존한다.

| 중복 판단 / 독립 판매 후보 | 원본 프로젝트·발견일 | 타깃·납품물 | 가격·기간·난이도 (추정) | 라이선스/상업 이용 위험 | 차별화·필수 검증 |
|---|---|---|---|---|---|
| **Docker 자가호스팅 운영 환경 점검·대시보드 구축** — 기존 UGREEN/NAS 상태 감시와 Docker 운영·복구라는 별도 구매 목적 검토; **신규 연구 후보**, SKU 미등록 | [getarcaneapp/arcane](https://github.com/getarcaneapp/arcane), **2026-11-18** | 소형 서버 운영팀·개인 호스팅 / 고객 승인 환경의 Docker 상태 대시보드·보안/백업·복구서 | **120,000~400,000원 / 1~3일 / 중상** | GitHub API SPDX BSD-3-Clause. 원문·NOTICE·의존성·상표·Docker 접근 권한 미감사. 공개/상업 배포 승인 아님 | 고객 장비 소유·권한 최소화, 데이터 무손실·복구 시연. 실제 Docker 버전/접근제어·네트워크 노출·라이선스 확인 |
| **최근 30일 근거형 시장·콘텐츠 리서치** — 기존 금융·코드 분석과 다른 고객 납품물; **신규 연구 후보**, SKU 미등록 | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill), **2026-11-18** | 소상공인·마케팅팀 / 출처 URL·기간·반례·요약 PDF/CSV | **70,000~250,000원 / 1~2일 / 중** | GitHub API SPDX MIT. 원문/플랫폼 데이터 수집·API·재배포/인용권·유료 사용 미감사 | 최신 날짜/출처 검증과 무단 수집 차단. Reddit/X/YouTube/웹 약관, 비용 0, 저작권, 환각·개인정보 검증 |
| **AI 연구·보고서 작성 프로세스 품질 감사** — 기존 코드 보안감사·SOVIA와 다른 연구 근거 검수; **신규 연구 후보**, SKU 미등록 | [google-research/paper-orchestra](https://github.com/google-research/paper-orchestra), **2026-11-18** | 스타트업 R&D·기술기획 / 인용·출처·주장 근거 감사표·수정 체크리스트 | **120,000~350,000원 / 2~4일 / 중상** | GitHub API SPDX Apache-2.0. 원문·NOTICE·모델/데이터셋·서비스 약관 미감사 | 논문 생성 판매보다 독립 근거 검수. 원문 재현·인용·저작권/표절·모델 비용·독립 정확도 검증 |

### 기존 후보와 연계·중복 통제
- [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui), [dream-num/univer](https://github.com/dream-num/univer)은 **2026-11-17 이미 등록된 에이전트 승인 UI/문서 편집기 후보를 재검토**; 신규 중복 후보 아님.
- [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills)는 REA_WEB/FFAX 참고, [sveltejs/svelte](https://github.com/sveltejs/svelte)는 웹 FE 기술 참고; 별도 신규 판매 SKU 아님.
- [Tencent/LoopForge](https://github.com/Tencent/LoopForge)는 HAE/개발 자동화 참고만; API SPDX **NOASSERTION**이므로 상업권 미확인, 원문 검증 전 코드 통합/재배포 금지.
- 공식 11/18 GitHub Trending 1~20위와 당일 스타 증가량 전부 미확인. 위 원본 8개 GitHub API metadata 조회만 완료, README·LICENSE 원문·최신 커밋·릴리스·실행·상품 시장성은 **NOT_RUN/미확인**. 유료 API/고객 원본/권한/배포/코드/CI 변경 없음.


## 2026-11-19 독립 판매 후보 갱신 (당일 공식 Trending 순위 미확인)
| 중복 통제 / 후보 | 원본·발견일 | 타깃·납품물 | 가격·기간·난이도 (추정) | 라이선스·위험 | 차별화·필수 검증 |
|---|---|---|---|---|---|
| 신규 연구: 에이전트 스킬 품질 감사 (기존 SOVIA 코드감사와 별도) | [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator), 2026-11-19 | 사내 AI 운영팀 / 품질·보안·중복·전후 성능 감사표 | 15~45만원 / 2~4일 / 중상 | Apache-2.0 LICENSE 원문 확인, 종속물·모델/서비스 약관 미감사 | 공개/합성 데이터, 로컬 재현·오탐 검증, 비공개 소스 미반출 |
| 신규 연구: 업무용 앱 CLI 자동화 납품 (HAE 내부 자동화와 별도) | [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything), 2026-11-19 | 소기업 / 제한적 CLI 래퍼·가이드·테스트 | 18~55만원 / 2~5일 / 상 | Apache-2.0 LICENSE 원문 확인, 대상 앱 약관·종속물 미감사 | dry-run·권한 최소화·파일 복구·앱별 동작 검증 |
| 기존 후보 재검토, **중복 신규 생성 안 함**: Docker 운영·복구 점검 | [getarcaneapp/arcane](https://github.com/getarcaneapp/arcane), 최초 2026-11-18, 재검토 2026-11-19 | 소형 서버 운영자 / UI·점검·복구 절차 | 12~40만원 / 1~3일 / 중상 | BSD-3-Clause LICENSE 원문 확인, 종속물·상표 미감사 | 권한/네트워크·복구 실증, UGREEN 상품과 중복 점검 |

모두 수요·매출·실제 구현 미검증, 크몽 등록 아님. 기존 30개 및 이후 후보 원문 보존. 공식 11/19 순위·stars today 미확인.


## 2026-11-20 독립 판매 후보 갱신 — 공식 당일 순위 미확인
| 중복 판단 / 후보 | 원본·발견일 | 고객·납품물 | 가격·기간·난이도 (추정) | 라이선스·위험 | 차별화·검증 |
|---|---|---|---|---|---|
| 신규 연구: 앱스토어 사전 심사 점검(기존 코드 보안 감사와 구별) | [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance), 2026-11-20 | 1인 앱 개발자 / 정책 링크·개인정보·거절 위험 리포트 | 12~35만원 / 1~3일 / 중상 | OpenRoots ORA-2.3 비표준 라이선스, canonical 법률 전문 미검토; 원본 재배포 HOLD | 독립 작성 점검표 우선, 공식 정책 최신성·오탐·법적 사용권 검증 |
| 신규 연구: CI 장애 진단 보고서(HAE 내부 자동화와 별도 고객 납품) | [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre), 2026-11-20 | 소형 개발팀 / 비밀 제거 실패로그 원인·재현·복구 문서 | 15~45만원 / 1~3일 / 중상 | Apache-2.0 원문 확인; NOTICE/종속물/외부 모델 비용 미확인 | 읽기전용·로컬 모델·비밀 마스킹·실제 장애 재현 검증 |
| 신규 연구: 긴 영상 쇼츠 편집·자막 서비스(기존 애니메이션 제작기와 별도) | [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip), 2026-11-20 | 강의자/팟캐스터 / 쇼츠 3~5개·SRT·썸네일 | 8~25만원 / 1~2일 / 중 | MIT 원문 확인; 저작권·코덱·클라우드 모델 과금·플랫폼 약관 미감사 | 한국어 자막 수동 검수·무료 로컬·Windows 1050Ti 테스트 |

기존 30개 및 이후 상품 후보는 삭제·중복 생성하지 않음. 시장 수요·판매/실구현 미검증.


## 2026-11-21 재평가 — 신규 중복 상품 0개
- 관찰 출처: https://trending.ddewhurst.com/ (2026-11-21 00:00 UTC, 외부 stars today 16개; GitHub 공식 순위 미확인). 기존 후보 원문 보존.
| 후보(기존) | 원본·발견일 | 타깃·납품물 | 가격·기간·난이도 추정 | 라이선스/위험 | 차별화·검증 메모 |
|---|---|---|---|---|---|
| 쇼츠 편집·자막 | https://github.com/zhouxiaoka/autoclip · 2026-11-20 | 강의자·팟캐스터 / MP4 3~5개·SRT·썸네일 | 8~25만원·1~2일·중 | MIT 11/20 확인, 종속물·영상/음악 저작권 미검증 | 한국어 검수·로컬 렌더·Windows 실기기 확인 |
| CI 장애 진단 | https://github.com/Tracer-Cloud/opensre · 2026-11-20 | 개발팀 / 원인·재현·복구 보고서 | 15~45만원·1~3일·중상 | Apache-2.0 11/20 확인, NOTICE·모델 비용·비밀 로그 위험 | 읽기전용·비밀 제거·복구 재현 검증 |
| 앱 제출 정책 점검 | https://github.com/mjmirza/app-store-compliance · 2026-11-20 | 앱 개발자 / 정책·거절 위험·수정 권고 | 12~35만원·1~3일·중상 | OpenRoots ORA-2.3 비표준·법적 권한 미확인; 원본 코드 판매 HOLD | 공식 정책 기준일·오탐·개인정보·라이선스 확인 |

11/21 신규 SKU 0개, 기존 후보 재평가만 기록. 11/13 기존 30개 후보 삭제 없음.


## 2026-11-22 재평가 — RUN-20261122-1000-KST (신규 중복 상품 0개)
- 외부 16개 관찰, 기존 후보 3개 재평가. 원본 최초 발견일 2026-11-20 유지. 가격·기간은 추정.
| 후보 | 원본·발견일 | 타깃·납품물 | 가격·기간·난이도(추정) | 라이선스·상업 위험 | 차별화·필수 검증 |
|---|---|---|---|---|---|
| 쇼츠·자막 | https://github.com/zhouxiaoka/autoclip · 2026-11-20 | 강의자/팟캐스터 · MP4 3~5개/SRT/썸네일 | 8~25만원·1~2일·중 | MIT 확인; 고지·종속물·영상/음악 권리 미검증 | 한국어 검수; Windows 렌더·자막 정확도·고객 저작권 |
| CI 장애 진단 | https://github.com/Tracer-Cloud/opensre · 2026-11-20 | 개발팀 · 로그 원인/재현/복구 보고 | 15~45만원·1~3일·중상 | Apache-2.0 확인; NOTICE·종속물·외부 모델 비용 미검증 | 읽기전용·비밀 마스킹·실제 재현 |
| 앱 심사 사전 점검 | https://github.com/mjmirza/app-store-compliance · 2026-11-20 | 앱 개발자 · 공식 정책 링크/거절 위험 보고 | 12~35만원·1~3일·중상 | OpenRoots ORA-2.3 비표준; 원본 코드 재판매 HOLD | 독립 체크리스트; 라이선스 법률 검토·정책 최신성·오탐 |
- README/LICENSE/최근 커밋/릴리스 세 프로젝트 2026-11-22 개별 조회 PASS. 기존 원장 행 삭제·중복 SKU 추가 없음.


## 2026-11-23 재평가 — RUN-20261123-0957-KST (신규 SKU 0개)
- 외부 16개 관찰, 이전 후보 3개 재평가. 최초 발견일 2026-11-20 유지. 가격·기간 추정, 고객 수요·실판매 미검증.
| 기존 후보 | 원본·최초 발견일 | 타깃·납품물 | 가격·기간·난이도 추정 | 라이선스·상업 위험 | 차별화·필수 검증 |
|---|---|---|---|---|---|
| 쇼츠·자막 | https://github.com/zhouxiaoka/autoclip · 2026-11-20 | 강의자·팟캐스터 / MP4 3~5개·SRT·썸네일 | 8~25만원·1~2일·중 | MIT LICENSE 11/23 확인; 고지·종속물·영상/음악 권리 미검증 | 한국어 검수·저사양 로컬; Windows 렌더·자막·권리 검증 |
| CI 장애 진단 | https://github.com/Tracer-Cloud/opensre · 2026-11-20 | 개발팀 / 비밀 마스킹 로그 원인·재현·복구 보고 | 15~45만원·1~3일·중상 | Apache-2.0 LICENSE 11/23 확인; NOTICE·종속물·모델 비용 미검증 | 읽기전용·실제 장애 재현·오탐·비밀정보 제거 |
| 앱 심사 점검 | https://github.com/mjmirza/app-store-compliance · 2026-11-20 | 앱 개발자 / 정책 근거·거절 위험·수정 권고 | 12~35만원·1~3일·중상 | OpenRoots ORA-2.3 LICENSE 포인터 11/23 확인; 원본 코드 상업 재배포 HOLD | 독립 작성 점검표·법적 사용권·정책 최신성·오탐 |
- 기존 30개+이후 후보 원문 보존. 원본 3개 README/LICENSE/커밋/릴리스 11/23 개별 재조회; 공식 Trending 순위 미확인.


## 2026-11-27 재평가 — RUN-20261127-1004-KST
기존 후보 재평가 및 시각화 후보 검토(동일 SKU 추가 금지). 원본 발견일 유지.
- 기술 문서 시각화: https://github.com/cathrynlavery/diagram-design (조사 최초 2026-11-20). 개발팀/제안서 작성자; SVG/HTML/PNG 구성도 5~10개; 5~20만원, 1~2일, 중하. MIT 원문 확인; 고지·폰트·종속물·SVG 보안·출력 검증. 한국어·오프라인 편집 차별화.
- CLI 자동화: https://github.com/HKUDS/CLI-Anything (2026-11-19). 소기업/개발팀; CLI 래퍼·매뉴얼·테스트; 18~55만원, 2~5일, 상. Apache-2.0 원문 확인; NOTICE·앱 약관·종속물·권한·복구 검증. dry-run 차별화.
- 쇼츠 자막: https://github.com/zhouxiaoka/autoclip (2026-11-20). 강의자/소상공인; MP4 3~5개·SRT·썸네일; 8~25만원, 1~2일, 중. MIT 원문 확인; 고지·저작권·종속물·로컬 렌더·자막 정확도 검증. 한국어 수동 검수 차별화.
가격/기간 추정, 실제 판매 및 종속 라이선스 미검증. 기존 저장소 없이 독립 납품.


## 2026-11-28 재평가 — RUN-20261128-1001-KST
- 기술 문서 시각화: https://github.com/cathrynlavery/diagram-design (2026-11-20). 개발팀/제안서 작성자; SVG/HTML/PNG 구성도 5~10개; 5~20만원, 1~2일, 중하. MIT 원문 재확인; 고지·폰트·종속물·SVG 보안·출력 검증. 한국어·오프라인 편집 차별화.
- CLI 자동화: https://github.com/HKUDS/CLI-Anything (2026-11-19). 소기업/개발팀; CLI 래퍼·매뉴얼·테스트; 18~55만원, 2~5일, 상. Apache-2.0 원문 재확인; NOTICE·앱 약관·종속물·권한·복구 검증. dry-run 차별화.
- 쇼츠 자막: https://github.com/zhouxiaoka/autoclip (2026-11-20). 강의자/소상공인; MP4 3~5개·SRT·썸네일; 8~25만원, 1~2일, 중. MIT 원문 재확인; 고지·저작권·종속물·로컬 렌더·자막 정확도·API 비용 검증. 한국어 수동 검수 차별화.
가격/기간 추정, 실제 판매 및 종속 라이선스 미검증. 기존 저장소 없이 독립 납품. 신규 SKU 0개; 기존 후보 재평가만.


## 2026-12-04 재평가 — DAILY-2026-12-04 (중복 SKU 생성 없음)

- 외부 GitHub Trending 대체 집계: 2026-12-04 05:00 KST 차트(https://trending.ddewhurst.com/)에서 16개 / 일간 표시 증가 합계 +9,617. 공식 TOP20 아님.
- **기술 문서·업무 흐름도**: [diagram-design](https://github.com/cathrynlavery/diagram-design). 기존 후보 강화. 54개 유형 README, GitHub API MIT 표시 재확인. 고객 구성도/HTML·SVG·PNG; 기존 추정 5만~20만원/1~2일, 사용자가 의도한 1/10 가격은 산술 5천~2만원. 폰트·미디어·종속물·상업권·출력 정확도/Windows 실행 미검증.
- **허가된 웹사이트 품질 진단**: [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp), [modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance-src). 기존 WEB-01/SVC-14 범위 보강이며 신규 상품 아님. 기존 추정 7만~30만원/1~4일, 1/10 가격 7천~3만원(산술). 고객 사이트 허가·스크린샷/민감정보 보호·실브라우저·오탐 검증 필요.
- **로컬 CSV/Excel 정리**: 기존 DATA-01. 별도 신규 프로젝트 불필요. 기존 추정 6만~40만원/1~3일, 1/10 가격 6천~4만원(산술). 무손실·오류 처리·Windows EXE 검증 필요.
- **AI API 지출·요금 예산 관리**: [OrcaRouter Lite](https://github.com/Continuum-AI-Corp/OrcaRouter-Lite) 원본/README/API MIT 표시 확인. 이미 있는 **AI-03** 연구 강화, 새로운 별도 SKU로 중복 등록하지 않음. 고객 환경·API 키·사용료·서비스 약관·UI·실 Windows 실행은 미검증.
- **모바일 앱 자동 QA**: [mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers) 원본/README/API MIT 표시 확인. P2 참고 연구, 로컬 EXE로 재판매하기에는 에뮬레이터/CI·모델 과금·실행 검증 필요, 등록 보류.
- **3D CLI 연구**: [forma](https://github.com/wrong-nebula/forma) API GPL-3.0 표시. 상업 EXE의 라이선스 의무·실행 검증 전 소스 통합/재배포 HOLD, 신규 판매 제안 없음.
- 지난 12/1~3 보고에서 논의된 LeanREA·Unslop Anything은 원본 식별 미확인 유지. 기존 크몽 30개 마스터 및 조사 이력 보존, 12/04 새 독립 판매 SKU **확정 0건**.
- 가격·개발기간은 전부 과거 원장 추정/산술 계산. 크몽 최저가·수수료·수요·수정/AS 비용 미조사. 라이선스 종속물·Windows 실기기·고객 환경·판매 게시 **NOT_RUN**.

## 2026-12-05 기존 프로젝트 연계 기술 원장 분리 및 상품 중복 통제

- 기술→기존 프로젝트→구체적 활용 기능→도입/비교 판단→검증 상태의 **일간 누적 상세표**는 [TECH_PROJECT_LINKAGE.md](TECH_PROJECT_LINKAGE.md)의 날짜별 섹션을 정본으로 삼는다. 2026-12-04 및 12-05 대화 일간 보고의 연계표를 보존했다.
- 12/05 코드·SQL 구조 시각화([GroundGraph](https://github.com/kyanosq/groundgraph)), AI 개발환경·스킬 검증([Waza](https://github.com/microsoft/waza), [DevWorkflow](https://github.com/programinglive/dev-workflow)), 웹사이트 종합 진단([Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp))은 **기존 상품 후보/AX Web Inspector의 기능 보완 제안**이다. 이 기록으로 신규 SKU를 자동 확정하거나 고객용 프로그램의 기술 도입이 완료된 것으로 처리하지 않는다.
- 현재 최신 제품 HEAD 비교·실제 테스트·LICENSE 원문·종속성·API 이용비·Windows 실기기·판매 검증: **NOT_RUN**. 사용자 승인 없는 기존 후보 삭제/가격 확정/코드·배포 변경 없음.



## 2026-12-17 — HyperFrames 기반 제품 UI 소개 영상 (연구 후보, SKU 미등록)

- **원본:** [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes). Trending Repos 2026-12-17 화면에서 +2,118 / 총 108,529 표시. README·루트 LICENSE(Apache-2.0)·최신 커밋 식별자를 확인했다.
- **고객:** 소프트웨어·웹서비스 제작자, 소규모 온라인 사업자.
- **납품물:** 고객이 권리 보유한 화면·로고·문구로 제작하는 30~60초 제품 UI 소개 MP4 및 재사용 가능한 장면 원본.
- **초기 예상:** 기준가 100,000~200,000원, 작업 1~2일, 난이도 중. 50% 판매 정책 산술 적용 시 50,000~100,000원 제안가. 모두 시장 조사·실제 수요 확인 전 추정이다.
- **차별화 가정:** 기존 AutoClip 후보가 긴 영상에서 쇼츠·자막을 만드는 흐름이라면, 이 후보는 화면·웹 장면을 제품 데모 영상으로 구성한다. 고객이 이미 가진 제품 설명 자료를 영상화하는 보조 서비스로 시험할 수 있다.
- **라이선스·권리:** HyperFrames 루트 Apache-2.0 확인. 폰트·이미지·음원·템플릿·렌더 종속성별 상업권과 고객 제공 자료 권리는 별도로 확인해야 한다.
- **필수 검증:** 사용 중인 Windows 환경 렌더 가능성, 한글 글꼴·자막, 실제 MP4 품질/시간, 미디어 권리 및 수정 범위. 이번 회차 실행·시장 조사·고객 검증은 NOT_RUN.
- **판정:** 기존 제품 포트폴리오와 중복 여부를 다시 확인하기 전 독립 상품 등록·판매 확정하지 않는다. 현재는 상품 소개 영상 자체를 내부 시범 출력하는 연구 아이디어만 추가했다.

### 함께 검토했으나 신규 아이디어로 추가하지 않은 항목

| 후보 기술 | 검토 내용 | 이번 회차 판정 |
|---|---|---|
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | 오픈소스 의존성·SBOM·취약점·라이선스 점검 보고 | 기존 코드 보안 감사와 중복 가능; 신규 SKU 대신 기존 후보의 기능 보강으로 검토 |
| [jamwithai/production-agentic-rag-course](https://github.com/jamwithai/production-agentic-rag-course) | 근거가 붙은 RAG 검색 품질 평가·구축 안내 | 기존 AI 자동화와 범위 중복 가능, Docker/OpenSearch 종속성 및 실행 적합성 미확인; 연구 보류 |

실제 구현·실행·판매 등록·가격 확정·고객 자료 처리는 하지 않았다.


## 2026-12-18 — 기존 후보 검증 보강(신규 SKU 0)

| 기존 후보 보강 | 원본·관찰일 | 고객 | 납품물 | 가격/기간/난이도 추정 | 라이선스/위험 | 차별화·필수 검증 |
|---|---|---|---|---|---|---|
| WEB-04 기존 웹 UI 품질 감사 보강 | [TN0123/one-shot-ui](https://github.com/TN0123/one-shot-ui) · 2026-12-18 | 웹 제작사/소형 SaaS | 기준-실제 화면 차이표, PNG 증거, CSS 수정 우선순위 | 8만~30만원 / 2~4일 / 중 | MIT 고지·폰트/화면 권리·종속물 | 픽셀+레이아웃 수치; 3개 합성 화면, DPR·동적 영역·오탐 시험 |
| 코드 성능 진단 옵션(기존 코드/구조 감사에 병합; 별도 SKU 미확정) | [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) · 2026-12-18 | 소형 개발팀/업무 자동화 운영자 | 병목 프로파일, baseline/후보 측정표, 선택 diff/롤백 설명 | 12만~40만원 / 2~4일 / 중상 | MIT 또는 Apache-2.0 고지/NOTICE 해당 여부; 권한·종속물 | 동일 출력 및 반복 측정; 원본 변경 없이 합성 명령 5개, 회귀·메모리 검증 |
| AI-02 기존 AI 근거 검색 보강 | [Marker-Inc-Korea/AutoRAG](https://github.com/Marker-Inc-Korea/AutoRAG) · 2026-12-18 | 문서가 많은 소기업·개인 사업자 | 로컬 문서 검색 구성, 인용 리포트·설치/삭제 매뉴얼 | 15만~45만원 / 2~5일 / 중상 | Apache-2.0, NOTICE·파서·모델·원격 서비스 계약 | 모델 없는 로컬 검색부터; 합성 문서 20개, 정답 검색·권한·네트워크 차단·삭제 시험 |

기존 마스터 및 후보 목록의 동일 납품물과 통합. 원본 프로젝트 최초 원장 관찰일은 기존 이력을 우선하며 이번 날짜는 보강 관찰일. 실행·판매·가격 검증 NOT_RUN.


## 2026-12-19 — 기존 후보 기술 보강 (신규 SKU 0)

| 기존 후보 보강 | 원본·관찰일 | 고객 | 납품물 | 가격/기간/난이도 추정 | 라이선스/위험 | 차별화·필수 검증 |
|---|---|---|---|---|---|---|
| 기존 12/17 제품 UI 소개 영상 보강 | https://github.com/Leonxlnx/cinetic · 2026-12-19 | 소형 SaaS/웹 제작자 | 30초 MP4·장면 코드·수정 안내 | 기준 10~20만원 / 50% 산술 제안 5~10만원 / 1~2일 / 중 | MIT; 음악·폰트·FFmpeg 코덱·Remotion 별도 권리 | HyperFrames와 같은 자체 화면 비교; 한글·렌더시간·프레임 품질 |
| AI-02 기존 근거 검색 보강 | https://github.com/StanislavV01/pdfctx · 2026-12-19 | 문서 많은 소기업 | 로컬 검색 설정·페이지/표 인용·설치 삭제 매뉴얼 | 기준 15~45만원 / 50% 산술 제안 7.5~22.5만원 / 2~5일 / 중상 | MIT; 파서·문서 권리·선택 모델 계약 | 모델 없는 색인과 표 인용; 합성 문서 20개·정답/좌표·네트워크·삭제 |
| DEV-07 기존 게임 개발 워크플로 보강 | https://github.com/DeadInternetStudios/unslop-godot · 2026-12-19 | Godot 인디 게임팀 | 정적 오류 목록·재현 보고·격리 사본 수정 제안 | 기준 8~30만원 / 50% 산술 제안 4~15만원 / 1~3일 / 중상 | MIT; Godot/에셋 권리·고객 승인 | 원본 무변경; 자체 예제 10개 오류·오탐·빌드/회귀 |

기존 SKU 유지; 실제 실행·권리 전체 검증·판매 NOT_RUN.


## 2026-12-20 — 기존 후보 기술 보강 (신규 SKU 0)

| 기존 후보 보강 | 원본·관찰일 | 고객 | 납품물 | 가격/기간/난이도 추정 | 라이선스/위험 | 차별화·검증 |
|---|---|---|---|---|---|---|
| DEV-02 기존 AI 개발환경 검수 보강 | https://github.com/chen9965/shift · 2026-12-20 | AI 코딩 소팀 | 격리 작업 설계·합성 평가·변경 증거 보고서 | 기준 10~30만원 / 50% 5~15만원 / 1~3일 / 중상 | MIT, 모델/구독 약관·권한·워크트리 | 동일 작업 5개 비용·회귀·충돌·독립성 검증 |
| AI-02 기존 근거 검색 보강 | https://github.com/gogoymh/ontology-anything · 2026-12-20 | 문서가 많은 소기업 | 합성 문서 스키마·관계 그래프·출처 표·설치 설명 | 기준 16~40만원 / 50% 8~20만원 / 2~5일 / 중상 | Apache-2.0, NOTICE·문서·파서·선택 모델 권리 | 문서 20개 개체/관계·원문 연결·오프라인 검증 |
| DEV-04 기존 승인형 자동화 설계 보강 | https://github.com/NVIDIA/NOCA · 2026-12-20 | 업무 자동화 운영팀 | 권한 경계 설계·승인 흐름·합성 안전시험 명세(실행 제품 아님) | 기준 10~30만원 / 50% 5~15만원 / 1~3일 / 중상 | Apache-2.0, OpenShell/모델/환경 별도; 실제 구현 HOLD | 읽기/쓰기 분리·거부/취소·네트워크·비밀 보호 검증 |

실행·시장·종속권리 검증 NOT_RUN. 기존 후보 ID 유지; 가격/기간 추정 및 50% 산술 제안, 판매 승인 아님.


## 2026-12-21 — 독립 상품 연구 (신규 연구 2, 기존 보강 1, SKU 미확정)

| 후보 | 원본·관찰일 | 고객 | 납품물 | 가격/기간/난이도 추정 | 라이선스/위험 | 차별화·검증 |
|---|---|---|---|---|---|---|
| 신규 연구 후보: 비측량용 영상→3D 공간 재현 | https://github.com/TiElixir/blender-anything · 2026-12-21 | 소형 인테리어/영상 제작자 | 편집 .blend·렌더 1~2장·측정/추정 오차표 | 기준 20~60만원 / 50% 10~30만원 / 3~7일 / 상 | MIT 고지·Blender/에셋·촬영 권리·프레임 외부 전송 금지 | 실측 기준 3개 합성 장면, 치수 오차·렌더/편집·고객 안내; 측량/설계 보증 아님 |
| 신규 연구 후보: 자체 캐릭터·브랜드 PC 움직이는 배경 제작 | https://github.com/aliumutidiz/frame-rust · 2026-12-21 | 캐릭터 IP 보유자·소기업 | 권리 보유 GIF/MP4/웹 배경·적용 설명(엔진 재판매 아님) | 기준 6~20만원 / 50% 3~10만원 / 1~3일 / 중 | MIT/Apache-2.0, LGPL/Live2D SDK 및 Steam 자산 별도, 원본 권리 필수 | 자체 이미지 기반, Windows 1080p RAM/GPU/일시정지·삭제 검증 |
| 기존 11/17 에이전트 승인·진행 UI 보강 | https://github.com/ag-ui-protocol/ag-ui · 2026-12-21 | AI 업무 자동화 운영팀 | 승인·진행·오류 UI 합성 데모, 이벤트 명세·테스트 | 기준 15~50만원 / 50% 7.5~25만원 / 2~4일 / 중상 | MIT 고지·SDK/모델 약관, 12/18 세션 마이그레이션 일방향 | 중복/재연결/거부/중단·권한/감사 로그, 실제 제품 미변경 |

기존 상품 마스터와 중복 검토; 판매·실행·종속권리 NOT_RUN.


## 2026-12-22 — 기존 후보 보강 3 (신규 SKU 0)

| 기존 후보 보강 | 원본·관찰일 | 고객 | 납품물 | 가격·기간·난이도 추정 | 권리·위험 | 차별화·필수 검증 |
|---|---|---|---|---|---|---|
| DEV-03 기존 코드/SQL 의존성 지도 보강 | https://github.com/HungNguyenThac/rem-graph · 2026-12-22 | 소형 개발팀·유지보수 담당 | 호출 관계 지도·변경 영향·온보딩 리포트, 원본 미수정 | 6만~18만원 (기준 추정 12만~36만원의 50%)/2~4일/중상 | MIT, 고지/종속물·임베딩 권리 및 고객 코드 접근 권리 | 동일 코드 합성 정답 기준 영향 경로 누락/오탐·토큰·RAM·외부전송 0 비교 |
| WEB-01/DEV-06 기존 회귀·유지보수 감사 보강 | https://github.com/clipy-recorder/clipy · 2026-12-22 | 웹 제작사·SaaS QA | 타임스탬프·스크린샷·재현 절차·수정 후 비교 보고서 | 4만~12만원 (기준 추정 8만~24만원의 50%)/1~3일/중 | Apache-2.0, NOTICE 해당 여부·영상/음성·FFmpeg/모델 권리; 클라우드 업로드 제외 | 영상→재현 명세, 5개 합성 버그 검출/마스킹/네트워크 차단 |
| DEV-02 기존 AI 개발환경 검수 보강 | https://github.com/benchflow-ai/awesome-evals · 2026-12-22 | AI 에이전트 개발팀·자동화 담당 | 10개 합성 평가 시나리오·채점표·실패 증거·개선 우선순위 | 5만~15만원 (기준 추정 10만~30만원의 50%)/2~4일/중상 | CC0 목록/주석; 연결 자료·코드·모델 라이선스 별도 | 단순 점수 대신 정답·오탐·평가자 편향·비용/재현성 기준, 실제 결과 미검증 |
모든 가격·기간 추정, 판매 승인/설치/실측 NOT_RUN. 기존 후보 ID 유지.


## 2026-12-23 — 기존 후보 기술 보강 (신규 SKU 0)

| 기존 후보 보강 | 원본·관찰일 | 고객 | 납품물 | 가격·기간·난이도 추정 | 권리·위험 | 차별화·필수 검증 |
|---|---|---|---|---|---|---|
| WEB-04 기존 UI 디자인 품질 감사 보강 | https://github.com/Jakubantalik/transitions.dev · 2026-12-23 | 소형 SaaS·웹 제작사 | 자체 UI 3~5개 인터랙션 수정안·전후 영상·접근성 검사 | 4만~15만원 / 1~3일 / 중 | 도구 MIT, 라이브러리 상용 제품 사용 가능 표기; 경쟁 라이브러리 재배포 제한·Pro 접근 별도 | reduced-motion·키보드·모바일·FPS/회귀, 자산 권리; 무료 범위만 |
| DEV-02 기존 AI 개발 스킬 감사 보강 | https://github.com/chen9965/skillblock · 2026-12-23 | AI 개발팀·프리랜서 | 스킬 10개 읽기 전용 감사·파일/행 증거·수정 제안 | 2.5만~12.5만원 / 1~2일 / 중 | MIT, 원본 스킬 권리·모델 비용/구독 약관 별도 | 광고와 정상 인용 구별, 간접 참조·오탐·미탐·원본 불변 |
| DEV-01/DEV-03 기존 코드 감사·구조 지도 보강 | https://github.com/sai2fast/zword · 2026-12-23 | 자체 소프트웨어 유지보수팀 | 허가된 자체 바이너리 기능/의존성 지도·불확실성 및 근거 보고서 | 5만~20만원 / 2~4일 / 상 | Apache-2.0, NOTICE 해당 여부·분석 대상 권리·영업비밀·계약 조건; 제3자 무단 분석 제외 | 정답 있는 자체 바이너리 5개로 함수/참조/근거 정확도·RAM, 미확인 부분 표기 |

가격 50% 정책 적용 추정; 실제 납품·권리·판매 NOT_RUN. 기존 ID 유지; 별도 SKU 미확정.


## 2026-12-24 — 기존 후보 기능 보강 (신규 SKU 0)

| 기존 후보 | 원본·관찰일 | 고객 | 납품물 | 가격·기간·난이도 추정 | 권리·위험 | 차별화·검증 |
| --- | --- | --- | --- | --- | --- | --- |
| WEB-04 보강 | https://github.com/PostHog/tastelab · 2026-12-24 | 소형 SaaS·웹 제작사 | 자체 UI 시안 3→2, 선택/피드백 기록, 접근성 명세 | 4만~15만원 / 1~3일 / 중 | LICENSE 미확인, 도구 재배포 금지; 자체 산출물만 별도 검토 | 구현 전 승인 기준 잠금; 주석 보존·권리·실기기 검증 |
| DEV-02 보강 | https://github.com/future-agi/omega · 2026-12-24 | 소규모 AI 개발팀 | 합성 작업 5개 평가 시나리오·도구 순서·실패/재개 보고 | 5만~15만원 / 2~4일 / 중상 | Apache-2.0 고지/NOTICE 및 모델·종속물 별도 | 출력뿐 아니라 승인·중단·재현성 평가, 비용·Windows 확인 |
| MEDIA-03 보강 | https://github.com/PopostAI/popost · 2026-12-24 | 소형 SaaS·셀러 | 권리 보유 영상 15~30초 MP4·편집 명세 | 5만~10만원 / 1~3일 / 중 | 추가제한 라이선스: 내부 고객 제작 및 콘텐츠 판매 허용, 소프트웨어 판매·외부 호스팅 별도 허가 | 자체 소재만, 텍스트/타임라인 수정·폰트·음원·모델·출력 검증 |

가격·기간 추정, 실기기·시장·상업권 미확정. 동일 후보 ID 유지, 권리 불명확 도구 배포 금지.


## 2026-12-25 — 기존 후보 기능 보강 (신규 SKU 0)

| 기존 후보 | 원본·조사일 | 고객 | 납품물 | 가격·기간·난이도 추정 | 권리·위험 | 차별화·검증 |
| --- | --- | --- | --- | --- | --- | --- |
| WEB-04/WEB-01 보강 | https://github.com/Harrypatria/ui-medic-skill · 2026-12-25 | 웹 제작사·SaaS | 화면 3개 감사, 재현 증거·우선순위·수정안 | 4만~15만원 / 1~3일 / 중 | MIT 고지·도구/고객 소스 권리 | Observed/Inference 분리, 합성 오류 10개·오탐·모바일/접근성 |
| DEV-03 보강 | https://github.com/breviary/eutropius · 2026-12-25 | 유지보수 팀 | 함수 관계·변경 영향 지도·근거·인수인계 | 6만~18만원 / 2~4일 / 중상 | MIT 고지·종속물·분석 권리 | 정답 10개·누락·RAM·원본 불변 |
| DATA-01 기존 CSV 분석 보강(구독 가격 실험 옵션, 신규 SKU 미확정) | https://github.com/adaptyteam/paywall-expert · 2026-12-25 | 구독형 앱·SaaS 운영자 | 비식별 집계 CSV 분석·순매출/표본/수수료 시뮬레이션 리포트 | 5만~15만원 / 1~3일 / 중 | MIT 고지·통계 가정·고객 데이터 권리; 실제 결제/가격 변경 제외 | 전환율과 순수익 분리, 산식·신뢰구간·표본검증 |

추정 가격·기간, 실행/판매 NOT_RUN. agentaudit Commons Clause 제한으로 기능 의존 유료 서비스 제외.


## 2026-12-26 — 기존 후보 기능 보강 (신규 SKU 0)

| 기존 후보 | 원본·조사일 | 고객 | 납품물 | 추정 가격·기간·난이도 | 권리·위험 | 차별화·검증 |
| --- | --- | --- | --- | --- | --- | --- |
| WEB-02 보강 | https://github.com/Abomination81/magic-scraper · 2026-12-26 | 소형 판매자·데이터 담당 | 권리 보유 HTML/CSV 필드 20종 정제·근거·오류/재개 보고 | 5만~17.5만원 / 1~2일 / 중 | MIT 고지·종속물; 접근 권리·개인정보·유료 기능 제외 | 필드 출처 및 체크섬; 정답·결측·중복·재개 확인 |
| WEB-01 보강 | https://github.com/VerDevWeb/autoQA · 2026-12-26 | 웹 제작사·SaaS | 화면 3개·시나리오 10개·재현 근거·수정 우선순위 | 4만~15만원 / 1~3일 / 중상 | Apache-2.0 고지/NOTICE·모델 약관·사이트 허가; 외부 전송 금지 | 콘솔/네트워크와 화면 동작 연결; 오탐·실제 재현·부작용 확인 |
| MEDIA-03 보강 | https://github.com/nexu-io/opentv · 2026-12-26 | 온라인 판매자·소형 SaaS | 자체 권리 소재 15~30초 MP4·장면 명세·수정본 | 5만~12만원 / 1~3일 / 중상 | Apache-2.0 코드; 템플릿·폰트·음원·모델 별도, 유료 호출 금지 | 동일 대본 3종 렌더 및 한글 자막·권리 검증 |

가격·기간 추정, 실기기·시장·권리 검증 NOT_RUN. 기존 ID 유지.

## 2026-12-27 — 기존 후보 기능 보강 (신규 SKU 0)

| 기존 후보 | 원본·조사일 | 고객 | 납품물 | 추정 가격·기간·난이도 | 권리·위험 | 차별화·검증 |
| --- | --- | --- | --- | --- | --- | --- |
| DATA-01 보강(제약 일정 옵션) | https://github.com/google/or-tools · 2026-12-27 | 소기업·업무 배정 담당 | CSV 입력·일정표·제약 위반·불가능 사유 보고 | 8만~25만원 / 2~4일 / 중상 | Apache-2.0 고지·NOTICE·종속물; 실제 인사/운영 결정 금지 | 탐욕 배정 대비 제약 충족률·정답 소형 문제·불가능 입력·시간 |
| DEV-02 보강 | https://github.com/future-agi/future-agi · 2026-12-27 | 소형 AI 개발팀 | 합성 에이전트 실행 추적·오류 유형·평가표 | 7만~20만원 / 2~4일 / 중상 | Apache-2.0 고지·의존물·모델 서비스 별도, 무료 로컬만 | 실패 원인과 비용·정답 연결; 데이터 누출·오탐·재현 |
| MEDIA-03 보강 | https://github.com/NVlabs/nanolize · 2026-12-27 | 소형 영상 제작자·개발팀 | 자체 권리 소재 15초 영상 소스·렌더 전후 비교·수정 가이드 | 6만~18만원 / 2~4일 / 상 | Apache-2.0 코드; 모델·폰트·소재 별도; GPU/유료 harness 제외 | 기존 FFmpeg 대비 프레임·음성 일치·총시간·메모리; CPU-only 검증 전 판매 HOLD |

가격·기간 추정, 자체 실행/상용 검증 NOT_RUN. 기존 ID 유지.


## 2026-12-29 — 기존 후보 기능 보강 (신규 SKU 0)

| 기존 후보 | 원본·조사일 | 고객 | 납품물 | 추정 가격·기간·난이도 | 권리·위험 | 차별화·검증 |
|---|---|---|---|---|---|---|
| 기존 로컬 음성 녹취·자막 보강 | https://github.com/dkaraush/tinyasr · 2026-12-29 | 강의자·영상 제작자 | 권리 보유 오디오→SRT·텍스트·오류표 | 5만~15만원 / 1~3일 / 중 | GPL-3.0 코드·모델, 전달 시 해당 소스 제공 등 의무 및 종속물 검토; 영상 권리 | Whisper와 한국어 CER·타임스탬프·CPU/RSS 비교 |
| MEDIA-03 보강 | https://github.com/fournarin/claymation · 2026-12-29 | 소형 웹 제작사·브랜드 | 자체 소재 6~15초 루프 MP4·편집 가능한 장면 코드 | 6만~18만원 / 2~4일 / 중상 | MIT 고지·THIRD_PARTY_NOTICES·폰트/소재/코덱 권리 | 동일 장면 3종, 수정 전후 프레임 품질·렌더 시간·WebGL 검증 |
| 기존 코드/SQL 구조 분석 보강 | https://github.com/colbymchenry/codegraph · 2026-12-29 | 유지보수 팀 | 함수 관계·변경 영향 지도·근거 리포트 | 8만~20만원 / 2~4일 / 중상 | MIT 고지·종속물·소스 권한·텔레메트리 확인; 자동 설치 금지 | 20개 정답 질의에서 검색 대비 재현율·토큰·RAM 측정 |

추정 가격·기간; 실측 및 권리/판매 최종 검증 NOT_RUN.


## DAILY-2026-12-28 · PARTIAL · RECOVERED_FROM_CHAT

당시 선정표 전체를 확인할 수 없어 기존 후보와 순위를 보존했다. 신규 ID 없음. [당일 기술 기록](2026-12/DAILY.md).

## 2026-12-29 과거 제안 복구 · PARTIAL

[일간 조사](2026-12/DAILY.md)의 누락 회차에서 확인한 제안가 이력이다. 단위는 만원이고 모두 추정치다. 같은 후보의 재등장은 가격 이력으로만 처리한다. 신규 상품 ID 없음. 고객·기간·권리 근거가 없는 항목은 판매 HOLD.

| 12월 | 당시 제안과 가격 |
|---|---|
| 06 | Design System Builder 10, Dynamic Dashboard 20, Local AI Setup 7.5 |
| 07 | Redis Monitor, Agent Workflow Kit, Local AI Optimizer · 가격 미확인 |
| 08 | Architecture Visualizer 15, Web Workflow Automator 20, Local AI Memory Optimizer 10 |
| 09 | System Health Monitor 15, 3D Asset Optimizer 10, Agent Execution Kit 12.5 |
| 10 | Context Optimizer 10, Business Chatbot Builder 20, Mini Game Studio 15 |
| 11 | Intelligence Dashboard 20, Desktop UI Studio 15, Personal Agent Setup 15 |
| 12 | Design System Builder 10, Local File Agent 15, Parametric 3D Studio 20 |
| 13 | Code Security Audit 15, Architecture Visualizer 12.5, Agent Workflow Setup 20 |
| 14 | Local LLM Advisor 5, Helpdesk Setup 20, Code Architecture Report 15 |
| 15 | Video Studio 10, Helpdesk Setup 20, Private Agent 15 |
| 16 | Workflow Bot 20, Video Studio 10, Browser QA Report 10 |
| 28 | API 연동 구조 분석 15~40, 문서 데이터 구조화 가격 미확인. 나머지 원문 미확보 |


## 2026-12-30 — 기존 후보 보강 (신규 SKU 0)

| 기존 후보 | 원본·조사일 | 고객 | 납품물 | 추정 제안가·기간·난이도 | 권리/위험 | 차별화·검증 |
|---|---|---|---|---|---|---|
| 기존 DEV-06/개발 검수 보강 | https://github.com/zuhairhalawa/ReadmeProof · 2026-12-30 | 소형 개발팀·외주 인수자 | README 3개·설치 계약·파일/줄 근거·정적 검사 보고서 | 4만~12만원 / 1~2일 / 중 | MIT 고지·종속물; 정적 검사만, 명령 자동 실행 금지 | 정상/결함 20개, 실제 설치 검증 별도; 누락·오탐·시간 |
| 기존 CI 장애 진단 후보(2026-11-20 opensre) 보강 | https://github.com/zuhairhalawa/CIFirstAid · 2026-12-30 | 소형 SaaS·개발팀 | 비밀 제거 로그 최대 5개·원인/근거 줄·재현 계획 | 6만~18만원 / 1~3일 / 중 | MIT 고지·종속물·로그 권리; 원격 GH 연동 제외 | 단순 요약보다 원인 증거, 합성 로그 20개와 비밀 마스킹·오탐 |
| 기존 DEV-01 코드 보안 감사 보강 | https://github.com/zuhairhalawa/idorbite · 2026-12-30 | 자체 JS/TS API 운영팀 | 승인된 사본의 권한 일관성 검토표·근거·수정 권고 | 8만~25만원 / 2~4일 / 중상 | MIT 고지·종속물, 고객 코드 외부 전송/실서비스 호출 금지 | 정답 합성 권한 계약 20개 및 오탐 검수; 정적 후보와 확인된 결함 구분 |

조사일 2026-12-30; 순위·근거 [일간 조사](2026-12/DAILY.md#daily-2026-12-30). 가격/기간 추정, 50% 정책 가설, 실측/권리 전수/판매 NOT_RUN. 기존 30개 및 이후 후보 ID 유지.


## 2026-12-31 — 기존 후보 보강 (신규 SKU 0)

| 기존 후보 | 원본·조사일 | 고객 | 납품물 | 가격·기간·난이도 추정 | 권리/위험 | 차별화·검증 |
|---|---|---|---|---|---|---|
| 기존 로컬 음성 녹취·자막 보강 | https://github.com/dkaraush/tinyasr · 2026-12-31 | 영상 제작자·강의자 | 권리 보유 오디오 SRT·텍스트·타이밍 오류표 | 5~15만원 / 1~3일 / 중 | 최신 Apache-2.0 확인; 구 GPL판과 구분, HF LICENSE 전문·훈련자료·종속권리 검토 | Whisper 대비 합성/권리 보유 한국어 30건 CER·RTF·RSS·타이밍 |
| 기존 MEDIA-03/게임 자산 연구 보강 | https://github.com/DeadInternetStudios/wet-pixels · 2026-12-31 | 자체 IP 보유 인디 게임팀 | 자체 캐릭터 3종 스프라이트·프레임 메타데이터·조명 비교본 | 6~20만원 / 2~4일 / 중상 | MIT 고지; 샘플·에셋 별도 권리·알파 버전 | 기존 제작 방식과 동일 자산 프레임/피벗·수정 시간·Godot 4.8 검증 |
| 기존 AI-02/문서 구조화 보강 | https://github.com/opendatalab/MinerU · 2026-12-31 | 소형 문서관리팀 | 고객 권리 보유 표/문서의 Markdown·JSON 및 원문 대조표 | 5~15만원 / 1~3일 / 중상 | Apache-2.0 추가 조항, 상용 및 모델 권리 확인 전 판매 HOLD | 회전·분할 표 20개, 누락·중복·페이지 정합성·RAM |

가격·기간 추정; 판매/실측/종속권리 NOT_RUN. 기존 후보 유지, [일간](2026-12/DAILY.md#daily-2026-12-31).


## 2027-01-01 — 기존 후보 보강 (신규 SKU 0)

| 기존 후보 보강 | 원본·조사일 | 고객 | 납품물 | 추정 가격·기간·난이도 | 권리/위험 | 차별화·검증 |
|---|---|---|---|---|---|---|
| 기존 WEB-01/이미지 QA 보강 | https://github.com/sunmodza/picgrep · 2027-01-01 | 쇼핑몰·웹 제작사 | 권리 보유 이미지 최대 100개 분류/중복·문구 오류표·근거 PNG | 5~15만원 / 1~3일 / 중 | MIT 코드·모델팩별 권리; 얼굴 식별 제외, 자동 설치/외부 전송 금지 | 동일 데이터 정답 F1, OCR·레이아웃·원본 무변경·Windows |
| 기존 WEB-04 보강 | https://github.com/yasirnoori/unslop-dashboard · 2027-01-01 | 소형 SaaS·운영팀 | 자체 대시보드 화면 3개 수정안·전후 비교·값 보존 체크 | 4~15만원 / 1~3일 / 중 | MIT 고지·폰트/아이콘·스킬/모델 권리 별도 | 기존 UI 품질 기준과 대조, 숫자/동작 불변 및 접근성·모바일 |
| 기존 DEV-04 자동화 보강 | https://github.com/hatchet-dev/hatchet · 2027-01-01 | 소형 업무 자동화팀 | 재시도·실패·중복 방지 설계 및 합성 시험 보고서(엔진 설치/판매 아님) | 8~25만원 / 2~4일 / 중상 | MIT 고지·종속성·호스팅 비용 별도; DB/실서비스 변경 금지 | 중복·재개·취소 포함 20개 시나리오; Windows/권한 검증 |

모든 실행·설치·실기기·고객 자료·유료 호출·상업권 종속물 전수 검토 NOT_RUN. 시간·품질·비용 절감 UNMEASURED. 연구 표본/우선순위·가격은 제안/추정, 출시 HOLD. 기존 기록 보존, 다른 브랜치 및 제품/CI/배포/권한 수정 없음. [일간](2027-01/DAILY.md#daily-2027-01-01).


## 2027-01-02 — 기존 후보 보강 (신규 SKU 0)

|기존 후보|원본·조사일|고객|납품물|가격·기간·난이도 추정|권리/위험|차별화·필수 검증|
|---|---|---|---|---|---|---|
| DEV-01 기존 코드·보안 감사 보강 | https://github.com/google/osv-scanner · 2027-01-02 | 소형 개발팀·SaaS | 오프라인 의존성 목록·취약 버전 근거·우선순위 보고서 | 5~15만원 / 1~2일 / 중 | Apache-2.0 고지/NOTICE·OSV 데이터 권리 및 최신성; 고객 소스 미전송 | 합성 npm/pip lockfile 20개, 정답·미탐·오탐·DB 일자·네트워크 무전송 검증; 실제 악용 가능성 단정 금지 |
| 기존 로컬 모델 적합성/AI 환경 진단 보강 | https://github.com/AlexsJones/llmfit · 2027-01-02 | 개인 개발자·소형 AX팀 | 장비 사양별 모델·양자화 추천표와 RAM/VRAM·호환성 위험 보고 | 5~15만원 / 1~2일 / 중 | MIT 고지·개별 모델 라이선스/런타임 별도; 자동 다운로드·벤치 공유 금지 | 동일 사양 10개 후보 예측 vs 기존 승인된 로컬 실측; 잘못된 적합 판정 및 실패 원인 표시 |
| WEB-01/DEV-06 기존 UI 회귀검수 보강 | https://github.com/antithesishq/bombadil · 2027-01-02 | 웹 제작사·SaaS | 자체/허가된 화면 상태전이 20개 검수 명세·재현 근거 보고서 | 6~18만원 / 2~3일 / 중상 | MIT 고지·브라우저/종속물 권리; Windows 지원 미확인; 판매 HOLD | 기존 고정 스크립트 vs 속성기반, 오류 검출·최소 재현·오탐·소요시간 비교; 원본 수정 없음 |

추정/제안, 실행·판매·권리 전수 NOT_RUN. [일간](2027-01/DAILY.md#daily-2027-01-02).
