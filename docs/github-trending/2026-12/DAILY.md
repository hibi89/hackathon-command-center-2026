# GitHub 일간 트렌드·크몽 상품 후보 — 2026년 12월

> 저장 범위: `github-trending-daily` 브랜치. 공식 GitHub Trending의 순위·오늘 증가량과 외부 서비스 집계를 혼동하지 않는다. 시장가격·실제 판매·제작 기간은 추정/미검증. 고객 자료·비공개 코드 미포함.

## 2026-12-01~03 이전 보고 복원 (대화 보고 기준, 12/04 독립 재측정 아님)

- **2026-12-01**: 공식 일간 TOP20 접근 실패. 외부 Trending Repos가 16개 저장소를 표시. 주요 조사: Claude-BugHunter, superpowers, firecrawl, autoclip, CLI-Anything, diagram-design. TrendRepo에서 LeanREA(경량 역공학), Unslop Anything(UI 개선) 관찰; 이 둘의 정확한 원본 GitHub URL/LICENSE 미확인으로 연구 후보·도입 HOLD. OpenGame은 공개 저장소 링크 확인. 기존 상품 중복 등록 금지. 원격 GitHub 저장은 당시 PENDING.
- **2026-12-02**: 공식 일간 접근 실패. 이전 회차 보고의 외부 집계: 16개 프로젝트, 표시 스타 증가 합계 10,386. diagram-design의 54종 다이어그램 표기 관찰, 클라라 등 예비 검색 후보는 README/LICENSE 미확인. 원격 GitHub 저장 당시 PENDING.
- **2026-12-03**: 공식 일간 접근 실패. 이전 회차 보고의 외부 집계: 16개 프로젝트, 표시 스타 증가 합계 9,686. Chrome DevTools MCP·CUA Agent Kit를 브라우저/반복 자동화 연구 후보로 검토. 실제 제품 통합 및 독립 성능 측정 NOT_RUN. 원격 GitHub 저장 당시 PENDING.

> 위 3일은 이 채팅에 보존된 이전 보고의 **요약 복원**이며 날짜별 독립 재검증이나 정확한 공식 TOP20 복구가 아니다. 오늘 작성한 기록을 과거 자동화 실행의 성공 증거로 사용하지 않는다.

## 2026-12-04 — DAILY-2026-12-04 (07:09 KST 시작)

### 1. 자료 접근·기준 시각
- 공식 일간: https://github.com/trending?since=daily → 웹 열람 Internal Error; 공식 순위 및 17~20위 확인 불가.
- 외부 출처 A: https://trending.ddewhurst.com/ → 2026-12-03 20:00 UTC 차트(**12/04 05:00 KST**); 16개 표시, 합계 **+9,617 stars today**, 해당 사이트의 증가량 정렬이며 GitHub 공식 일간 순위가 아님.
- 외부 출처 B: https://www.trendrepo.dev/ → 2026-12-03 21:20 UTC(**12/04 06:20 KST**) 갱신, Above Pace 정렬; 출처 A와 동일한 지표/표본이 아니므로 합산·통합 순위 금지.
- 다른 외부 참고: https://topgit.dev/trending/daily 는 표시 갱신 시각 12/03 05:20 UTC로 상대적으로 오래된 스냅샷이므로 12/04 집계로 채택하지 않음.

### 2. 외부 출처 A 표시 전 16개 (순위·증가량을 GitHub 공식으로 주장하지 않음)

| 외부 순위 | 저장소 | 스타 증가 표시 |
|---:|---|---:|
| 1 | [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | +1,418 |
| 2 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | +969 |
| 3 | [obra/superpowers](https://github.com/obra/superpowers) | +906 |
| 4 | [XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3) | +834 |
| 5 | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | +761 |
| 6 | [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | +702 |
| 7 | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | +687 |
| 8 | [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | +588 |
| 9 | [jingyaogong/minimind](https://github.com/jingyaogong/minimind) | +512 |
| 10 | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | +493 |
| 11 | [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) | +448 |
| 12 | [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | +399 |
| 13 | [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre) | +366 |
| 14 | [cursor/plugins](https://github.com/cursor/plugins) | +287 |
| 15 | [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | +128 |
| 16 | [nginx/nginx](https://github.com/nginx/nginx) | +119 |
| 17~20 | **미표시 — 미확인** | 미확인 |

지난 12/03 보고 외부 TOP5 중 Claude-BugHunter·firecrawl·superpowers·diagram-design·AutoClip은 오늘도 상위권. 인기 지속은 실제 기능 개선이나 구매 수요를 증명하지 않음.

### 3. 추가 독립 검색·원본 확인
- GitHub 저장소 검색: 코딩 에이전트, UI 회귀, CLI 자동화, 오프라인 문서, 로컬 LLM, 보안 스킬, Excel 정리, 자막 등 **8개 분야**. 검색당 최대 4건만 확인했으므로 해당 분야 전체 개수·신규 여부를 대표하지 않음. 검색 키워드/저장소 이름만으로 기능이나 상업권을 확정하지 않음.
- [Continuum-AI-Corp/OrcaRouter-Lite](https://github.com/Continuum-AI-Corp/OrcaRouter-Lite): 원본 GitHub 저장소·README·API MIT 표시 확인. README 기준 AI 코딩 도구 API 지출·예산 제한, 로컬/자체 호스팅 라우터. 기존 **AI-03 API 비용 모니터링**의 참고 후보; 신규 독립 SKU 아님. TrendRepo 외부 사이트 Today's +366(별개 갱신 기준). 고객 API 키 보호·외부 호출·서비스 조건·Windows 실행 검증 필요.
- [pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers): 원본 GitHub 저장소·README·API MIT 표시 확인. GitHub Actions의 iOS/Android 에뮬레이터 병렬 AI 앱 테스트 연구용. 기존 웹 품질검사나 제품 P2 검증 연구, **로컬 Windows EXE용 즉시 납품 상품 아님**. 실제 실행·비용·권한은 미검증.
- [wrong-nebula/forma](https://github.com/wrong-nebula/forma): GitHub API에 2026-12-02 생성·GPL-3.0 표시, README/실행 미검증. 설명상 Rust 기반 헤드리스 3D 엔진·CLI/MCP. 저사양 Windows·상업 EXE 재배포 검증 전 **도입 HOLD**. TrendRepo의 표시 +2,492는 12/04 별도 시간·정렬 지표, 다른 표와 혼용하지 않음.
- 기존 검증 재확인: [diagram-design](https://github.com/cathrynlavery/diagram-design)의 README는 **54종**, GitHub API MIT 표시 확인; [CLI-Anything](https://github.com/HKUDS/CLI-Anything)의 LICENSE 앞부분 Apache-2.0 및 GitHub API SPDX 확인; [autoclip](https://github.com/zhouxiaoka/autoclip)의 LICENSE 원문 MIT 확인. **종속 라이선스·실제 EXE 실행·실상품 상업 재배포 체인은 미감사.**
- 기존 정확 원본 미확인 LeanREA/Unslop Anything: 오늘 새 사실 없음. 정확한 원본 주소 검증 전 판매 코드 도입 금지.

### 4. 크몽용 독립 판매 상품 우선 비교 TOP3 (가격·기간 **과거 원장 추정**, 신규 시장 조사 아님)

| 순위 | 독립 납품 목적 | 참고 기술 | 기준가 추정 | 기준가의 10% 산술 가격 | 제작 가설·핵심 조건 |
|---:|---|---|---|---|---|
| 1 | 기술 구성도·업무 흐름 시각화 | diagram-design | 5만~20만원 | 5천~2만원 | 1~2일 추정. 소량 제작 한정, 폰트·SVG·저작권·정확성 검증 |
| 2 | 허가된 웹사이트 품질 보고서 | Chrome DevTools MCP, modern-web-guidance | 7만~30만원 | 7천~3만원 | 1~4일 추정. 대상 사이트 허가·실브라우저·증거·개인정보 |
| 3 | 로컬 CSV/Excel 데이터 정리 | 기존 DATA-01·파이썬 로컬 처리 | 6만~40만원 | 6천~4만원 | 1~3일 추정. 파일 무손실·정확한 산식·실 Windows EXE |

가격의 10%는 사용자 사업 전략에 따른 **산술 시뮬레이션**일 뿐 크몽 최저 등록 금액·수수료·수익성·고객 지원 시간을 조사/확정한 값이 아님. 최소 판매 단위에 맞춰 작업량/수정 횟수 제한이 필수. 기존 30개 마스터 중 상품 ID가 존재하면 중복 신규 등록하지 않는다.

### 5. 기존 프로젝트 연계·상태
- FFAX/REA_WEB: Chrome DevTools MCP는 **P2 브라우저 품질 보완 연구**; 대체 확정 아님.
- SOVIA: Claude-BugHunter 보안 점검 절차 참고; 고객 승인·오탐 통제 필수.
- IAE_dev/HAE: superpowers/CLI-Anything의 절차·반복 업무 연계 연구.
- DBVORA/EAI: diagram-design 결과 시각화 연구. AutoClip은 별도 쇼츠·자막 납품 후보.
- 중앙 기존 **독립 30개 상품 후보** + 기본 **69개 조사 저장소**는 그대로 유지. 과거 16개 1차 선정은 예비 선별이며 현재 실제 판매·검증된 16개를 뜻하지 않음. 오늘 신규 독립 판매 SKU는 **0개 확정**, 기술 보완/연구 3개.
- 제품 코드 수정, 설치, CI/E2E 실행, 판매 게시, 배포, 권한/유료 서비스 변경: **NOT_RUN**.
- 원본/독립 보안 검증 및 실제 Windows 납품 시험은 미래 별도 작업이며 이번 조사로 구현완료/검증완료를 올리지 않음.

### 6. 근거
- 외부 시각·수치: https://trending.ddewhurst.com/ (12/03 20:00 UTC), https://www.trendrepo.dev/ (12/03 21:20 UTC)
- 원본 API/README/LICENSE: 위 GitHub 링크의 `README.md`/`LICENSE` 및 repo metadata; 개별 명시는 12/04 조회 결과.
- 최신 원격 정본: `github-trending-daily`의 해당 파일; 중앙 `kmong-productization` 30개 마스터는 **읽기 전용**.

## 2026-12-05 — DAILY-2026-12-05 / 프로젝트 연계표 이관 보완 (10:05 KST 대화 기준)

> **기록 범위:** 12/05 일간 ChatGPT 조사에서 제안한 ‘기존 프로젝트 연계’와 핵심 기술 분석을 GitHub 원장에 누락 없이 보관하기 위한 보완. 오늘 공식 Trending TOP20·외부 순위·시장 가격 등을 이 작업에서 재조사하지 않았으므로 **해당 전체 12/05 일간 순위/조사는 여전히 PARTIAL**. 이 기록은 새로 검증된 공식 순위나 실제 제품 기술 도입 증거가 아니다.

- **별도 누적 연계 원장:** [TECH_PROJECT_LINKAGE.md](../TECH_PROJECT_LINKAGE.md)의 `2026-12-05` 섹션에 해총, HAE·LA, SOVIA, DBVORA, REA_WEB·FFAX, KIC, PayPal, UGREEN, candle_scraper, MLA·EAI, IAE_dev와 REQ Evidence Auditor 상세 분석 연계까지 기록했다. 12/04 대화 보고 연계표도 같은 원장에 복원했다.
- **주요 비교시험 후보:** [Microsoft Waza](https://github.com/microsoft/waza) (SWU/AI 실행 검증 근거), [GroundGraph](https://github.com/kyanosq/groundgraph) (REQ·코드·테스트 관계 그래프), [DevWorkflow](https://github.com/programinglive/dev-workflow) (개발 절차·체크포인트). 실제 각 제품 최신 HEAD와의 구현 비교, Windows 실행, 효율 실측, 상업 배포 권리/NOTICE/종속물 검사는 **NOT_RUN**.
- **원본 존재 확인:** 위 3개 GitHub 저장소의 API 메타데이터만 12/05 재조회. SPDX 표시는 Waza MIT, GroundGraph Apache-2.0, DevWorkflow MIT이며 이는 LICENSE 전문·종속물 법적 감사 완료를 의미하지 않는다. 실제 도입은 **HOLD/비교시험 후보**다.
- **상품화 상태:** 기존 상품군 유지, 연계 기록으로 신규 SKU·구현 완료·검증 완료·유료 서비스·고객 자료 처리·배포·권한 변경 없음.



### 12/04 대화 보고 추가 관측 — 09:00 KST 별도 스냅샷 (과거 원문 이관)

기존 05:00 KST 자료의 16건·+9,617과 달리, 사용자 제공 09:00 KST 보고서의 외부 Trending Repos는 16건·**+9,603**으로 기재됐다. **서로 다른 조회시각의 외부 관측**을 모두 보존하고 공식 GitHub 일간 순위로 취급하지 않는다. 원격 재측정 NOT_RUN.

| 순번 | 원본 저장소 | 당시 증가 표시 |
|---:|---|---:|
| 1 | https://github.com/elementalsouls/Claude-BugHunter | +1,422 |
| 2 | https://github.com/firecrawl/firecrawl | +966 |
| 3 | https://github.com/obra/superpowers | +904 |
| 4 | https://github.com/XiaoYouChR/Ghost-Downloader-3 | +833 |
| 5 | https://github.com/cathrynlavery/diagram-design | +759 |
| 6 | https://github.com/zhouxiaoka/autoclip | +694 |
| 7 | https://github.com/mvanhorn/last30days-skill | +689 |
| 8 | https://github.com/HKUDS/CLI-Anything | +585 |
| 9 | https://github.com/jingyaogong/minimind | +513 |
| 10 | https://github.com/google-labs-code/stitch-skills | +490 |
| 11 | https://github.com/toeverything/AFFiNE | +446 |
| 12 | https://github.com/mjmirza/app-store-compliance | +402 |
| 13 | https://github.com/Tracer-Cloud/opensre | +365 |
| 14 | https://github.com/cursor/plugins | +290 |
| 15 | https://github.com/openvinotoolkit/openvino | +126 |
| 16 | https://github.com/nginx/nginx | +119 |

동일한 12/04 대화 보고에서 TrendRepo의 별도 기준 09:20 KST 집계는 forma +2,939; Lyra +486; lily +381; OrcaRouter-Lite +371; g1-multiline-research +333; douban-backup +283; Darner +377; agy-fast +330; FreeHand +573으로 표기됐다. 두 외부 출처의 수치는 합산하지 않는다.

해당 시각의 상품화 TOP3 제안은 웹사이트 종합 진단 7.5만~22.5만원, 코드·SQL 구조 시각화 12.5만원, AI API 사용료 관리 10만원이다. 모두 가격 추정·수요 및 상업권 미확인, 중복 신규 SKU 없음. 프로젝트 연계표는 TECH_PROJECT_LINKAGE.md 2026-12-04 섹션 참조.


### 대화 원문에서 복원한 12/05 외부 일간 목록 (09:00 KST 당시 보고, 재조회 아님)

당시 보고서에서는 공식 Trending 접속 실패, TrendRepo 접속 실패, Trending Repos 외부 집계 10건, **표시 스타 증가 합계 +2,183**으로 기재했다. 이번 이관에서 외부 조회 및 원본 10개별 README/LICENSE·릴리스 검증 NOT_RUN.

| 외부 순위 | GitHub 원본 저장소 | 당시 Today 표시 | 당시 총 스타 표시 |
|---:|---|---:|---:|
| 1 | https://github.com/mattpocock/skills | +694 | 339,511 |
| 2 | https://github.com/andrewyng/openworker | +297 | 20,401 |
| 3 | https://github.com/cursor/plugins | +279 | 21,645 |
| 4 | https://github.com/thesysdev/openui | +231 | 17,167 |
| 5 | https://github.com/TauricResearch/TradingAgents | +215 | 125,083 |
| 6 | https://github.com/ChromeDevTools/chrome-devtools-mcp | +158 | 60,596 |
| 7 | https://github.com/ravindu644/Droidspaces-OSS | +135 | 3,067 |
| 8 | https://github.com/Infisical/infisical | +66 | 31,341 |
| 9 | https://github.com/Universidade-Livre/ciencia-da-computacao | +59 | 21,302 |
| 10 | https://github.com/bitcoin/bitcoin | +49 | 91,018 |

당시 분류: skills(개발 스킬), openworker(세부 기능 미확인), cursor/plugins(개발 플러그인), openui(생성형 UI), TradingAgents(금융 연구), chrome-devtools-mcp(브라우저 진단), Droidspaces-OSS(Android/Linux 환경), Infisical(비밀정보 관리), ciencia-da-computacao(컴퓨터공학 교육), Bitcoin(블록체인 연구). 정확 스타 수치는 **당시 보고에 실린 값**이며 현재 재검증 결과가 아니다.

#### 순위 밖 핵심 발견 및 기존 프로젝트 연계
- [Microsoft Waza](https://github.com/microsoft/waza): 에이전트 실행·스킬의 반복 평가 근거 관리 연구; 해총·HAE/LA·MLA/EAI 대상으로 합성 시나리오 10개 비교시험 제안. 당시 보고에 v0.42.2(12/02)로 기재, 이번 릴리스 재확인 NOT_RUN.
- [GroundGraph](https://github.com/kyanosq/groundgraph): 코드·요구사항·테스트 관계 그래프 연구; DBVORA·REQ Evidence Auditor·KIC에 적용 가능성, 합성 REQ 20개 관계 검증 제안.
- [DevWorkflow](https://github.com/programinglive/dev-workflow): 로컬 개발 절차·증거·체크포인트 연구; 기존 해총 SWU 정책 대체 없이 부분 비교 제안.
- 기타 보조 연구 후보: [CodeGraph](https://github.com/codegraph-ai/CodeGraph), [CodeGraph MCP](https://github.com/StarQuant/codegraph-mcp), [Atlas](https://github.com/yoavkozokabab-blip/atlas-repo), [Adaptive AI Orchestrator](https://github.com/1Dhiraj/adaptive-ai-orchestrator). 정확 라이선스 원문·Windows 실기기·고객 재배포 체인 NOT_RUN.

#### 당시 크몽 상품화 TOP3 (추정, 신규 판매 확정 아님)
- 코드·SQL 구조 시각화: 제안가 12.5만원, 2~4일 추정.
- AI 개발환경·스킬 구성: 제안가 6만~10만원, 1~3일 추정.
- 웹사이트 종합 진단: 제안가 7.5만~22.5만원, 1~4일 추정. 기존 AX Web Inspector 보완 기술 참고.

기술→기존 프로젝트의 상세 12행은 [TECH_PROJECT_LINKAGE.md](../TECH_PROJECT_LINKAGE.md)에 보존. 당시 12/05 보고서에서 전재한 역사적 관측으로, 실제 GitHub 자동저장·상업배포·구현 완료·검증 완료를 뜻하지 않는다.


## DAILY-2026-12-17

> 관측 기준: 2026-12-17 외부 일간 보드. 아래 외부 증가는 각 사이트의 자체 관측치이며 GitHub 공식 Trending 순위·증가량과 구분한다. 저장 전 브랜치 HEAD는 ccca55ddb82f81f95aaa3106856f75d76e61e948, 이 파일 blob은 3b03fec4262d15d8a52cfb593cafa0ccbb61b82e였다.

### 1. 공식 GitHub Trending 상태

공식 주소 https://github.com/trending?since=daily 를 열었으나 웹 조회 도구가 Internal Error를 반환했다. **공식 순위와 공식 stars today는 미확인**이며, 외부 보드 값을 공식 순위로 대체하지 않는다.

### 2. 외부 일간 추적기 A — Trending Repos

[Trending Repos](https://trending.ddewhurst.com/)는 화면에 2026-12-17 00:00 UTC(09:00 KST) 갱신, 12개 저장소, 합계 +10,066을 표시했다. 이 사이트의 1~12위만 보존하며 13~20위는 표시되지 않았다.

| 표시 순위 | 원본 저장소 | 사이트 표시 오늘 증가 | 사이트 표시 총 스타 | README 기준 핵심 기능 | 루트 라이선스 | 최신 커밋(짧은 SHA) |
|---:|---|---:|---:|---|---|---|
| 1 | [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | +2,614 | 17,896 | 자율 red-team 보안 평가 에이전트 | Apache-2.0 | 42c3488 |
| 2 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | +2,118 | 108,529 | HTML/웹 장면을 영상으로 렌더링하는 프레임워크 | Apache-2.0 | f3dff1b |
| 3 | [mattpocock/skills](https://github.com/mattpocock/skills) | +1,313 | 349,556 | 코딩 에이전트용 스킬·개발 절차 | MIT | 0cf239c |
| 4 | [horizon-rust/horizon](https://github.com/horizon-rust/horizon) | +1,040 | 14,806 | Rust 기반 게임 클라이언트 재구현 | LGPL-3.0 | 466a537 |
| 5 | [danieldaeschle/rusty-teams](https://github.com/danieldaeschle/rusty-teams) | +825 | 2,597 | Rust 네이티브 채팅 클라이언트 | MIT | 70533cc |
| 6 | [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | +753 | 71,256 | Claude Code 에이전트·명령·스킬 운영 예시 | MIT | cee187a |
| 7 | [openai/plugins](https://github.com/openai/plugins) | +620 | 10,068 | 플러그인·도구 연결 예제 | 루트 LICENSE 조회 404 |
| 8 | [Zaneris/passenger](https://github.com/Zaneris/passenger) | +523 | 1,883 | .NET 개발용 디버거·프로파일러·IDE | MIT | c2b57fa |
| 9 | [jamwithai/production-agentic-rag-course](https://github.com/jamwithai/production-agentic-rag-course) | +173 | 10,883 | BM25·하이브리드 검색·Agentic RAG 실습 과정 | MIT | 424a0eb |
| 10 | [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | +48 | 40,477 | 의존성·취약점·IaC·비밀정보·라이선스 검사 | Apache-2.0 | cad0835 |
| 11 | [gofiber/fiber](https://github.com/gofiber/fiber) | +33 | 40,667 | Go용 고성능 웹 프레임워크 | MIT | 1c96e07 |
| 12 | [vllm-project/vllm-ascend](https://github.com/vllm-project/vllm-ascend) | +6 | 3,357 | Ascend 가속기용 vLLM 지원 | Apache-2.0 | fdc6fdf |

위 12개는 개별 README와 루트 LICENSE를 조회했고 최신 커밋 식별자를 확인했다. OpenAI Plugins는 README는 확인했으나 루트 LICENSE 경로가 404였다. 종속 라이선스·상표·데이터/모델 권리·전체 최신 릴리스·Windows 설치 및 실행은 별도 검증하지 않았다.

### 3. 외부 일간 추적기 B — GitHub Trending Rank Radar

[GitHub Trending Rank Radar](https://zhuikan.com/b/daily)는 2026-12-17 Daily Growth 보드를 표시했다. 사이트 설명은 UTC 02:00/14:00 스냅샷을 사용한다고 안내하며, 현재는 스냅샷이 누적 중이고 성장 순위에 최소 2일 자료가 필요하다는 경고를 표시했다. 아래 수치는 첫 추적기와 관측 창이 달라 직접 비교·합산하지 않는다. 두 번째 표의 모든 프로젝트에 README/LICENSE/최신 커밋 검증을 수행한 것은 아니다.

| 보드 순위 | 저장소 | 표시 증가 |
|---:|---|---:|
| 1 | walidboulanouar/freefall | +3,835 |
| 2 | stablyai/orca | +1,678 |
| 3 | wrong-nebula/forma | +1,046 |
| 4 | ccch1mneyyy/dsh-Go | +889 |
| 5 | morluto/rea | +826 |
| 6 | pingdotgg/t3code | +742 |
| 7 | heygen-com/hyperframes | +558 |
| 8 | DietrichGebert/ponytail | +527 |
| 9 | gelenmedya/rustyfiles | +522 |
| 10 | BitterSecurity/Decepticon | +513 |
| 11 | wrong-nebula/sculta | +506 |
| 12 | Panniantong/Agent-Reach | +455 |
| 13 | Ray-lea/Argus | +452 |
| 14 | Hithink-Tech-Org/Financial-API | +450 |
| 15 | openai/plugins | +440 |
| 16 | shanraisshan/claude-code-best-practice | +428 |
| 17 | mattpocock/skills | +425 |
| 18 | magnitudedev/magnitude | +425 |
| 19 | BaaRai/ARTEX | +421 |
| 20 | LewisOrton/tailremote | +421 |

### 4. 추가 후보 및 개별 원본 확인

두 번째 보드에서 올라온 일부 후보를 GitHub 원본으로 추가 확인했다. 이들은 두 외부 순위표의 값과 섞지 않았다.

| 저장소 | 원본 확인 | 초기 판단 |
|---|---|---|
| [stablyai/orca](https://github.com/stablyai/orca) | README·MIT LICENSE·최신 커밋 355d05a 확인; 데스크톱 에이전트/봇과 자동화 기능 설명 | 에이전트 운영 구조 비교 연구. 제품 채택·실행은 NOT_RUN |
| [pingdotgg/t3code](https://github.com/pingdotgg/t3code) | README·MIT LICENSE·최신 커밋 51c6141 확인; 코딩 에이전트 원격 제어 제품 | 사용자 승인·원격 제어 경계를 읽기 전용 비교. 채택은 NOT_RUN |
| [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | README·MIT LICENSE·최신 커밋 3bf3f00 확인; 여러 웹·소셜 플랫폼의 검색·열람을 에이전트에 연결 | 공개 자료 조사 구조 참고. 사이트 약관·접근권한 검증 전 크롤링·실행 보류 |
| [storytold/craft-anything](https://github.com/storytold/craft-anything) | README·최신 커밋 dccc31a 확인; 루트 LICENSE 조회 결과 없음 | 웹·앱·게임을 분석해 clean-room 방식으로 재구현한다는 설명. 지식재산·라이선스 검토 전 도입 및 상품화 보류 |
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | README·GPL-3.0 LICENSE·최신 커밋 bdf8553 확인 | 소형 Rust 3D 모델링 엔진. 상업 재배포 의무 및 제품 적합성 검토 전 보류 |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | README·MIT LICENSE·최신 커밋 4ddb9ab 확인; README 플랫폼 표시는 macOS 14+, 최근 커밋 메시지는 Linux/Windows 수정도 언급 | 실제 Windows 지원 수준이 불명확하고 현 PC 실행은 NOT_RUN. 도입 후보로 계산하지 않음 |
| [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) | README e051615, Apache-2.0 LICENSE 334d9b, 최신 커밋 60d84a6 확인; GPU·RAM·SSD에 오픈 모델 추론을 분산한다는 설명 | 로컬 추론 비교 연구 후보. 하드웨어 적합성·성능은 NOT_RUN |

Rank Radar의 wrong-nebula/forma 경로에서는 README와 LICENSE를 가져오지 못했다. wrong-nebula/sculta는 별도 원본으로 확인됐으나 forma와의 관계는 미확인이라 동일 프로젝트로 합치거나 별개 채택 후보로 확정하지 않는다. magnitudedev/magnitude는 README·Apache-2.0 LICENSE·최신 커밋을 확인해 로컬 추론 비교 후보로 기록했다.

### 5. 최근 저장소 검색 — 8개 분야

최근 생성 저장소 검색을 에이전트 오케스트레이션, MCP 도구, 개발 워크플로, 역공학, 보안 스캐너, 금융 데이터, UI/디자인, 로컬 추론의 8개 분야로 실행했다. 각 검색은 상위 최대 3건만 받았고 역공학 검색은 결과 0건이었다. 나머지는 후보 이름이 반환됐지만 이번 보고의 핵심 목록으로 채택할 수준의 README/LICENSE/최근 커밋 검증은 하지 않았다. 검색 결과는 해당 분야 전체를 대표하지 않는다.

### 6. 제품 후보와 기존 프로젝트 연계

**독립 크몽 상품 TOP3 검토(가격·기간은 초기 추정, 수요 조사 아님):**

1. **웹 기반 제품 소개 영상 제작** — HyperFrames로 제품 UI·화면을 30~60초 MP4로 구성. 기준가 10만~20만원, 1~2일, 난이도 중(추정). 기존 AutoClip 쇼츠·자막 편집과 입력물/납품물이 달라 별도 후보로 검토한다. HyperFrames 루트 Apache-2.0 확인; 폰트·이미지·음원·전이효과·종속물·Windows 렌더링은 NOT_RUN. 이번에는 아이디어로만 기록하고 등록하지 않는다.
2. **오픈소스 의존성·라이선스 사전 점검 보고서** — Trivy로 SBOM·취약점·라이선스 경고를 정리. 기준가 7만~15만원, 1~2일, 난이도 중(추정). 기존 코드 보안감사 상품과 중복될 수 있어 별도 SKU 대신 기능 보강 가능성을 먼저 검토한다. Apache-2.0 확인; 실제 스캔·오탐·고지·고객 코드 처리 규칙은 NOT_RUN.
3. **RAG 검색 품질·근거 연결 점검** — BM25와 하이브리드/Agentic RAG 구조를 참고해 테스트 질의와 근거표를 납품하는 후보. 기준가 15만~35만원, 2~4일, 난이도 중상(추정). 기존 AI 자동화와 중복 가능하고 원본 과정은 Docker Compose/OpenSearch 등 종속성이 있어 현재 환경 적합성·수요 검증 전 보류. MIT LICENSE 확인; 실행은 NOT_RUN.

- **상위 연구 우선순위:** Trivy는 공개 가능한 합성 프로젝트를 대상으로 릴리스 전 읽기 전용 보안 점검 비교, HyperFrames는 자체 제품 소개 자료 한 편 렌더 시간·한글·품질 비교, agentic RAG는 코드 없이 README/아키텍처 검토. 실제 실행·도입·판매 등록은 하지 않았다.
- **신규 판매 SKU 확정: 0건.** HyperFrames 후보만 PRODUCT_IDEAS.md에 연구 아이디어로 추가하고, 기존 제품 목록·중앙 원장·제품 코드·가격은 변경하지 않는다.
- 전체 기술→프로젝트 제안과 검증 상태는 TECH_PROJECT_LINKAGE.md의 2026-12-17 섹션, 신규 repo 이력은 RESEARCH_HISTORY_INDEX.md의 2026-12-17 섹션을 참조한다. 추가 원본 개별 확인 결과는 위 4절, 공개 표시 증가값은 각 추적기 링크에서 확인할 수 있다.

### 7. 검증·한계

- 공식 GitHub Trending 순위: **미확인**(웹 조회 Internal Error).
- 대체 순위: 외부 추적기 2곳, 서로 다른 관측 창으로 분리 기록.
- README/LICENSE/최신 커밋: 첫 보드 12개 개별 확인; 두 번째 보드 추가 후보 7개 확인(README/LICENSE 결과가 없는 forma/magnitude는 제외 또는 미확인).
- 8개 분야 검색: 수행, 상위 3개 결과만 확인; 검색색인·쿼리 한계로 전수 목록 아님.
- 실제 Windows 실기기·제품 HEAD 비교·라이선스 종속물/상업 재배포·렌더링 품질·시장 가격/수요·고객 데이터 처리는 **NOT_RUN**.
- 지난 저장 보고와의 세부 순위 증감 비교는 자료의 날짜/관측창 차이가 커 수행하지 않음.


## 2026-12-18 — DAILY-2026-12-18 (약 10:00 KST 관찰)

### 사실: 공식 및 외부 순위
- 공식 https://github.com/trending?since=daily : 웹 Internal Error, 공식 1~20위·증가 모두 미확인. 장애 원인 미확인, 우회 없음.
- A https://trending.ddewhurst.com/ : 12/18 00:00 UTC = 09:00 KST, GitHub Trending 표본/공개 API, stars today 정렬 11개 +8,143. 공식 순위 아님. 원본 README·LICENSE 앞부분(404 별도)·최근 commit SHA는 11개 조회. 릴리스 전수 미확인.

| 외부 A 순위 | 원본 URL | Today | 총 stars | 기능/사례 | LICENSE | 최근 commit |
|---:|---|---:|---:|---|---|---|
| 1 | [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | +1419 | 19156 | 허가 범위 보안 평가 연구 | Apache-2.0 | 9cea3bb |
| 2 | [mattpocock/skills](https://github.com/mattpocock/skills) | +1347 | 350823 | 코딩 에이전트 개발 절차 | MIT | 61703f8 |
| 3 | [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | +1265 | 72484 | 개발 에이전트 운용 예시 | MIT | cee187a |
| 4 | [openai/plugins](https://github.com/openai/plugins) | +1248 | 11216 | Codex 플러그인 계약 예제 | 미확인(루트 LICENSE 404) | 9eb71b6 |
| 5 | [danieldaeschle/rusty-teams](https://github.com/danieldaeschle/rusty-teams) | +670 | 3053 | Rust 기반 Teams 클라이언트 | MIT | 859f66f |
| 6 | [obra/superpowers](https://github.com/obra/superpowers) | +571 | 339774 | 개발 스킬·방법론 | MIT | 522986d |
| 7 | [Zaneris/passenger](https://github.com/Zaneris/passenger) | +386 | 2150 | .NET IDE·디버깅·프로파일링 | MIT | eb496c0 |
| 8 | [gofiber/fiber](https://github.com/gofiber/fiber) | +385 | 40964 | Go 웹 API 프레임워크 | MIT | fe1ad30 |
| 9 | [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | +369 | 40801 | SBOM·의존성·설정 검사 | Apache-2.0 | ec07ddd |
| 10 | [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | +265 | 5937 | Gemini API/SDK 스킬 | Apache-2.0 | 32f0a3c |
| 11 | [commaai/openpilot](https://github.com/commaai/openpilot) | +218 | 65303 | 차량 운전자 보조 연구 | MIT 문구 | 7b463c9 |

- B https://trendrepo.dev/ : 12/17 23:33 UTC = 12/18 08:33 KST. US Pacific 자정 이후 Today, Above Pace(전일 예상 속도 대비) 정렬. 독립 계산이며 A와 합산 금지. 아래 1~20은 보드 표시명; 원본 URL/README/LICENSE/commit을 검증하지 못한 B 단독 항목은 모두 미확인. 7d/30d는 일부 음수 표시로 별개 지표, 추정하지 않음.

| B 순위 | 표시명 | 총 stars | Today | Above pace |
|---:|---|---:|---:|---:|
| 1 | openset-llm | 1899 | 16 | 776 |
| 2 | writing-guide | 1246 | 864 | 642 |
| 3 | awesome-native-macosx-apps | 2623 | 722 | 615 |
| 4 | webrouter | 682 | -4 | 586 |
| 5 | MacOverseas | 493 | 493 | 493 |
| 6 | AutoRAG | 6339 | 12 | 461 |
| 7 | figure-guide | 654 | 480 | 377 |
| 8 | whitepaper | 19720 | 1 | 337 |
| 9 | sprix-sage-router | 1752 | 0 | 331 |
| 10 | open-science | 4080 | 1 | 330 |
| 11 | sonicloud_opensdk | 1248 | 0 | 330 |
| 12 | dramaclaw | 5585 | 3 | 326 |
| 13 | BrowserKitten | 1147 | 0 | 326 |
| 14 | kividb | 1310 | 1 | 325 |
| 15 | rune | 11284 | 372 | 322 |
| 16 | delivery-harness | 481 | 0 | 321 |
| 17 | mouse-sdk | 502 | 0 | 317 |
| 18 | USB-LiDAR-VL53L9 | 2008 | 309 | 297 |
| 19 | dscode | 412 | 0 | 272 |
| 20 | heym | 1534 | -4 | 246 |

- C https://zhuikan.com/b/daily/2026-12-17 : 독립 API snapshot 차분, 정규 시각 02/14 UTC = 11/23 KST. 12/17 날짜 보드 관찰: 1 freefall +7675, 2 dsh-Go +1891, 3 orca +1678, 4 hyperframes +1278, 5 sculta +1116. 12/18 표시 보드는 조회시각보다 늦은 정규 11시 snapshot 가능성이 있어 기준시각 확정 전 오늘 수치 채택하지 않음. forma/sculta 중복 가능성, 합산 금지. C는 A와 별도 표본, B와도 다른 방식. 나머지 C 순위 전수 검증 NOT_RUN.
- GitHub repository search 9개 쿼리: 최근 30일 생성(2026-11-18 이후) stars>100, coding agent MCP, code graph reverse engineering, workflow automation n8n, UI visual regression, agent testing security, local LLM CPU, data automation, 최근 push agent workflow. 상위 2~3건씩, 검색 도구 결과에 정확 생성일/스타 미포함. 웹 검색도 별도 수행. 모든 결과의 품질·보안·권리 확인을 뜻하지 않음.

### 분석: 공식 순위 밖 핵심 기술(공식 목록 자체는 미확인)
| 원본 URL | 시점/별 근거 | 라이선스 원문 앞부분 | 최근 commit | 기능·적합성·검증 |
|---|---|---|---|---|
| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 신규 30일 검색 결과; v3 전환(원본 README, 12/13 v3.0.0 외부 기록); 총/증가 미확인 | MIT 원문 일부; README MIT OR Apache-2.0 | 592e81e | Node 24.14+, Git, Windows x64 worker. 프로파일→격리 사본→출력/시간/메모리 비교. 기존 candle_scraper/DBVORA 병목 비교에 적합할 가능성. 실행 권한·원본 보호·반복 계측 필수. |
| [TN0123/one-shot-ui](https://github.com/TN0123/one-shot-ui) | 생성일/릴리스/스타 미확인 | MIT | b3f90a7 | Node/Playwright(캡처). 픽셀·간격·색·타이포 차이를 CSS 수정안으로 제시. REA_WEB/FFAX 자체 화면 3개 비교 후보. 권리·폰트·동적 영역·DPR 검증. |
| [Marker-Inc-Korea/AutoRAG](https://github.com/Marker-Inc-Korea/AutoRAG) | TrendRepo 6위: 총 6339, Today +12; 12/13 v2.17.5 외부 기록(원본 tag 열람 실패) | Apache-2.0 | df44efd | 로컬 우선/no-Docker CLI/MCP. MLA/EAI 문서 검색·인용, DBVORA 파일 인덱스 비교. 모델 없는 Lite 검색부터; 원격 relay/호스팅 모델 금지, 파서·저장소 권한·삭제 검증. |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 신규 30일 검색 결과; 12/17 v0.3.0 원본 릴리스 확인; Radar 12/17 총 21602, +7675 | MIT | 2a563a4 | macOS 14+ Apple silicon 중심, Windows MSI 미서명 preview. HAE/LA 승인 UI 연구, 실행·설치 보류. |
| [opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm) | TrendRepo 1위: 총 1899, Today +16, 34일 경과; v0.3.8 12/09 원본 릴리스 | MIT | e817f14 | Linux/WSL2, x86 AVX2/AVX-512, 모델별 2~8GB RAM 주장. Windows 네이티브 경로 미확인으로 HOLD; 모델 권리·실측 별도. |
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 신규 30일 검색; v0.4.7 12/14 원본 릴리스; Radar 12/17 총 30472, +1116 | GPL-3.0 | bdf8553 | Rust headless 3D CLI/MCP, Node 18+ 또는 native Windows. forma-3d→sculta-3d 전환 안내 있으나 외부 집계 중복 여부 미확인; 독립 CAD 연구, GPL 배포 의무 검토. |
| [SyzLord/Visual-Patch-Verification-Agent](https://github.com/SyzLord/Visual-Patch-Verification-Agent) | 신규 30일 검색 결과; 생성일/릴리스/스타 미확인 | 미확인(루트 LICENSE 404) | 2c37acf | 고정 빌드 Playwright, DOM/ROI 검증, SHA-256 HTML 보고. REA_WEB/FFAX 증거 구조 참고만; 라이선스 확인 전 코드 도입 금지. |
| [ahm0xc/ChainOS](https://github.com/ahm0xc/ChainOS) | 신규 30일 검색 결과; 생성일/릴리스/스타 미확인 | AGPL-3.0 | 3c3e7b1 | Node 22+ self-hosted workflow; HAE/IAE_dev 실행 계약과 n8n 대체 비교 가능성. AGPL 네트워크 소스 제공 의무 검토 전 보류. |
| [bizzono/aegis-graph](https://github.com/bizzono/aegis-graph) | 신규 30일 검색 결과; 생성일/릴리스/스타 미확인 | 비상업/유료 상업 이중 라이선스 | cfe0dd1 | WASM 코드 보호 연구. SOVIA/REA_WEB와 목적 차이, 상용 금지/권리 보류. 실행 요구사항 상세 미확인. |

- 12/17 기존 보고의 Freefall는 Windows 미확인; 이번 12/17 v0.3.0 릴리스 페이지에서 미서명 Windows preview 확인. 기존 Sculta의 forma 관계는 패키지 전환 안내까지 확인, 별 수치 중복 여부 미확인. Waza v0.42.5 (12/10 원본 README 표시)는 이전 v0.42.2 대비 후속 버전이므로 회귀평가 참고, 금일 별도 실행/라이선스 원문 재검증 NOT_RUN.
- 우선 비교 3: Fast Anything 합성 명령 5개 baseline/후보 결과 일치·시간·메모리; one-shot-ui 자체 권리 화면 3개 의도적 차이 검출; AutoRAG 합성 문서 20개 인용 정확도·네트워크 차단. 기존 개발 시간/비용 절감은 모두 UNMEASURED.

### 기존 프로젝트 연계(제안)
| 적용 프로젝트 | 기술 원본 URL | 활용 기능 | 판단 | 검증 상태 |
|---|---|---|---|---|
| candle_scraper·DBVORA | [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 합성 CSV·집계 명령의 실행시간/메모리/출력 동등성 비교 | 비교시험 우선; 실제 데이터/원본 수정 금지 | README·MIT 원문 일부·commit 확인; 실행/제품 HEAD 비교 NOT_RUN |
| REA_WEB·FFAX | [TN0123/one-shot-ui](https://github.com/TN0123/one-shot-ui) | 자체 화면 3개 시각 차이·CSS 수정 제안 | 비교시험 우선; 권리 확인된 기준 화면만 | README·MIT·commit 확인; 실행/제품 HEAD 비교 NOT_RUN |
| MLA·EAI·DBVORA | [Marker-Inc-Korea/AutoRAG](https://github.com/Marker-Inc-Korea/AutoRAG) | 로컬 문서 검색·출처 표시 및 색인 품질 | Lite/오프라인 비교시험 우선; 외부 연결 금지 | README·Apache-2.0·commit 확인; 실행/제품 HEAD 비교 NOT_RUN |
| HAE·LA·IAE_dev | [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | Windows preview 릴리스의 승인/음성 화면 UX 비교 | 12/17 v0.3.0 신규 근거; 미서명 설치 보류 | README·MIT·commit·release 확인; 실행/제품 HEAD 비교 NOT_RUN |
| MLA·EAI | [opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm) | CPU 추론 후보의 모델별 RAM·토큰 처리량 비교 | 네이티브 Windows 미확인으로 HOLD | README·MIT·commit·release 확인; 실행/제품 HEAD 비교 NOT_RUN |
| REA_WEB·FFAX | [SyzLord/Visual-Patch-Verification-Agent](https://github.com/SyzLord/Visual-Patch-Verification-Agent) | 고정 빌드 DOM/ROI·해시 기반 검증 보고 | 구조 참고; 라이선스 미확인 HOLD | README·commit 확인, LICENSE 404; 실행/제품 HEAD 비교 NOT_RUN |
| HAE·IAE_dev | [ahm0xc/ChainOS](https://github.com/ahm0xc/ChainOS) | 자체 호스팅 workflow 실행·검증 경계 비교 | AGPL 검토 전 HOLD | README·AGPL·commit 확인; 실행/제품 HEAD 비교 NOT_RUN |

전체 표: [TECH_PROJECT_LINKAGE.md](../TECH_PROJECT_LINKAGE.md). SOVIA/KIC/PayPal/UGREEN 등은 이전 연구 항목 보존, 오늘 새 연계 근거 부족으로 NO_CHANGE. 각 제품 최신 HEAD/실제 코드 비교 NOT_RUN.

### 독립 크몽/프리랜서 TOP3 (기존 제품 repo 없이 납품 가능한 기존 후보 보강)
| 기존 후보 보강 | 원본·관찰일 | 고객 | 납품물 | 가격/기간/난이도 추정 | 라이선스/위험 | 차별화·필수 검증 |
|---|---|---|---|---|---|---|
| WEB-04 기존 웹 UI 품질 감사 보강 | [TN0123/one-shot-ui](https://github.com/TN0123/one-shot-ui) · 2026-12-18 | 웹 제작사/소형 SaaS | 기준-실제 화면 차이표, PNG 증거, CSS 수정 우선순위 | 8만~30만원 / 2~4일 / 중 | MIT 고지·폰트/화면 권리·종속물 | 픽셀+레이아웃 수치; 3개 합성 화면, DPR·동적 영역·오탐 시험 |
| 코드 성능 진단 옵션(기존 코드/구조 감사에 병합; 별도 SKU 미확정) | [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) · 2026-12-18 | 소형 개발팀/업무 자동화 운영자 | 병목 프로파일, baseline/후보 측정표, 선택 diff/롤백 설명 | 12만~40만원 / 2~4일 / 중상 | MIT 또는 Apache-2.0 고지/NOTICE 해당 여부; 권한·종속물 | 동일 출력 및 반복 측정; 원본 변경 없이 합성 명령 5개, 회귀·메모리 검증 |
| AI-02 기존 AI 근거 검색 보강 | [Marker-Inc-Korea/AutoRAG](https://github.com/Marker-Inc-Korea/AutoRAG) · 2026-12-18 | 문서가 많은 소기업·개인 사업자 | 로컬 문서 검색 구성, 인용 리포트·설치/삭제 매뉴얼 | 15만~45만원 / 2~5일 / 중상 | Apache-2.0, NOTICE·파서·모델·원격 서비스 계약 | 모델 없는 로컬 검색부터; 합성 문서 20개, 정답 검색·권한·네트워크 차단·삭제 시험 |

신규 SKU 확정 0, 기존 30개 후보 및 69개 연구 이력 보존. 제품코드/CI/배포/권한/결제/설치/고객 자료 작업 없음. MIT/Apache 고지 및 종속성·모델 권리 검증, GPL/AGPL 배포 의무 검토 필요. 모든 실행·실측·실판매·시장가 검증 NOT_RUN.


## DAILY-2026-12-19

조회: 2026-12-19 10시대 KST. 공식 https://github.com/trending?since=daily : Internal Error / URL not accessible via this tool. 공식 1~20위 및 증가 미확인. 차단 원인 단정 금지.

### 사실 — 외부 A (공식 아님)
https://trending.ddewhurst.com/ : 12/19 09:00 KST (00:00 UTC), 13개, 표시 Today 스타 증가 기준 재정렬, 합계 6,888. GitHub Trending/API 활용하는 외부 출처.

| A 순위 | 원본 URL | Today 증가 | 총 스타 | 핵심 기능/사례 | LICENSE 원문 앞부분 | README | 최근 HEAD |
|---:|---|---:|---:|---|---|---|---|
| 1 | https://github.com/mattpocock/skills | +1243 | 352022 | 에이전트 스킬·개발 절차 | MIT | 확인 | 349eb10 |
| 2 | https://github.com/shanraisshan/claude-code-best-practice | +1184 | 73551 | 개발 에이전트 운용 가이드 | MIT | 확인 | 8836a53 |
| 3 | https://github.com/openai/plugins | +1136 | 11991 | Codex 플러그인 예제 | 미확인(루트 LICENSE 404) | 확인 | 9eb71b6 |
| 4 | https://github.com/commaai/openpilot | +719 | 65831 | 운전자 보조 시스템 | MIT | 확인 | 7b463c9 |
| 5 | https://github.com/google-gemini/gemini-skills | +718 | 6566 | Gemini API/SDK 개발 가이드 | Apache-2.0 | 확인 | f4f25e3 |
| 6 | https://github.com/obra/superpowers | +712 | 340426 | 계획·구현·검증 스킬 | MIT | 확인 | 522986d |
| 7 | https://github.com/Leonxlnx/cinetic | +677 | 3991 | 코드 기반 제품 모션 영상 | MIT | 확인 | ba59853 |
| 8 | https://github.com/aquasecurity/trivy | +323 | 41092 | SBOM·취약점·설정 진단 | Apache-2.0 | 확인 | d44b6ba |
| 9 | https://github.com/unitycatalog/unitycatalog | +68 | 4005 | 데이터·AI 카탈로그/거버넌스 | Apache-2.0 | 확인 | fe0560e |
| 10 | https://github.com/NVIDIA/physicsnemo | +38 | 3810 | PyTorch 물리 AI 모델 | Apache-2.0 (LICENSE.txt 웹 원문) | 확인 | 36d3601 |
| 11 | https://github.com/php/php-src | +24 | 41979 | PHP 인터프리터 | 루트 LICENSE 원문 일부 확인; 정확 SPDX 미확인 | 확인 | f94e9ce |
| 12 | https://github.com/fastrepl/anarlog | +24 | 10550 | 로컬 우선 회의 메모·전사 | MIT | 확인 | a1a15e7 |
| 13 | https://github.com/vllm-project/vllm-ascend | +22 | 3506 | Ascend 추론 가속 | Apache-2.0 | 확인 | fe2b18b |

README 앞부분 및 HEAD 13/13 확인, LICENSE 원문 일부 12/13 확인(PhysicsNeMo LICENSE.txt 포함). 릴리스 Cinetic v3.0.0 12/16, Anarlog desktop_v2.0.20 12/18 21:54 UTC(12/19 06:54 KST), 나머지 NOT_RUN. 외부 순위와 공식 순위 혼합 금지.

### 독립 출처 B/C
- B https://trendrepo.dev/ : 12/19 08:20 KST (12/18 23:20 UTC), Today=미국 태평양 자정부터 부분일, Above pace 정렬. #1 rattle 총7418/Today+7418/above+7418, #2 NoModem 2201/+1992/+1876, #3 AdvisoryGuard 1218/+1217/+1217, #4 unslop-godot 1340/+950/+949, #5 idorbite 862/+862/+862, #10 cinetic 3956/+797/+367, #12 anarlog 10534/+328/+317, #13 divemakeup 745/+483/+316. 상위 3개와 idorbite의 정확 원본 식별/검증 미완료, 비선정. A와 별도 시간·정렬.
- C https://zhuikan.com/b/daily/2026-12-18 : 12/18 날짜 보드, UTC 02:00/14:00(11:00/23:00 KST) 스냅샷 차분 방식, 해당 행 정확 관측시각 미확인. #1 freefall +5932, #2 orca +2923, #3 dsh-Go +2083, #4 rea +1549, #5 Argus +1498. 12/19 보드는 오전 기준 이후 스냅샷 혼입 가능성으로 미채택. 기존 후보 반복 추천 제외. B/C는 독립적인 스타 집계; 공식 순위 아님. 외부 B/C 전체 행의 원본 개별 검증 NOT_RUN.

### 분석 — 별도 기술 발굴 (공식 순위 포함 여부 미확인)
GitHub 검색: created:>=2026-11-19 stars:>10; AI agent, MCP, reverse engineering code graph, workflow automation, UI visual regression, testing security, local LLM, data automation 각 최대4개; 역공학 코드그래프/UI 회귀 0건, 별도 웹 검색 병행. 신규 생성 전체 검색 stars:>100 최대25. 검색 API 응답에 스타/생성일 미포함; 미확인 수치 추정 금지. 신규 릴리스: https://github.com/n8n-io/n8n/releases (12/18 v2.50.16 및 3.6.8 관측; 엔진 별도 라이선스 전체 재검증 NOT_RUN). 기존 Waza v0.42.5 변화 없음.

| 중요도 | 원본 URL | 생성/릴리스 근거 | 스타 총수/기간 증가 | LICENSE 앞부분 | HEAD | 기능/환경/비교 |
|---:|---|---|---|---|---|---|
| 1 | https://github.com/StanislavV01/pdfctx | 신규 30일 API 검색; 정확 생성일 미확인; v0.4.1 12/14 UTC | 730 GitHub 원본 표시 / 증가 미확인 | MIT | ec3e6fa | Python 3.11+; 모델 없는 색인·페이지/좌표·표 검색, 97%는 저자 lenient 평가(77.6% strict, 알려진 문서); 20개 합성 문서 비교시험. Windows 실행·정확도·비용 UNMEASURED. |
| 2 | https://github.com/DeadInternetStudios/unslop-godot | 2026-12-03 (NicheDB); README 0.3.0; 릴리스 페이지 접근 실패 | 1,340 / +950 Today (B #4) | MIT | ebc5d53 | Node 20+, Godot 4; 74개 규칙 및 격리 사본 검사. 자체 예제의 결함 10개, 오탐·수정 전후 비교; 원본 수정 금지. |
| 3 | https://github.com/web-casa/divemakeup | B 1일령(정확 생성일 미확인); v0.5.1 12/18 18:32 UTC | 745 / +483 Today (B #13); GitHub 페이지 457 별도 스냅샷 | Apache-2.0 | 9bb5f5a | Windows 10/11 패키지 제공, 미서명; 읽기 전용 기본 모드·화면 공유/입력 승인 경계 연구. 설치 보류, 합성 화면 5개·네트워크 차단·승인/취소 비교. 로컬 모델 품질 미확인. |
| 4 | https://github.com/n8n-io/skills | 생성일/릴리스 미확인; n8n v2.50.16 12/18 및 Skill Sync 12/07 별도 근거 | 총수/증가 미확인 | Apache-2.0 | 626f50f | n8n 2.2+ MCP 활성화 필요; 14개 스킬. 별도 승인 전 연결 금지, JSON/실행 계약 연구. n8n 엔진의 별도 이용약관·호스팅 권리 검토. |
| 5 | https://github.com/nexu-io/opengame | 신규 30일 API 검색; 정확 생성일 미확인; releases 접근 실패 | 7.2k GitHub 원본 표시 / 증가 미확인 | Apache-2.0 | e21c494 | Node 22.18+; 로컬 에이전트와 게임 제작 템플릿; 3D 엔진/상업 에셋·모델 비용 검토. 기존 장치에서 대형 Unity/Unreal 보류; 자체 소형 게임만 연구. 수익 홍보 문구는 근거 아님. |

원문 README·LICENSE 앞부분·최근 HEAD 5/5 확인. 최근 릴리스 원문: pdfctx/divemakeup 확인; unslop-godot/opengame 접근 실패, n8n skills 릴리스 NOT_RUN. TOP3: pdfctx 우선 비교, unslop-godot 우선 비교(해당 엔진만), divemakeup 설치 보류/문서 비교. Cinetic은 A에 있으므로 별도 발굴 순위에 중복하지 않음. 모든 성능·비용 절감 UNMEASURED. 공개/허용 중앙 정책 HEAD b47341d516a1164bf45580e2c1ab854af98e5dfa 및 AGENTS/STATUS/정본 일부 읽음, 개별 제품 최신 HEAD/코드 비교 NOT_RUN.

### 기존 프로젝트 연계(제안)
| 적용 프로젝트 | 기술 원본 URL | 활용 기능 | 판단 | 검증 상태 |
|---|---|---|---|---|
| MLA·EAI·DBVORA | https://github.com/StanislavV01/pdfctx | PDF/문서 표·근거 좌표 검색을 기존 검색 방식과 비교 | 우선 비교; 합성 문서만 | README·LICENSE 앞부분·HEAD 확인; 제품 HEAD 비교·원본 코드/Windows 실행 NOT_RUN |
| REA_WEB·IAE_dev | https://github.com/DeadInternetStudios/unslop-godot | 격리 사본 정적 검사→실제 실행 증거의 검증 방식 참고 (Godot 대상 한정) | 비교시험; 게임 외 적용은 설계 연구 | README·LICENSE 앞부분·HEAD 확인; 제품 HEAD 비교·원본 코드/Windows 실행 NOT_RUN |
| HAE·LA·IAE_dev | https://github.com/web-casa/divemakeup | 화면 주석·읽기 전용 기본값·승인/취소 경계 | 미서명 Windows 빌드 설치 보류 | README·LICENSE 앞부분·HEAD 확인; 제품 HEAD 비교·원본 코드/Windows 실행 NOT_RUN |
| HAE·IAE_dev | https://github.com/n8n-io/skills | 워크플로 오류 처리·자격증명 경계·MCP 실행 계약 비교 | 문서 비교; 연결/실행 금지 | README·LICENSE 앞부분·HEAD 확인; 제품 HEAD 비교·원본 코드/Windows 실행 NOT_RUN |
| REA_WEB·FFAX | https://github.com/Leonxlnx/cinetic | 권리 보유 UI 제품 소개 영상 및 편집 가능한 코드 출력 | HyperFrames와 비교; 제품 코드와 분리 | README·LICENSE 앞부분·HEAD 확인; 제품 HEAD 비교·원본 코드/Windows 실행 NOT_RUN |
| REA_WEB·IAE_dev | https://github.com/nexu-io/opengame | 자체 소형 게임 제작·테스트 템플릿 구조 | 고사양·IP·배포 비용 검토 전 보류 | README·LICENSE 앞부분·HEAD 확인; 제품 HEAD 비교·원본 코드/Windows 실행 NOT_RUN |
| MLA·EAI | https://github.com/fastrepl/anarlog | 로컬 SQLite 회의 기록·전사·삭제 UX | Windows 지원 및 녹음 동의 확인 전 보류 | README·LICENSE 앞부분·HEAD 확인; 제품 HEAD 비교·원본 코드/Windows 실행 NOT_RUN |

전체 원장 [TECH_PROJECT_LINKAGE.md](../TECH_PROJECT_LINKAGE.md). SOVIA/KIC/PayPal/UGREEN/candle_scraper 신규 근거 부족 NO_CHANGE. 개인/고객 원본 전송·설치·실행 금지.

### 독립 크몽 후보 TOP3 (제안)
| 기존 후보 보강 | 원본·관찰일 | 고객 | 납품물 | 가격/기간/난이도 추정 | 라이선스/위험 | 차별화·필수 검증 |
|---|---|---|---|---|---|---|
| 기존 12/17 제품 UI 소개 영상 보강 | https://github.com/Leonxlnx/cinetic · 2026-12-19 | 소형 SaaS/웹 제작자 | 30초 MP4·장면 코드·수정 안내 | 기준 10~20만원 / 50% 산술 제안 5~10만원 / 1~2일 / 중 | MIT; 음악·폰트·FFmpeg 코덱·Remotion 별도 권리 | HyperFrames와 같은 자체 화면 비교; 한글·렌더시간·프레임 품질 |
| AI-02 기존 근거 검색 보강 | https://github.com/StanislavV01/pdfctx · 2026-12-19 | 문서 많은 소기업 | 로컬 검색 설정·페이지/표 인용·설치 삭제 매뉴얼 | 기준 15~45만원 / 50% 산술 제안 7.5~22.5만원 / 2~5일 / 중상 | MIT; 파서·문서 권리·선택 모델 계약 | 모델 없는 색인과 표 인용; 합성 문서 20개·정답/좌표·네트워크·삭제 |
| DEV-07 기존 게임 개발 워크플로 보강 | https://github.com/DeadInternetStudios/unslop-godot · 2026-12-19 | Godot 인디 게임팀 | 정적 오류 목록·재현 보고·격리 사본 수정 제안 | 기준 8~30만원 / 50% 산술 제안 4~15만원 / 1~3일 / 중상 | MIT; Godot/에셋 권리·고객 승인 | 원본 무변경; 자체 예제 10개 오류·오탐·빌드/회귀 |

신규 SKU 확정 0; 기존 마스터/상품 원장의 납품물 기준 3개 보강. 모든 가격/기간 추정, 수요·실판매·상업 종속물 감사 NOT_RUN. 50% 가격은 원장 정책의 산술 예시이지 게시 승인 아님. 기존 30개 후보/69개 연구 이력 삭제 없음. 제품 코드·CI·배포·권한·결제 변경 없음.


## DAILY-2026-12-20 — KST 오전 조사

### 사실 — 공식 및 외부 순위
공식 https://github.com/trending?since=daily 먼저 조회: Internal Error / URL not accessible via this tool. 공식 1~20 미확인(원인 단정 금지). 외부 A https://trending.ddewhurst.com/ 12/20 09:00 KST (00:00 UTC), GitHub Trending/API 기반 표시 stars today 내림차순, 14개 합계 +5444. 공식 순위 아님. 외부 B https://trendrepo.dev/ 12/20 08:23 KST (12/19 23:23 UTC) Today=미국 태평양 자정 이후 부분일, Above pace 순. B 방법론 https://trendrepo.dev/about : GH Archive/검색으로 발굴, GitHub 스타 이력 및 주기별 카운트로 집계; A와 독립 집계. C https://zhuikan.com/b/daily/2026-12-19 접근 실패. 수치 합산 금지.

| A 순위 | 원본 URL | 총 스타 | Today 증가 | 기능·활용 | LICENSE 원문 일부 | HEAD(앞7) | 릴리스 |
|---:|---|---:|---:|---|---|---|---|
| 1 | https://github.com/Leonxlnx/cinetic | 5283 | +1319 | 코드 기반 모션·제품 영상 | MIT | 3f7836b | v3.0.0 확인 |
| 2 | https://github.com/mattpocock/skills | 353049 | +1170 | 코딩 에이전트 스킬·개발 템플릿 | MIT | 6634aff | NOT_RUN |
| 3 | https://github.com/fastrepl/anarlog | 11082 | +595 | 로컬 회의 기록·전사 | MIT | 402172e | desktop_v2.0.20 확인 |
| 4 | https://github.com/google-gemini/gemini-skills | 7082 | +464 | Gemini API 개발 스킬 | Apache-2.0 | f4f25e3 | NOT_RUN |
| 5 | https://github.com/commaai/openpilot | 66194 | +382 | 로봇/운전자 보조 | MIT 문구 | 1b90e80 | NOT_RUN |
| 6 | https://github.com/google/GNM | 2921 | +351 | 파라메트릭 디지털 휴먼 | Apache-2.0 | 90ba15b | NOT_RUN |
| 7 | https://github.com/NVIDIA/physicsnemo | 4116 | +304 | 물리 AI·시뮬레이션 | Apache-2.0 (LICENSE.txt 웹 원문) | c341084 | NOT_RUN |
| 8 | https://github.com/0x4m4/hexstrike-ai | 15725 | +299 | 보안 평가 MCP (허가 범위 연구만) | MIT | d689933 | NOT_RUN |
| 9 | https://github.com/immich-app/immich | 122303 | +165 | 자체 호스팅 사진·영상 관리 | AGPL-3.0 | 57b4282 | NOT_RUN |
| 10 | https://github.com/seemoo-lab/openhaystack | 14941 | +128 | 개인 Bluetooth 태그 연구 | AGPL-3.0 | ea05dad | NOT_RUN |
| 11 | https://github.com/sickn33/agentic-awesome-skills | 52141 | +91 | 에이전트 스킬 검색·재사용 | MIT | 8d8669e | NOT_RUN |
| 12 | https://github.com/HKUDS/Vibe-Trading | 40694 | +78 | 트레이딩 에이전트·백테스트 연구 | MIT | 83294ca | NOT_RUN |
| 13 | https://github.com/antirez/ds4 | 24855 | +77 | 대형 모델 로컬 추론 | MIT | dd23541 | NOT_RUN |
| 14 | https://github.com/HiveForensics-AI/knolo-core | 446 | +21 | 해시 고정 지식 패키지·조회 영수증 | Apache-2.0 | cda32d9 | latest 접근 실패; README core 6.2.6/CLI 6.2.12 |

A 14/14 README·LICENSE 원문 일부·HEAD 개별 확인(PhysicsNeMo 루트 LICENSE 404, LICENSE.txt 웹 확인). 릴리스 일부만 검증. Cinetic/Anarlog 이전 버전 동일, 재추천하지 않음. A 외의 B 상위 10은 #1 bob 1156/+1152/+1149, #2 성인 콘텐츠 목록 1062/+1060/+1060, #3 shift 969/+968/+968, #4 swarmholler 1000/+821/+712, #5 humanoit 4084/+1252/+590, #6 GTA-VI-PC-PORT 543/+543/+543, #7 GNM 2890/+665/+439, #8 Arke 19699/+1078/+431, #9 3uFPSync 392/+392/+392, #10 NOCA 845/+556/+371 (총/Today/above). #34 knolo-core 438/+179/+162. B 비선정 행 원본 및 릴리스 NOT_RUN; 위험/권리 미확인 후보 제외. A/B의 knolo/GNM 동시 관측은 서로 다른 시간창.

### 별도 발굴 — 공식 포함 여부 미확인
GitHub 검색: created:>=2026-11-20 stars:>100 최대15, AI agent/MCP/reverse engineering code graph/workflow automation/UI visual regression/testing security/local LLM/data automation 각 stars:>10 최대3, shift/bob/NOCA 추가 검색. 코드그래프/UI 검색 0, 일부 무관/기존/위험 후보 제외; API 응답에 생성일·스타 미포함. 웹 키워드 검색 병행. n8n 2.50.16 12/18 재확인(이미 조사), Waza v0.42.5 12/10 재확인(신규 변화 미확인).

| 중요도 | 원본 URL | LICENSE | HEAD | 날짜/스타 근거 | 활용/환경 |
|---:|---|---|---|---|---|
| 1 | https://github.com/chen9965/shift | MIT | 26c994a7d074ac7f3182a1bd2df344e9a8e10d05 | B #3 총969/Today+968/above+968, 19일령; README v0.3.0, 릴리스 접근 실패 | Windows 표시·MCP/워크트리·독립 교차검증; 모델 호출 비용/권한/동시 작업 충돌 검증 필요 |
| 2 | https://github.com/gogoymh/ontology-anything | Apache-2.0 | d5255b7519af83280973199a5bc387c42ec87e8b | GitHub 표시 1.3k/증가·생성일 미확인; v0.1.0 12/13 표시 | Rust CLI, HTTP/gRPC, 오프라인 구조 추출 및 선택적 LLM; HWP/PDF/표 관계와 출처. 원격 모델 금지, 20개 합성 문서 비교 |
| 3 | https://github.com/NVIDIA/NOCA | Apache-2.0 | ccf20b80fa8633a611d3690a40a612aca763dc09 | B #10 총845/Today+556/above+371, 4개월령; v0.0.1 12/16 표시 | OpenShell 샌드박스와 격리 대상 PC, 승인·기록. VM 예시; 기존 Windows 무VM 환경 직접 적용 HOLD |
| 4 | https://github.com/Bndrwe/bob | MIT | 0d3b2c11114c93b06d7e8dbe5b3330d67846f4a5 | B #1 총1156/Today+1152/above+1149, 1일령; v0.1.8 12/20 00:09 페이지 표시 | 경량 CPU 3D 렌더링·GLB/STL, 네이티브 Linux 바이너리, Windows WSL/Docker 필요로 HOLD |

원문 README/LICENSE 일부 및 HEAD 4/4 확인. 정확 생성일 미확인(외부 표시 나이와 구별). Shift 저자 비용/성능 주장 독립 재현 아님; 5개 합성 작업 동일 조건 비교. Ontology 저자 F1(영어 개체 0.889, 한국어 0.880, 영어 관계 0.620) 모델 포함 자체 평가이며 오프라인 점수 아님; 20개 합성 문서 정답·출처 비교. NOCA는 읽기/쓰기 승인·거부·중단·격리 문서 비교; 현 환경 VM 금지, 설치 보류. Bob 저자 Blender 대비 속도 주장 독립 미검증, WSL/Docker 금지로 HOLD. 추가 핵심 A 후보 Knolo는 로컬 모델 비호출 지식 패키지로 조회 영수증·해시 검증 제공, 사실성 검증 아님; 2개 에이전트 합성 지식 패키지 무결성/변조·삭제·근거 비교. ds4는 README 고사양 장비 대상으로 4GB GPU/16GB RAM 적합성 미입증, HOLD. 모든 성능·비용 UNMEASURED, 상품화 사전 게이트 UNASSESSED.

### 분석 — 기존 프로젝트 연계(제안)
| 적용 프로젝트 | 기술 원본 URL | 활용 기능 | 판단 | 검증 상태 |
|---|---|---|---|---|
| HAE·IAE_dev·SOVIA | https://github.com/chen9965/shift | 격리 worktree·명세 기반 교차검증·변경 영수증 비교 | 우선 문서/합성 비교; 실제 병렬/모델 비용 미검증 | README·LICENSE 일부·HEAD 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| MLA·EAI·DBVORA | https://github.com/gogoymh/ontology-anything | 근거가 연결된 개체·관계 추출 및 HWP/PDF→그래프 | 오프라인 구조 추출 우선 비교; LLM 원격 호출 금지 | README·LICENSE 일부·HEAD 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| HAE·LA·IAE_dev | https://github.com/NVIDIA/NOCA | 컴퓨터 조작의 승인·격리·기록 구조 | VM/샌드박스 제약으로 직접 설치 HOLD | README·LICENSE 일부·HEAD 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| MLA·EAI·HAE | https://github.com/HiveForensics-AI/knolo-core | 작업 지식 패키지 해시 고정·근거 조회 영수증 | 합성 패키지 무결성 비교; 해시가 사실성을 보장하지 않음 | README·LICENSE 일부·HEAD 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| REA_WEB·FFAX | https://github.com/Bndrwe/bob | 자체 3D 제품 시각화 및 GLB/STL 산출 비교 | WSL/Docker 금지 환경으로 HOLD | README·LICENSE 일부·HEAD 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| KIC·candle_scraper | https://github.com/HKUDS/Vibe-Trading | 백테스트 설계·데이터 누수·거래 비용 검증 항목 비교 | 문서 연구만; 주문/API/실거래 금지 | README·LICENSE 일부·HEAD 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| UGREEN | https://github.com/immich-app/immich | NAS 사진·영상 백업/복구 UX 비교 | AGPL/장치·Docker 제약 검토 전 HOLD | README·LICENSE 일부·HEAD 확인; 제품 최신 코드/Windows 실행 NOT_RUN |

PayPal 신규 연계 근거 부족 NO_CHANGE. 기존 제품 최신 HEAD/소스 비교 및 Windows 실행 NOT_RUN. 중앙 kmong-productization HEAD 4a1a013a323a267fba80bccebdc330b2f19609ba 및 AGENTS/STATUS/정본 §0J·§0E 앞부분 확인(읽기 전용). 전체 연계 원장 [TECH_PROJECT_LINKAGE.md](../TECH_PROJECT_LINKAGE.md).

### 제안 — 독립 상품 TOP3 (기존 SKU 보강)
| 기존 후보 보강 | 원본·관찰일 | 고객 | 납품물 | 가격/기간/난이도 추정 | 라이선스/위험 | 차별화·검증 |
|---|---|---|---|---|---|---|
| DEV-02 기존 AI 개발환경 검수 보강 | https://github.com/chen9965/shift · 2026-12-20 | AI 코딩 소팀 | 격리 작업 설계·합성 평가·변경 증거 보고서 | 기준 10~30만원 / 50% 5~15만원 / 1~3일 / 중상 | MIT, 모델/구독 약관·권한·워크트리 | 동일 작업 5개 비용·회귀·충돌·독립성 검증 |
| AI-02 기존 근거 검색 보강 | https://github.com/gogoymh/ontology-anything · 2026-12-20 | 문서가 많은 소기업 | 합성 문서 스키마·관계 그래프·출처 표·설치 설명 | 기준 16~40만원 / 50% 8~20만원 / 2~5일 / 중상 | Apache-2.0, NOTICE·문서·파서·선택 모델 권리 | 문서 20개 개체/관계·원문 연결·오프라인 검증 |
| DEV-04 기존 승인형 자동화 설계 보강 | https://github.com/NVIDIA/NOCA · 2026-12-20 | 업무 자동화 운영팀 | 권한 경계 설계·승인 흐름·합성 안전시험 명세(실행 제품 아님) | 기준 10~30만원 / 50% 5~15만원 / 1~3일 / 중상 | Apache-2.0, OpenShell/모델/환경 별도; 실제 구현 HOLD | 읽기/쓰기 분리·거부/취소·네트워크·비밀 보호 검증 |

기존 30개 상품 스냅샷 및 PRODUCT_IDEAS/연구 인덱스와 중복 비교, 신규 SKU 0. 가격/기간 추정, 50% 기준 산술 예시. 실제 설치·판매·고객 자료 처리·유료 API·코드·CI·배포·권한 변경 없음. 외부 순위 미선정 행 원문·릴리스 전수 및 종속권리 미검증. 전체 기술 비교 성능 UNMEASURED.


## DAILY-2026-12-21

### 사실 — 일간 조사 (2026-12-21 오전 KST)
공식 https://github.com/trending?since=daily 조회 Internal Error / URL inaccessible; 공식 1~20 미확인. 원인 단정 없음.

외부 A https://trending.ddewhurst.com/ : 12/21 09:00 KST (00:00 UTC), GitHub Trending/API 기반 표시 stars today 내림차순, 14개/합계 +6955. 아래는 공식 순위 아님. GitHub README/LICENSE 앞부분 및 최근 commit 검색 각각 14/14 확인, latest release 페이지 10/14 성공·4/14 접근 실패. 최신 branch HEAD와 search commit 구분.

| 외부 A 순위·원본 | 총 스타 | Today 표시 | 기능/사례 | LICENSE 원문 일부 | 최근 commit | latest release 페이지 |
|---|---:|---:|---|---|---|---|
| 1. https://github.com/Leonxlnx/cinetic | 6827 | +1369 | 영상 모션 디자인 / 제품 데모 | MIT | 3f7836b6b7b49f09c4b9768d8930b1ca8004164b | v3.0.0 |
| 2. https://github.com/google/GNM | 4183 | +1240 | 3D 얼굴·인체 모델 / 아바타 연구 | Apache-2.0 | 90ba15b0d4ab97c32414a363463f66e8e9215b18 | 접근 실패 |
| 3. https://github.com/immich-app/immich | 122945 | +682 | 자체 호스팅 사진 관리 / NAS 백업 | AGPL-3.0 | 5b14411764a781db201da9f6ae9752f7809ae50e | v4.0.0 |
| 4. https://github.com/debpalash/VoiceStudio | 131458 | +659 | 로컬 음성 합성·더빙·전사 / 권리 보유 음원 제작 | AGPL-3.0 | 9a4bdeb85c02bdc60c7f1378c03da728a2177d3e | v0.6.1 (12/12) |
| 5. https://github.com/sickn33/agentic-awesome-skills | 52750 | +613 | 에이전트 스킬 목록 / 개발 절차 재사용 | MIT | b73b14ee447e54fc4f8d65cd9319157aa8fa3a28 | v22.9.0 |
| 6. https://github.com/fastrepl/anarlog | 11750 | +533 | 로컬 회의 기록 / 동의 기반 회의록 | MIT | 3315681d047bc38681082777e5b3f2790116dfdc | desktop_v2.0.20 |
| 7. https://github.com/openhackai/OpenHack | 2921 | +511 | AI 보안 검토 / 허가된 소스 검수 | AGPL-3.0 | 2789eadd8e41e8c15444a835f25f46a30a4cefe0 | 접근 실패 |
| 8. https://github.com/google-research/harness2 | 30884 | +352 | 재귀적 에이전트 하네스 최적화 / 합성 평가 | Apache-2.0 | 6868817518876de8fd170c6a8354daca273b6191 | 접근 실패 |
| 9. https://github.com/HiveForensics-AI/knolo-core | 792 | +327 | 지식 패키지 무결성 / 근거 인계 | Apache-2.0 | 6b32d41f91616cb8a7715a974fbe9785442fb70d | v5.5.1 (README 6.2.0과 차이) |
| 10. https://github.com/antirez/ds4 | 25043 | +202 | 대형 LLM 추론 / 로컬 모델 연구 | MIT | dd23541a2df726dae82fbba1cbb4fb233a6e5f02 | 접근 실패 |
| 11. https://github.com/SnailSploit/Claude-Red | 12944 | +188 | 보안 연구 스킬 / 권한 있는 방어 검토 참고 | MIT | 6196ba7464662de34e8744d359f175d1a7bca530 | v0.3.0 |
| 12. https://github.com/1jehuang/jcode | 23045 | +180 | Rust 코딩 에이전트 / 병렬 개발·비용 증거 | MIT | 8bbcecc41f737e137d658e95a40678bb45be529e | v1.11.7 (12/19) |
| 13. https://github.com/ag-ui-protocol/ag-ui | 23332 | +57 | 에이전트 UI 이벤트 프로토콜 / 승인·진행 표시 | MIT | 116e5c5cf72b225f2d4caa62ecc5f0efe4cc7545 | release/2026-12-18 |
| 14. https://github.com/ZigZagBoi1/V14.00-v14.23-Research | 926 | +42 | 콘솔 보안 연구 / 비상업 참고만 | CC BY-NC 4.0 | 6f19ee97ba3e8bf1b6146c4e57381dc18f5f10b8 | marhen-v0.1 |

외부 B https://trendrepo.dev/ : 12/21 08:20 KST (12/20 23:20 UTC) 스냅샷, US Pacific 12/20 자정(12/20 17:00 KST)부터 부분일. Above pace 정렬. https://trendrepo.dev/about : GH Archive 및 GitHub 검색은 후보 발굴, GitHub star history/자체 주기 수집이 순위 계산. A의 공식 Trending 표시 기반과 별개 계산. 동일 기반의 githubtrending.today 복제성 집계는 독립 증거로 미사용. Top Repo 12/21 보드 press time 20:18 UTC 날짜 귀속 불명으로 숫자 제외.

| B 순위 | 표시명 | 총 스타 | Today | Above pace |
|---:|---|---:|---:|---:|
| 1 | mitnc | 11899 | +7199 | +4195 |
| 2 | tern | 1551 | +1551 | +1551 |
| 3 | pretrain-index | 750 | +715 | +693 |
| 4 | NOCA | 2472 | +1228 | +618 |
| 5 | frame-rust | 625 | +562 | +540 |
| 6 | open-suite | 3268 | +509 | +502 |
| 7 | heretic | 48799 | +636 | +454 |
| 8 | garak | 10940 | +419 | +407 |
| 9 | opentick | 989 | +609 | +366 |
| 10 | VoiceStudio | 131411 | +778 | +365 |
| 11 | zword | 4508 | +683 | +346 |
| 12 | get-cheap-claude | 334 | +334 | +334 |
| 13 | get-cheap-ai | 332 | +332 | +332 |
| 14 | get-cheap-gpt | 319 | +319 | +319 |
| 15 | 3uFPSync | 1563 | +786 | +293 |
| 16 | blender-anything | 1583 | +418 | +268 |
| 17 | 3uFPSync-iOS | 638 | +404 | +254 |
| 18 | VMware-vCenter-Converter | 231 | +230 | +230 |
| 19 | unfairplay | 1735 | +269 | +226 |
| 20 | tesla-stock | 395 | +288 | +226 |
B 전체 원본 검증 미완료: 선택 4개 및 A와 중복 VoiceStudio만 당일 확인, 나머지는 NOT_RUN/원본 식별 미확정; 유사한 API 중계·권리 위험 기술은 활용 후보 제외. A/B 수치 합산 금지.

### 별도 기술 발굴
공개 GitHub repository search 최근 30일(>=11/21) 및 stars 조건, 분야별 AI 자동화/MCP/역공학·코드그래프/n8n/UI 회귀/테스트·보안/로컬 LLM/데이터 자동화 8개 조회. 제한된 역공학 및 UI 회귀 쿼리 0건; 외부 B에서 추가 후보 확보. 검색 응답에 created_at/stars 미제공; 정확 생성일 미확인, 아래 나이는 외부 관측. 웹 검색도 수행. 최근 릴리스 n8n 2.50.16 (12/18) 및 3.6 Assistant (12/08, Business/Enterprise 자체 호스팅, 모델/샌드박스 비용·데이터 경계로 HOLD) 출처 https://github.com/n8n-io/n8n/releases?after=n8n-core%400.63.0 및 https://github.com/n8n-io/n8n-docs/blob/main/docs/changelog/README.md ; n8n README/LICENSE/최근 commit 당일 재검증 NOT_RUN. 기존 순위 공식 포함 여부 미확인.

| 중요도·원본 | LICENSE/최근 commit | B 수치/나이 | release | 기능·환경·검증 |
|---|---|---|---|---|
| 1. https://github.com/TiElixir/blender-anything | MIT / 8469b2a9404c86e91ce37c18ca13325ec6aaa247 | B #16 총1583/Today+418/above+268, 4일령 | 릴리스 접근 실패 | Blender 5/Python 3.10+, 에이전트가 영상 프레임을 읽고 측정/추정/추측 구분, 실제 영상 외부 전송 금지. 자체 합성 영상/정답 치수 비교, 비측량용. 4GB GPU 렌더 적합성 미검증. |
| 2. https://github.com/aliumutidiz/frame-rust | MIT OR Apache-2.0 / 2367a03496f5e2f7be0f8fccc7ed12a06beae5a1 | B #5 총625/Today+562/above+540, 7일령 | v2.3.2 (12/20 페이지 표시) | Windows 10/11, Live2D/영상/웹 배경, 자체 GIF/영상만 비교; Live2D SDK·libmpv LGPL·Steam 자산 권리 별도. Workshop 씬에는 Wallpaper Engine 필요. 설치/실행 금지. |
| 3. https://github.com/stencil-hq/tern | MIT / 5803524438263d8d76024bfbcf373c4b27eaf4f1 | B #2 총1551/Today+1551/above+1551, 12일령 | 릴리스 접근 실패 | Rust 네이티브 세션 데몬/터미널, Windows x64 표기, 설치/원격 연결 금지. Git Bash/PowerShell 재연결·작업 격리·로그 비밀·자원 측정 비교. 설치 스크립트 주장 검증 필요. |
| 4. https://github.com/Sudhendra/pretrain-index | CC0-1.0 / eba0034d774ee3c9dbd188e24c0a42f762975a8e | B #3 총750/Today+715/above+693, 1일령 | 릴리스 접근 실패 | Markdown 기술 지식그래프·MCP. 저자 주장 354 기술 명세/1450 관계, 외부 근거 개별 미검증. 로컬 문서 열람은 저사양 적합 추정, 원격 MCP 호출 금지; 출처 20개 표본 검증. |
4개 README·LICENSE 앞부분·최근 commit 확인. frame-rust 루트 LICENSE 404, LICENSE-MIT 및 LICENSE-APACHE 원문 확인. B 데이터 관측 08:20 KST, 원본 오전 조사; 정확 분 단위 미기록. 핵심 TOP3 Blender/Frame/Tern 최소 비교시험은 위 표. A 중 jcode v1.11.7 비용 측정 누락 방지/Windows 미서명, AG-UI 12/18 어댑터 세션 변경 일방향, VoiceStudio v0.6.1 Windows 미서명, Harness2 재귀 하네스 연구 참고. Knolo README와 release latest 버전 불일치로 고정 버전 검증 필요. 모든 실제 환경/속도/비용 UNMEASURED.

### 분석 — 기존 프로젝트 연계
| 적용 프로젝트 | 기술 원본 URL | 활용 기능 | 판단 | 검증 상태 |
|---|---|---|---|---|
| REA_WEB·FFAX | https://github.com/TiElixir/blender-anything | 권리 보유 영상 기반 편집 가능한 3D 공간/치수 오차 표시 | 우선 합성 비교; 제품 직접 대체 아님 | README·LICENSE 일부·최근 commit 확인; 제품 최신 소스/Windows 실행 NOT_RUN |
| FFAX·REA_WEB | https://github.com/aliumutidiz/frame-rust | 자체 제작 애니메이션의 Windows 배경 출력·절전 테스트 | 권리·자원 검증 전 HOLD | README·LICENSE 일부·최근 commit 확인; 제품 최신 소스/Windows 실행 NOT_RUN |
| HAE·LA·IAE_dev | https://github.com/stencil-hq/tern | 터미널 세션 복구·병렬 작업 상태/로그 분리 | 문서 비교; 원격 연결 보류 | README·LICENSE 일부·최근 commit 확인; 제품 최신 소스/Windows 실행 NOT_RUN |
| MLA·EAI | https://github.com/Sudhendra/pretrain-index | AI 기술 출처·관계 그래프의 로컬 읽기/근거 추적 | 표본 검증; 원격 MCP 금지 | README·LICENSE 일부·최근 commit 확인; 제품 최신 소스/Windows 실행 NOT_RUN |
| HAE·IAE_dev·SOVIA | https://github.com/1jehuang/jcode | 비용 계측 누락과 실제 작업 검증 분리, 병렬 작업 조정 | Shift와 합성 비교; 미서명 설치 HOLD | README·LICENSE 일부·최근 commit 확인; 제품 최신 소스/Windows 실행 NOT_RUN |
| HAE·LA·REA_WEB | https://github.com/ag-ui-protocol/ag-ui | 12/18 변경의 이벤트·세션 버전 및 승인 상태 계약 비교 | 마이그레이션 일방향으로 HOLD; 기존 후보 보강 | README·LICENSE 일부·최근 commit 확인; 제품 최신 소스/Windows 실행 NOT_RUN |
| MLA·EAI | https://github.com/debpalash/VoiceStudio | 권리 보유 음성의 로컬 전사/더빙 기능 경계 | 미서명 설치·모델 권리·4GB VRAM 검증 전 HOLD | README·LICENSE 일부·최근 commit 확인; 제품 최신 소스/Windows 실행 NOT_RUN |
| HAE·IAE_dev | https://github.com/google-research/harness2 | 하네스 개선의 비용/작업 성공률 비교 설계 | 외부 모델/벤치 실행 금지, 문서 연구 | README·LICENSE 일부·최근 commit 확인; 제품 최신 소스/Windows 실행 NOT_RUN |
DBVORA·KIC·PayPal·UGREEN·candle_scraper 신규 연계 근거 부족 NO_CHANGE; 기존 UGREEN/Immich 관계 유지. 중앙 정본 kmong-productization HEAD 4a1a013a323a267fba80bccebdc330b2f19609ba, AGENTS/STATUS/정본 §0J·§0E 앞부분 읽기 전용 확인. 개별 제품 최신 소스 비교 미실행. 연계 원장 [TECH_PROJECT_LINKAGE.md](../TECH_PROJECT_LINKAGE.md).

### 제안 — 독립 상품 TOP3
| 후보 | 원본·관찰일 | 고객 | 납품물 | 가격/기간/난이도 추정 | 라이선스/위험 | 차별화·검증 |
|---|---|---|---|---|---|---|
| 신규 연구 후보: 비측량용 영상→3D 공간 재현 | https://github.com/TiElixir/blender-anything · 2026-12-21 | 소형 인테리어/영상 제작자 | 편집 .blend·렌더 1~2장·측정/추정 오차표 | 기준 20~60만원 / 50% 10~30만원 / 3~7일 / 상 | MIT 고지·Blender/에셋·촬영 권리·프레임 외부 전송 금지 | 실측 기준 3개 합성 장면, 치수 오차·렌더/편집·고객 안내; 측량/설계 보증 아님 |
| 신규 연구 후보: 자체 캐릭터·브랜드 PC 움직이는 배경 제작 | https://github.com/aliumutidiz/frame-rust · 2026-12-21 | 캐릭터 IP 보유자·소기업 | 권리 보유 GIF/MP4/웹 배경·적용 설명(엔진 재판매 아님) | 기준 6~20만원 / 50% 3~10만원 / 1~3일 / 중 | MIT/Apache-2.0, LGPL/Live2D SDK 및 Steam 자산 별도, 원본 권리 필수 | 자체 이미지 기반, Windows 1080p RAM/GPU/일시정지·삭제 검증 |
| 기존 11/17 에이전트 승인·진행 UI 보강 | https://github.com/ag-ui-protocol/ag-ui · 2026-12-21 | AI 업무 자동화 운영팀 | 승인·진행·오류 UI 합성 데모, 이벤트 명세·테스트 | 기준 15~50만원 / 50% 7.5~25만원 / 2~4일 / 중상 | MIT 고지·SDK/모델 약관, 12/18 세션 마이그레이션 일방향 | 중복/재연결/거부/중단·권한/감사 로그, 실제 제품 미변경 |
기존 30개 마스터 및 PRODUCT_IDEAS와 비교, 신규 연구 후보 2개(별도 SKU 미확정), 기존 11/17 후보 보강 1개. 실제 설치·판매·유료 API·고객 데이터·제품 코드·배포·CI·권한 변경 없음. 정확 생성일, B 비선정 원본, 종속 라이선스, 현장 검증 미완료. 신규 연구 색인 10개. 가격은 시장 검증 전 추정 및 기준가 50% 산술 예시. 상품화 게이트 UNASSESSED.


## DAILY-2026-12-22 — 2026-12-22 KST 오전 10:01~10시대 조사

### 사실 — 공식/대체 순위
공식 https://github.com/trending?since=daily 최초 조회 Internal Error / URL inaccessible. 공식 1~20위 및 증가량 미확인, 원인 단정 금지. A https://trending.ddewhurst.com/ 12/22 00:00 UTC=09:00 KST, GitHub Trending/API 기반 stars today 내림차순 15개 합계 +11162; 공식 순위 아님. A 각 repo README 및 LICENSE 앞부분/최근 commit 15/15 개별 조회; latest release 13/15, GNM/3FS 404(없음 확정 아님). 관측시각 서로 다른 총 스타/증가 합치지 않음.

| 외부 A 순위/URL | 총 스타 | today 증가 | 기능·활용 | LICENSE | 최근 commit | release latest |
|---|---:|---:|---|---|---|---|
| 1. https://github.com/Leonxlnx/cinetic | 8783 | +1926 | 코드 기반 모션 디자인·제품 영상 | MIT | 3f7836b6b7b49f09c4b9768d8930b1ca8004164b | v3.0.0 |
| 2. https://github.com/google/GNM | 6569 | +1839 | 파라메트릭 인체/얼굴 모델·3D 연구 | Apache-2.0 | 69a73d4e70c0daacdb2af9e71cc8e52260868781 | 404 미확인 |
| 3. https://github.com/debpalash/VoiceStudio | 133111 | +1640 | 로컬 음성 합성·전사·더빙 | AGPL-3.0 | 9a4bdeb85c02bdc60c7f1378c03da728a2177d3e | v0.6.1 |
| 4. https://github.com/openhackai/OpenHack | 4053 | +1134 | 허가된 보안 평가용 에이전트 하네스 | AGPL-3.0 | 2789eadd8e41e8c15444a835f25f46a30a4cefe0 | v2.1.1 |
| 5. https://github.com/fastrepl/anarlog | 12515 | +793 | 로컬 회의 기록·전사·메모 | MIT | a1fad5e7520bb09197a9099dd7a10092c20e9e9d | desktop_v2.0.20 |
| 6. https://github.com/NVIDIA/garak | 11862 | +678 | LLM 취약성 평가·안전성 회귀 | Apache-2.0 | 2f6ce45b6f0a375a0274581ac44b8e018703ec5f | v0.18.0 |
| 7. https://github.com/affaan-m/ECC | 326297 | +616 | 에이전트 하네스·스킬·메모리 | MIT | 2cf567c031dc11b42375b90924b6bbeed6bed43e | v2.2.3 |
| 8. https://github.com/MengTo/Skills | 12411 | +505 | 디자인·랜딩페이지·게임 제작 스킬 | MIT | e822e1e038c94172ed35ecf986c81249795bb7a8 | bw |
| 9. https://github.com/HiveForensics-AI/knolo-core | 1181 | +471 | 검증 가능한 지식 이미지 공유 | Apache-2.0 | 386962ea771253944ed2f33ac99b098270770d76 | v5.5.1 |
| 10. https://github.com/1jehuang/jcode | 23421 | +442 | Rust 코딩 에이전트 하네스 | MIT | 7ff0c1e4295e8eea68b1d9203ce66a6ba0c633be | v1.11.7 |
| 11. https://github.com/deepseek-ai/3FS | 11580 | +396 | 분산 파일시스템·AI 학습 데이터 I/O | MIT | a17ef08a098acd5427c9179dbed7c3d82335e3f7 | 404 미확인 |
| 12. https://github.com/HKUDS/Vibe-Trading | 41679 | +311 | 금융 에이전트·백테스트 연구 | MIT | ec6b67afcb0d5fd0f18d05ad55aadd3632888b2c | v0.1.21 |
| 13. https://github.com/HuskerMinion/techo5 | 1708 | +159 | Echo Show 5 로컬 홈 자동화 펌웨어 | MIT | 3e6e12d0c79c971c5623b72e4e202398cd678f7b | v1.6.85 |
| 14. https://github.com/ZhuLinsen/daily_stock_analysis | 78120 | +137 | 다중 시장 데이터 분석·알림 | MIT | 374cca796740bf75b098c72f5caf2db373a041c6 | v3.37.0 |
| 15. https://github.com/scenario-labs/skills | 5660 | +115 | 미디어 제작 모델 선택·비용 안내·MCP | MIT | 208936255772598e9e64f83a5f6873ea882c474f | skills-v0.64.0 |

B https://trendrepo.dev/ 12/22 00:20 UTC=09:20 KST; US Pacific 자정 이후 부분일(현 KST 날짜와 다름), Above pace 정렬. Momentum 기준은 별도 UTC. 아래 상위 20개 표시 그대로; A/B 동일 원본 repo를 합산하지 않음. B 중 A 중복 및 별도 후보 spannercg, clipy, awesome-evals는 원본 확인. 그 외 B 표시명의 owner/README/LICENSE/commit/release NOT_RUN, 상품 선정 제외.

| B 순위 | 표시명 | 총 스타 | Today | Above pace |
|---:|---|---:|---:|---:|
| 1 | GNM | 6573 | +1685 | +612 |
| 2 | spannercg | 1343 | +855 | +588 |
| 3 | ChipCell | 529 | +529 | +529 |
| 4 | clipy | 4949 | +563 | +502 |
| 5 | NOCA | 6282 | +2307 | +448 |
| 6 | jillclimb | 435 | +435 | +435 |
| 7 | RuView π | 108377 | +468 | +407 |
| 8 | apksim | 778 | +504 | +361 |
| 9 | skyphone | 359 | +358 | +357 |
| 10 | Vibe-Trading | 41682 | +519 | +324 |
| 11 | garak | 11864 | +730 | +313 |
| 12 | PROOF-OF-NOTHING | 314 | +313 | +313 |
| 13 | daily_stock_analysis | 78122 | +350 | +285 |
| 14 | skills (Scenario) | 5665 | +337 | +268 |
| 15 | Skills (MengTo) | 12416 | +573 | +258 |
| 16 | awesome-evals | 1344 | +258 | +253 |
| 17 | ViceExchange | 228 | +227 | +226 |
| 18 | Deep-Live-Cam | 100099 | +289 | +202 |
| 19 | destroylist | 2373 | +188 | +187 |
| 20 | zerochrome | 310 | +236 | +186 |

C 독립 스냅샷 https://zhuikan.com/b/daily/2026-12-21 : 12/21 날짜 보드, 하루 두 번 02:00/14:00 UTC(11:00/23:00 KST), 정확 사용 스냅샷 시각 미표시 및 warming-up 안내. 교차 표본 #1 the-shop/mitnc 16300/+11642, #2 anthropics/rattle 27324/+5002, #3 walidboulanouar/freefall 37122/+2559, #4 stablyai/orca 198519/+2215, #7 Leonxlnx/cinetic 7611/+1911, #9 debpalash/VoiceStudio 132103/+1831, #12 google/GNM 4966/+1658, #28 MengTo/Skills 11865/+717. 12/22 날짜 보드는 현재 오전 조사보다 11:00 KST 예정 스냅샷이 뒤이므로 귀속 불확실, 확정 제외. C 표본 원본은 A와 겹치는 것 외 개별 검증 NOT_RUN. B/C는 서로 다른 독립 수집 방식, A는 GitHub 원자료 기반이며 독립 증거로 중복 카운트하지 않음.

### 별도 기술 발굴 (중요도 순)
GitHub 공개 검색 created:2026-11-22..2026-12-22 stars:>30 각 4~5개: AI agent orchestration, MCP coding agent, reverse engineering code graph, code graph, app reconstruction, game development agent, workflow automation n8n, workflow automation, visual regression UI, UI screenshot comparison, testing security LLM, local LLM inference, data automation. 역공학 복합/앱 재현/n8n 복합/UI 검색 0, code graph 별도 쿼리 4개로 RemGraph/SpannerCG 확보; 나머지 무관/위험/기존 제외. 웹 별도 검색 병행. API 검색 응답 자체는 created/stars 없어서 후보별 repo metadata 조회, 증가량 별도 B 수치가 없으면 미확인. A 목록 밖이라는 뜻이며 공식 포함 여부 미확인. 조회 오전 10:01~10시대 KST. 7개 README·LICENSE 원문 일부 및 최근 commit 개별 확인(awesome-evals CC0 선언문, RemGraph LICENSE-MIT 대체), release 4/7. 전체 성능·비용·기기 실행 UNMEASURED/NOT_RUN.

| 기술 URL | 생성일 (UTC) | 스타 관측 | LICENSE | 최근 commit | release | 기능·환경·검증 |
|---|---|---|---|---|---|---|
| https://github.com/HungNguyenThac/rem-graph | 2026-11-22 UTC | 48 API / 증가 미확인 | MIT (LICENSE-MIT; LICENSE 404) | 87684834812803d817fabc907f2a78a9c44d8031 | v1.1.0 12/18 KST | 로컬 Rust/SQLite 코드그래프, worktree 레이어, 호출·영향 범위. Windows PowerShell 5.1+ 표기, 선택적 32MB 임베딩. README 저자 52.6~61.2% 토큰 감소/12과제 주장 독립 미검증. 동일 공개 합성 코드 10개 과제에서 기존 grep/CodeGraph 대비 토큰·정답·시간·RAM·누락/오탐 측정; 설치/훅/외부전송 금지. 우선 비교. |
| https://github.com/clipy-recorder/clipy | 2026-11-22 UTC | 4,950 API / B 4,949 +563 | Apache-2.0 | db7cee28f9c0f6b5bbc9b91addb76cf6bee46073 | v1.1.103 12/11 KST | 화면·음성→타임스탬프/스크린샷/전사 AREC. 로컬 CLI/desktop Windows, FFmpeg·전사 모델 필요, 온라인 공유는 별도. 5개 합성 버그에서 재현율·민감정보 마스킹·네트워크 차단·파일 크기 비교. 우선 비교, 공유 링크/유료 API 금지. |
| https://github.com/benchflow-ai/awesome-evals | 2026-06-24 UTC | 1,348 API / B 1,344 +258 | CC0-1.0 목록/노트 (원문); 연결 자료 별도 권리 | bfd934c073b359858998bbc4965abfb01cf57078 | 404 미확인 | 평가 방법·패턴·자료 목록. 읽기만 하면 GPU 불필요, 예제 실행은 모델/비용 별도. 합성 평가 10건의 기준·정답·오탐·재현성 체크리스트 비교. 우선 문서 비교. |
| https://github.com/cloudspannerecosystem/spannercg | 2026-11-30 UTC | 1,380 API / B 1,343 +855 | MIT | b4f30132ff1c80596efc96154861bfd3c344b17d | 404 미확인 | 공유 코드그래프, Node 22.16+, Cloud Spanner 또는 Docker Spanner Omni; 클라우드 비용/고객 코드 전송 금지·Docker 금지. RemGraph/CodeGraph와 설계만 비교 HOLD. |
| https://github.com/ssesweb/local-mcp | 2026-12-03 UTC | 511 API / 증가 미확인 | Apache-2.0 | a8c8155ae35a440de073d99b46e53d6591eb35e8 | v0.3.0 12/19 KST | Windows 네이티브 로컬 MCP 브리지/파일·셸·화면·세션. 터널·비밀·권한 경계 검증 필요, 설치/원격 연결 HOLD. |
| https://github.com/ndragun92/gamedev-craft | 2026-12-17 UTC | 296 API / 증가 미확인 | MIT | 81f8576c1e7e24d97fc2ea39621a369d3888f760 | 404 미확인 | 20 스킬/60 교훈 README 자체 집계, 게임 UX/출시 전 감사·테스트 명세. Markdown 읽기 적합, 실제 모델 비용 미검증; 기존 DEV-07 문서 보강. |
| https://github.com/facebookresearch/agentbox | 2026-11-24 UTC | 37 API / 증가 미확인 | Apache-2.0 | 6bb42d8b43aeb9d45ba350c42ed18cdd6271635d | v0.0.0 11/25 KST | HPC Linux/Apptainer 격리·분산 작업자 Python 3.12+, Windows 미지원. 설치 HOLD; 격리/테스트 데이터 접근 통제 설계 참고. |

출처: https://github.com/cloudspannerecosystem/spannercg ; https://github.com/clipy-recorder/clipy ; https://github.com/HungNguyenThac/rem-graph ; https://github.com/benchflow-ai/awesome-evals ; https://github.com/ssesweb/local-mcp ; https://github.com/facebookresearch/agentbox ; https://github.com/ndragun92/gamedev-craft . 상위 3개 최소 시험은 위 표. 핵심 새 발견 RemGraph 저자 비용 절감 수치는 자체 실험으로 우리 환경 보장 아님. A 변화: Cinetic +1926, 전일 보고 +1369 (서로 다른 일별 표시, 총수 차이와 동일하지 않음); Cinetic release 그대로. GNM HEAD 변경. n8n https://github.com/n8n-io/n8n/releases/ 2.50.17 12/21 실행 데이터 스트리밍/자격증명 UI 수정; REST latest 3.6.8(12/18), 별도 v2 계열. n8n HEAD 06f42f604412194d62c30789fa34f2bf9ebbb769; README, LICENSE.md/ LICENSE_EE.md 일부 확인, Sustainable Use License + Enterprise 제한, 무료 상업 호스팅 단정 금지. API 총 214885, 증가 미확인.

### 분석 — 기존 프로젝트 연계
| 적용 프로젝트 | 기술 원본 URL | 활용 기능 | 판단 | 검증 상태 |
|---|---|---|---|---|
| HAE·IAE_dev·SOVIA·MLA·EAI | https://github.com/HungNguyenThac/rem-graph | caller/callee·변경 영향 지도·분리 worktree 컨텍스트 | CodeGraph 대비 합성 비교; 훅·설치 금지 | README·LICENSE 원문 일부·최근 commit 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| REA_WEB·FFAX·HAE·SOVIA | https://github.com/clipy-recorder/clipy | UI 버그 재현 증거(시간·스크린샷·전사)와 수정 후 동일 재현 | 합성 영상 로컬 비교; 외부 공유 금지 | README·LICENSE 원문 일부·최근 commit 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| HAE·MLA·EAI·IAE_dev | https://github.com/benchflow-ai/awesome-evals | 평가 정답·실패 시나리오·재현성·판정자 편향 체크리스트 | 문서 비교; 예제 실행/모델 호출 금지 | README·LICENSE 원문 일부·최근 commit 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| HAE·IAE_dev·SOVIA | https://github.com/cloudspannerecosystem/spannercg | 공용 코드그래프 인덱스와 로컬 코드그래프 구조 비교 | Cloud/Docker 제약 HOLD | README·LICENSE 원문 일부·최근 commit 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| HAE·LA·IAE_dev | https://github.com/ssesweb/local-mcp | 파일·셸·화면 연결 및 승인·거부·취소·로그 경계 연구 | 터널/설치/권한 변경 HOLD | README·LICENSE 원문 일부·최근 commit 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| REA_WEB·FFAX·IAE_dev | https://github.com/ndragun92/gamedev-craft | 게임 UX·성능·출시 전 증거 중심 감사 스킬 | 문서 비교; 기존 DEV-07 보강 | README·LICENSE 원문 일부·최근 commit 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| HAE·SOVIA·IAE_dev | https://github.com/facebookresearch/agentbox | 작업자 격리·정답 데이터 접근 경계 | Linux/컨테이너 제한 HOLD | README·LICENSE 원문 일부·최근 commit 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| SOVIA·MLA·EAI | https://github.com/NVIDIA/garak | 허가된 자체 합성 LLM 안전성·데이터 노출 회귀 기준 | 평가 설계만; 실제 공격·외부 호출 금지 | README·LICENSE 원문 일부·최근 commit 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| REA_WEB·FFAX | https://github.com/MengTo/Skills | 자체 레퍼런스의 타이포·모션·게임 UI 품질 기준 | 라이선스와 개별 자산 권리 확인 후 문서 비교 | README·LICENSE 원문 일부·최근 commit 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| DBVORA·KIC·candle_scraper | https://github.com/ZhuLinsen/daily_stock_analysis | 다중 소스 데이터 신선도·결측·중복·알림 구조 비교 | 합성 금융 데이터만; API·주문 금지 | README·LICENSE 원문 일부·최근 commit 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
| HAE·IAE_dev | https://github.com/n8n-io/n8n | 12/21 v2.50.17 실행 데이터 스트리밍·자격증명 편집 보호 | 문서 비교; fair-code 상용 호스팅 HOLD | README·LICENSE 원문 일부·최근 commit 확인; 제품 최신 코드/Windows 실행 NOT_RUN |
PayPal·UGREEN 신규 유의미 근거 부족 NO_CHANGE (기존 연계 유지). 중앙 정본 kmong-productization HEAD 4a1a013a323a267fba80bccebdc330b2f19609ba, AGENTS/STATUS/정본 §0J·§0E 앞부분 읽기 전용 확인. 개별 제품 원본 최신 HEAD/코드 비교 NOT_RUN. 모든 연계는 가설, 제품 코드·권한·CI·배포 변경 없음. [연계 원장](../TECH_PROJECT_LINKAGE.md).

### 제안 — 독립 상품 TOP3
| 기존 후보 보강 | 원본·관찰일 | 고객 | 납품물 | 가격·기간·난이도 추정 | 권리·위험 | 차별화·필수 검증 |
|---|---|---|---|---|---|---|
| DEV-03 기존 코드/SQL 의존성 지도 보강 | https://github.com/HungNguyenThac/rem-graph · 2026-12-22 | 소형 개발팀·유지보수 담당 | 호출 관계 지도·변경 영향·온보딩 리포트, 원본 미수정 | 6만~18만원 (기준 추정 12만~36만원의 50%)/2~4일/중상 | MIT, 고지/종속물·임베딩 권리 및 고객 코드 접근 권리 | 동일 코드 합성 정답 기준 영향 경로 누락/오탐·토큰·RAM·외부전송 0 비교 |
| WEB-01/DEV-06 기존 회귀·유지보수 감사 보강 | https://github.com/clipy-recorder/clipy · 2026-12-22 | 웹 제작사·SaaS QA | 타임스탬프·스크린샷·재현 절차·수정 후 비교 보고서 | 4만~12만원 (기준 추정 8만~24만원의 50%)/1~3일/중 | Apache-2.0, NOTICE 해당 여부·영상/음성·FFmpeg/모델 권리; 클라우드 업로드 제외 | 영상→재현 명세, 5개 합성 버그 검출/마스킹/네트워크 차단 |
| DEV-02 기존 AI 개발환경 검수 보강 | https://github.com/benchflow-ai/awesome-evals · 2026-12-22 | AI 에이전트 개발팀·자동화 담당 | 10개 합성 평가 시나리오·채점표·실패 증거·개선 우선순위 | 5만~15만원 (기준 추정 10만~30만원의 50%)/2~4일/중상 | CC0 목록/주석; 연결 자료·코드·모델 라이선스 별도 | 단순 점수 대신 정답·오탐·평가자 편향·비용/재현성 기준, 실제 결과 미검증 |
신규 SKU 0, 기존 후보 보강 3; 가격 및 기간 미실측, 50% 정책 적용 산술 제안, 상업권·시장성·수용조건 UNASSESSED. 기존 30개 마스터 보존, 69개 초기 원본 이력 보존 대상. 공개 원본 외 고객/비공개 코드 수집·공개 없음; 설치/유료 API 없음.


## DAILY-2026-12-23 — 일간 TOP20 (KST)

- 조사 시작 09:56 KST. 공식 https://github.com/trending?since=daily 직접 열기 Internal Error (원인 미확인); 공식 기본 URL https://github.com/trending 에서 Spoken Language Any / Date range Today 20개 실제 순서·표시 증가 확인. 영어 필터 검색 결과는 전체 순위에서 제외. 공식 페이지 자체 집계 시각 미표시; 개별 조회 종료 분 단위 미기록. 일/주/월 중 이번은 Today만.
- 사실: 아래 20개 각각 README 앞부분·LICENSE 원문 일부·최근 커밋을 GitHub에서 조회. latest 릴리스 12/20 확인; 나머지 URL 접근 실패(릴리스 없음 단정 금지). 최근 커밋 조회는 default branch 결과, 릴리스 태그와 구분. 종속 라이선스/실행 NOT_RUN.

| 공식 순위 | 원본 | 총 스타 | 표시 증가 | 기능/사례 | LICENSE | 최근 커밋 | latest 릴리스 |
|---:|---|---:|---:|---|---|---|---|
| 1 | https://github.com/NVIDIA/NOCA | 8689 | +2518 | 격리된 PC 에이전트; 승인·실행 증거 | Apache-2.0 | ae9ed5d148dfca28a785139aa37b3e50e23b9c1e | v0.0.1 |
| 2 | https://github.com/google/GNM | 8190 | +2312 | 3D 인체·얼굴 모델; 디지털 휴먼 | Apache-2.0 | 69a73d4e70c0daacdb2af9e71cc8e52260868781 | 미확인 |
| 3 | https://github.com/deepseek-ai/3FS | 12118 | +568 | 분산 저장소; AI 학습 데이터 I/O | MIT | a17ef08a098acd5427c9179dbed7c3d82335e3f7 | 미확인 |
| 4 | https://github.com/kalil0321/reverse-api-engineer | 7772 | +324 | 허가된 웹 API 분석·타입 클라이언트 연구 | MIT | 22e4f2d0e3f2bda5fc52a9c4e9c81bbb6a859ee1 | 미확인 |
| 5 | https://github.com/google/skills | 26713 | +117 | Google 기술용 에이전트 지침 | Apache-2.0 | 800a8dc94c0853ddf23b9efd788eb95390b3f8e6 | 미확인 |
| 6 | https://github.com/HKUDS/Vibe-Trading | 42401 | +838 | 금융 연구·백테스트 | MIT | 5dc5c03acc4b36211cf2fcf1e65fe936c71a6ade | v0.1.21 |
| 7 | https://github.com/NVIDIA/garak | 12508 | +1025 | 허가된 LLM 안전성 평가 | Apache-2.0 | c4f36935c6420af192cd3668bb9b785e8284653d | v0.18.0 |
| 8 | https://github.com/google-research/harness2 | 32411 | +510 | 에이전트 하네스 최적화 연구 | Apache-2.0 | 6868817518876de8fd170c6a8354daca273b6191 | 미확인 |
| 9 | https://github.com/alibaba/open-code-review | 59977 | +63 | 정적 규칙+LLM 코드 검수·근거 | Apache-2.0 | b4f617a60f22ba6f158e41b7a3884681cac18ce0 | v1.15.0 (12/22 페이지 표시) |
| 10 | https://github.com/openhackai/OpenHack | 4968 | +1089 | 허가된 소스 보안 평가 | AGPL-3.0 | 2789eadd8e41e8c15444a835f25f46a30a4cefe0 | 미확인 |
| 11 | https://github.com/MengTo/Skills | 13143 | +920 | UI·게임·영상 디자인 스킬 | MIT | e822e1e038c94172ed35ecf986c81249795bb7a8 | bw |
| 12 | https://github.com/1jehuang/jcode | 23735 | +338 | 병렬 코딩 에이전트 하네스 | MIT | 7a003ee15d2e1321b86cf6d5a63081d3ea98ec60 | v1.11.7 |
| 13 | https://github.com/twbs/bootstrap | 175383 | +22 | 반응형 웹 UI 프레임워크 | MIT | bdf3be469541fe72d20264b6b2fdff07a8e80959 | v5.3.9 |
| 14 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | 167299 | +432 | 디자인 검색·접근성·UI 지침 | MIT | dfb47a4fd6861a50da10e1591ea78d74fe583e1b | v2.15.0 (8/13 페이지 표시) |
| 15 | https://github.com/fastrepl/anarlog | 13251 | +802 | 로컬 우선 회의 기록 | MIT | 923e112778c20b9592e0fcc29cfd797c45183c20 | desktop_v2.0.20 |
| 16 | https://github.com/earendil-works/pi | 128518 | +321 | LLM API·에이전트 루프·CLI | MIT | 975c2f272714b7676eb634510e4646b7b18d2aa5 | v1.11.0 |
| 17 | https://github.com/Jakubantalik/transitions.dev | 7445 | +127 | CSS 모션·인터랙션 구현 | 혼합: 도구 MIT/전환 라이브러리 경쟁 재배포 제한 | 8c8f245403616eea5196c07d62f91f67522d5efd | 미확인 |
| 18 | https://github.com/vitejs/vite | 84778 | +42 | 웹 개발 서버·번들링 | MIT | 9bf54fbb0d5b51cafc6032c589d466df2a3f1021 | v8.4.5 |
| 19 | https://github.com/Leonxlnx/cinetic | 10417 | +1949 | 코드 기반 홍보 영상 | MIT | 3f7836b6b7b49f09c4b9768d8930b1ca8004164b | v3.0.0 |
| 20 | https://github.com/hacksider/Deep-Live-Cam | 100631 | +417 | 얼굴 합성 연구; 초상권·동의 필수 | AGPL-3.0 | b8ecb07079e4659ba186cd1a1b47b483b2081b94 | 미확인 |

### 외부 출처 (공식과 분리)
A https://trending.ddewhurst.com/ : 12/23 09:00 KST(00:00 UTC) 기준, GitHub Trending/API 표시 증가 내림차순, 20개 +14,734. 공식과 동일 원자료라 독립 교차증거 아님.
| 외부 A | 원본 | 총 스타 | 표시 증가 |
|---:|---|---:|---:|
| 1 | https://github.com/NVIDIA/NOCA | 8677 | +2518 |
| 2 | https://github.com/google/GNM | 8187 | +2312 |
| 3 | https://github.com/Leonxlnx/cinetic | 10414 | +1949 |
| 4 | https://github.com/openhackai/OpenHack | 4964 | +1089 |
| 5 | https://github.com/NVIDIA/garak | 12505 | +1025 |
| 6 | https://github.com/MengTo/Skills | 13143 | +920 |
| 7 | https://github.com/HKUDS/Vibe-Trading | 42397 | +838 |
| 8 | https://github.com/fastrepl/anarlog | 13249 | +802 |
| 9 | https://github.com/deepseek-ai/3FS | 12117 | +568 |
| 10 | https://github.com/google-research/harness2 | 32405 | +510 |
| 11 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | 167298 | +432 |
| 12 | https://github.com/hacksider/Deep-Live-Cam | 100630 | +417 |
| 13 | https://github.com/1jehuang/jcode | 23735 | +338 |
| 14 | https://github.com/kalil0321/reverse-api-engineer | 7767 | +324 |
| 15 | https://github.com/earendil-works/pi | 128515 | +321 |
| 16 | https://github.com/Jakubantalik/transitions.dev | 7444 | +127 |
| 17 | https://github.com/google/skills | 26712 | +117 |
| 18 | https://github.com/alibaba/open-code-review | 59976 | +63 |
| 19 | https://github.com/vitejs/vite | 84777 | +42 |
| 20 | https://github.com/twbs/bootstrap | 175383 | +22 |

B https://trendrepo.dev/ : US Pacific 자정 이후 부분일 증가, Above pace 순; 최초 페이지 갱신 12/22 23:20 UTC=12/23 08:20 KST. 재조회 결과 순위·수치가 변했고 해당 재조회 갱신시각은 미확인; 아래는 재조회 발췌 단일 세트로 최초 수치와 합산하지 않음. 순위 22 transitions.dev 7445/+268, 24 zword 5249/+344, 27 open-code-review 59977/+204. B 비선정 원본 owner·개별 검증 NOT_RUN; 이름만 유지.
| B 순위 | 이름 | 총 스타 | Today | Above pace |
|---:|---|---:|---:|---:|
| 1 | open-ui | 2682 | +2003 | +1541 |
| 2 | blood | 3738 | +931 | +885 |
| 3 | reverse-api-engineer | 7771 | +946 | +739 |
| 4 | ps5-jailbreak | 723 | +723 | +723 |
| 5 | Rxinns-video-museum | 882 | +720 | +644 |
| 6 | crypto-notes | 578 | +578 | +578 |
| 7 | wingsuit | 564 | +564 | +564 |
| 8 | claude-lean | 507 | +494 | +494 |
| 9 | Quasarr | 653 | +474 | +473 |
| 10 | ui-ux-pro-max-skill | 167298 | +696 | +420 |
| 11 | WinRust | 8864 | +849 | +409 |
| 12 | dsh-uumit-remote | 919 | +370 | +369 |
| 13 | GestaltX | 10440 | +347 | +321 |
| 14 | webrouter | 249 | +1 | +298 |
| 15 | AutoRAG | 6104 | +42 | +284 |
| 16 | elnino | 287 | +280 | +278 |
| 17 | Spiritual-Spell-Red-Teaming | 6091 | +268 | +250 |
| 18 | skillblock | 250 | +243 | +242 |
| 19 | winutil | 68818 | +303 | +234 |
| 20 | ZDTaichu5.1-4B | 466 | +315 | +216 |

C https://zhuikan.com/zh/ : 12/22 날짜 보드 요약, 독립 스냅샷 차분. 예정 02:00/14:00 UTC=11:00/23:00 KST, 실제 개별 시각 미표시. 12/22 직접 날짜 URL 접근 실패했으나 날짜별 요약 검색 결과 확인. 12/23 보드는 조사 시각과 스냅샷 귀속 불명확해 제외. 순위는 12/22 요약 표시 순서, 전체 상세 원본 검증 NOT_RUN.
1. https://github.com/the-shop/mitnc +4321
2. https://github.com/stablyai/orca +3355
3. https://github.com/anthropics/rattle +3209
4. https://github.com/google/GNM +2461
5. https://github.com/walidboulanouar/freefall +2038
6. https://github.com/Leonxlnx/cinetic +1977
7. https://github.com/Ray-lea/Argus +1845
8. https://github.com/jonathanmuller/NoModem +1684
9. https://github.com/debpalash/VoiceStudio +1615
10. https://github.com/twobirdsfly/Hentai-Park +1585
추가 GitTrend https://gittrend.io/ 12/21 star velocity 보드(시각/타임존 미표시): #1 mitnc +6.8k, #2 open-skydive +3.8k, #3 NOCA +3.6k, #4 rattle +3.9k, #5 orca +3.1k; 과거 보드 참고만, 오늘 순위 아님.

### 독립 발굴 — 7개 연구 후보 (공식 20 밖)
GitHub 공개 repo 검색: created:>=2026-11-23 stars:>=100 sort:stars-desc 및 coding agent/MCP/code graph reverse engineering/n8n workflow/visual regression UI/testing security/local LLM/data automation 각각 최근30일 검색; 검색 결과 축약 메타데이터에는 생성일·스타수 미제공, 웹 검색 및 개별 README/라이선스/commit 병행. 최근 중요 릴리스는 공식 목록과 별도 분석. 분야별 웹 검색도 수행(게임 재구현 포함). 일부 후보 정확 생성일·증가량 미확인. 기간 증가 추정 금지. 확인 기준 12/23 오전 KST, 정확 후보별 분 시각 미기록. B 수치는 위 재조회 기준. 7개 모두 latest 릴리스 URL 접근 실패, GameFrame LICENSE 404. 나머지 LICENSE 원문 일부 확인. 설치/실행/비용/속도 UNMEASURED.
| 중요도 | 원본 | 생성 정보 | 스타 총수/기간 증가 | LICENSE | 최근 커밋 | 기능·환경·최소 비교시험 |
|---:|---|---|---|---|---|---|
| 1 | https://github.com/sai2fast/zword | 15일령(B) | 5249 / B +344 (#24, 7d +2138) | Apache-2.0 | 9c1c018516588125ae42fa8869b19bb490ae880b | Rust CLI·MCP, Windows 지원 표기; 허가된 바이너리의 분석 증거·complete/partial 상태. REA_WEB과 비교; 실제 속도 저자 주장만. 자체 합성 바이너리 5개로 함수·참조·정확도/시간/RAM 비교. |
| 2 | https://github.com/MorMar7/marrow-rea-studio | 정확 생성일 미확인; 최근30일 검색 반환 | 미확인 / 미확인 | MIT | cb16ff9e68af46de93a24e93e32e22a21a2aaa61 | REA 6.8.0 기반 GUI, 229 도구(README 주장), 자체 분석 엔진 아님. Windows 지원 표기, REA 별도 설치·권리 필요. REA_WEB 직접 경쟁/보완 비교; 독립 REA 엔진 권리 별도. 자체 예제 5개로 표시·오류·근거 비교. |
| 3 | https://github.com/chen9965/skillblock | 5일령(B) | 250 / B +243 (#18) | MIT | 58bbed975d1fc50819ddf9be045de63ab7d68cdb | 스킬 숨은 광고·강제 추천·추천인 링크를 파일/행 단위로 찾는 에이전트 스킬. 별도 API 키 없음, 기존 모델 비용은 발생 가능. HAE·SOVIA·IAE_dev 공급망 검사 보완. 합성 스킬 10개에 광고/정상 인용/간접 참조를 섞어 오탐·미탐·원본불변 확인. |
| 4 | https://github.com/JacobTheJacobs/claude-lean | 40일령(B), 기존 프로젝트 | 507 / B +494 (#8) | MIT | 7b0bc8b271009633d016505c821660b536a19b14 | Claude Code 전용 배경 요청·중복 메타데이터 절감; npm/Node 환경. 저자 자체 SWE-bench 33개 중 20개 성공 동일·비용 약20% 감소/시간24% 감소, 단일 예시 53% 토큰 감소. Codex에 직접 적용 불가, 설정 수정/외부 CLI/약관 검증 전 HOLD. 합성 동일 작업 10개 비교. |
| 5 | https://github.com/openai/mcpfs | 2026-12-01 22:52 UTC (12/02 07:52 KST) | 4194 (GitHub API) / 미확인 | Apache-2.0 | 48b359f59fb58b7d679594d42dadaa205fd2e62c | Linux FUSE/virtio-fs, Rust·C compiler/OpenSSL. MCP 자원/스킬을 파일로 표현하고 도구를 명령 형태로 제공; read-only 마운트가 도구 실행의 무해함을 보장하지 않음. HAE·LA 설계만 비교, Windows/VM 금지로 설치 HOLD. |
| 6 | https://github.com/Sir3x/zero-llm-n8n-workflows | 정확 생성일 미확인; 12/14 공개 소개 | 미확인 / 미확인 | MIT (템플릿) | 04d41de22299d10431eb48f980b454393bd2dbff | 결정론적 PDF·금액 대사·데이터 워크플로 9개 README 표시; Apify 유료 이벤트 엔진/상용 Docker 패키지 별도. 무료 로컬 구현 아이디어만 연구, 호출/설치 HOLD. 합성 청구서 20개로 금액·누락·중복 검증. |
| 7 | https://github.com/tanepiper/game-frame | 생성일 미확인 | 미확인 / 미확인 | LICENSE 조회 404 미확인 | c30e3fc95c748a8ec44e3989faafc4220895cbab | 게임 원본과 비교하는 재구현 검증 프레임워크; Ghidra/REA/Unicorn/DOSBox-X/86Box 등 요구, Bash·VM 제약. 권리 보유 자체 게임만 설계 참고, 재배포/설치 HOLD. |

### 중요 변화 및 분석
- OpenCodeReview v1.15.0 (12/22): https://github.com/alibaba/open-code-review/releases/tag/v1.15.0 코드 검색 세 라운드 후 근거 재평가·CI 수정, Windows/Codex 지원 표기. 현재 P2 독립 감사 대체 아님. 기존 원장에 있던 원본이므로 새 repo로 중복 추가하지 않음.
- UI UX Pro Max v2.15.0: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/releases/tag/v2.15.0 기존 8/13 표시 릴리스, 90개 검색 관련성 평가·출처/접근성 가이드(저자 자체 테스트). 오늘 신규 릴리스 아님. Transitions.dev README의 reduced-motion 및 무료/Pro 구분, LICENSE의 경쟁 재배포 제한 확인. 디자인 실기기 품질은 NOT_RUN.
- Zword·Marrow·SkillBlock TOP3: 권리 보유 합성 파일 비교/GUI 근거 표시 비교/읽기 전용 공급망 스킬 시험 우선. Zword 벤치마크는 저자 주장, 검증 전 우열·절감 수치 미확정. Claude Lean은 Claude 전용; Codex 한도 절감으로 외삽 금지. 현재 Windows 11/16GB/4GB VRAM에서 문서·경량 분석은 비교 가능성 추정, Linux/VM/Docker 의존 후보 HOLD.

### 기존 프로젝트 연계 (분석, 모두 도입 미승인)
| 적용 프로젝트 | 기술 원본 URL | 구체적 활용 | 판단 | 검증 상태 |
|---|---|---|---|---|
| REA_WEB·FFAX | https://github.com/Jakubantalik/transitions.dev | 전환·로딩·성공/오류 피드백·reduced-motion | 무료 허용 범위에서 자체 UI 비교, 경쟁 라이브러리 재배포 금지 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows 실행 NOT_RUN |
| REA_WEB·FFAX·HAE | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | 제품별 디자인 시스템·접근성·검색 기준 | 기존 레퍼런스 잠금/시각 회귀와 결합 연구 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows 실행 NOT_RUN |
| REA_WEB·IAE_dev | https://github.com/sai2fast/zword | 허가된 합성 바이너리 분석 결과와 원본 근거 대응 | 기존 REA와 비교시험; 재배포 권리·실행 검증 전 도입 금지 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows 실행 NOT_RUN |
| REA_WEB·FFAX | https://github.com/MorMar7/marrow-rea-studio | REA GUI, 도구 선택·오류/근거 표시 UX 비교 | 직접 경쟁·보완 검토; 별도 REA 권리 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows 실행 NOT_RUN |
| HAE·SOVIA·IAE_dev | https://github.com/chen9965/skillblock | 외부 스킬의 광고·간접 참조·공급망 지침 증거 감사 | 읽기 전용 합성 검사 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows 실행 NOT_RUN |
| HAE·SOVIA·IAE_dev | https://github.com/alibaba/open-code-review | 12/22 v1.15.0 근거 재평가 및 규칙+LLM 검수 | 기존 P2·독립 감사 보완만; 외부 모델/CI 변경 금지 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows 실행 NOT_RUN |
| HAE·IAE_dev | https://github.com/JacobTheJacobs/claude-lean | 불필요한 배경 요청·메타데이터 계측 방법 | Claude 전용, Codex 설정 적용 금지; 비용/약관 HOLD | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows 실행 NOT_RUN |
| HAE·LA·IAE_dev | https://github.com/openai/mcpfs | MCP 자원·도구 표현 및 승인 경계 비교 | Linux/VM 제약 HOLD | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows 실행 NOT_RUN |
| DBVORA·KIC·candle_scraper·PayPal | https://github.com/Sir3x/zero-llm-n8n-workflows | 결정론적 청구서 대사·데이터 검증 및 예외 라우팅 | 자체 합성 데이터 설계만; 유료 엔진·실거래 금지 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows 실행 NOT_RUN |
| REA_WEB·IAE_dev | https://github.com/tanepiper/game-frame | 자체 게임 기능 동등성·코어/프레임 계약 연구 | 라이선스 미확인 및 VM 제약 HOLD | README·commit 확인; LICENSE 미확인; 제품 코드/Windows 실행 NOT_RUN |
| HAE·IAE_dev | https://github.com/earendil-works/pi | 에이전트 루프·컨텍스트·CLI 확장 경계 | 기존 제품 직접 대체 아님; 문서 비교 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows 실행 NOT_RUN |
| REA_WEB·DBVORA | https://github.com/kalil0321/reverse-api-engineer | 자체 API 계약·타입 클라이언트 비교 | 허가된 자체 샘플만, 접근통제 우회·제3자 수집 금지 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows 실행 NOT_RUN |
UGREEN 신규 유의미 근거 부족 NO_CHANGE. 중앙 정본 HEAD 647c720a762d2f8b6f9cc933bd3e02fe9e6732a0 읽기 전용 확인, AGENTS/STATUS 앞부분, §0J/§0E 및 상품 마스터 읽기. 개별 제품 최신 HEAD/원본 코드 비교 NOT_RUN. [전체 연계 원장](../TECH_PROJECT_LINKAGE.md).

### 독립 상품 TOP3 (제안, 기존 후보 보강)
| 기존 후보 보강 | 원본·관찰일 | 고객 | 납품물 | 가격·기간·난이도 추정 | 권리·위험 | 차별화·필수 검증 |
|---|---|---|---|---|---|---|
| WEB-04 기존 UI 디자인 품질 감사 보강 | https://github.com/Jakubantalik/transitions.dev · 2026-12-23 | 소형 SaaS·웹 제작사 | 자체 UI 3~5개 인터랙션 수정안·전후 영상·접근성 검사 | 4만~15만원 / 1~3일 / 중 | 도구 MIT, 라이브러리 상용 제품 사용 가능 표기; 경쟁 라이브러리 재배포 제한·Pro 접근 별도 | reduced-motion·키보드·모바일·FPS/회귀, 자산 권리; 무료 범위만 |
| DEV-02 기존 AI 개발 스킬 감사 보강 | https://github.com/chen9965/skillblock · 2026-12-23 | AI 개발팀·프리랜서 | 스킬 10개 읽기 전용 감사·파일/행 증거·수정 제안 | 2.5만~12.5만원 / 1~2일 / 중 | MIT, 원본 스킬 권리·모델 비용/구독 약관 별도 | 광고와 정상 인용 구별, 간접 참조·오탐·미탐·원본 불변 |
| DEV-01/DEV-03 기존 코드 감사·구조 지도 보강 | https://github.com/sai2fast/zword · 2026-12-23 | 자체 소프트웨어 유지보수팀 | 허가된 자체 바이너리 기능/의존성 지도·불확실성 및 근거 보고서 | 5만~20만원 / 2~4일 / 상 | Apache-2.0, NOTICE 해당 여부·분석 대상 권리·영업비밀·계약 조건; 제3자 무단 분석 제외 | 정답 있는 자체 바이너리 5개로 함수/참조/근거 정확도·RAM, 미확인 부분 표기 |
가격은 추정 기준 범위에 50% 정책 적용, 시장·기간·실행·상업권 미검증. 기존 후보 3개 기능 보강, 신규 SKU 0. 상품화 게이트 UNASSESSED. 기존 마스터/조사 이력 유지. 설치·실행·유료 API·제품 코드·CI·권한·배포 변경·고객 원본 전송 없음. 신규 원본 URL 14개 색인 후보. 저장 여부는 실제 commit 및 readback에서 확인.


## 2026-12-24 — DAILY-2026-12-24 (10:04 KST 시작)

### 사실: 공식 TOP20
공식 https://github.com/trending Today/Spoken Language Any 열람 성공, 표시 순서 유지. 갱신시각 미표시; 열람은 10시대 KST, 별도 24h 증가 재계산 아님. 전일과 동일 20개 이름/순서, 표시 수치 변동. 20개 README·LICENSE 앞부분·기본 브랜치 최신 commit 개별 조회. release/latest 성공 13/20, 7개 접근 실패(릴리스 부재로 단정 금지).

| 순위 | 원본 | 총 스타 | Today 표시 | 핵심/사례 | LICENSE 일부 | HEAD | latest release |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | https://github.com/NVIDIA/NOCA | 11013 | +2976 | 격리 PC 에이전트/승인형 업무 | Apache-2.0 | 0807956d52a0da2664259973ceb5d1e9122dd00f | v0.0.2 |
| 2 | https://github.com/google/GNM | 8927 | +1059 | 3D 인체 모델/디지털 휴먼 | Apache-2.0 | 69a73d4e70c0daacdb2af9e71cc8e52260868781 | 미확인 |
| 3 | https://github.com/deepseek-ai/3FS | 12520 | +494 | 분산 파일시스템/학습 저장 | MIT | 721c286b1c0ae99b7d2540bf40e2f954514ea707 | 미확인 |
| 4 | https://github.com/kalil0321/reverse-api-engineer | 8473 | +851 | 허가된 자체 API 계약 분석 | MIT | 2fdabfae9fa7bd3ac85d8f502f8a91ac22ffc639 | v0.19.0 |
| 5 | https://github.com/google/skills | 27130 | +430 | Google 개발 스킬/업무 가이드 | Apache-2.0 | 1b23be6297ecd234c1c6844b7222c5c2239a0c98 | 미확인 |
| 6 | https://github.com/HKUDS/Vibe-Trading | 43099 | +744 | 금융 연구/합성 백테스트 | MIT | 3177e156e4914069669779e0734396a993195b30 | v0.1.21 |
| 7 | https://github.com/NVIDIA/garak | 12889 | +508 | LLM 안전성 회귀 평가 | Apache-2.0 | c4f36935c6420af192cd3668bb9b785e8284653d | v0.18.0 |
| 8 | https://github.com/google-research/harness2 | 33013 | +839 | 에이전트 하네스 최적화 연구 | Apache-2.0 | 6868817518876de8fd170c6a8354daca273b6191 | 미확인 |
| 9 | https://github.com/alibaba/open-code-review | 60322 | +419 | 정적 규칙+AI 코드 리뷰 | Apache-2.0 | a5f10efa1469f3e59fde8b6326e674a8eafb448c | v1.15.1 |
| 10 | https://github.com/openhackai/OpenHack | 5713 | +821 | 허가된 보안 평가 | AGPL-3.0 | b969e92ef10d85e7d09cd8c68bdb72fb4bdd1176 | 미확인 |
| 11 | https://github.com/MengTo/Skills | 13642 | +571 | UI·영상·게임 디자인 스킬 | MIT | e822e1e038c94172ed35ecf986c81249795bb7a8 | bw |
| 12 | https://github.com/1jehuang/jcode | 23948 | +269 | Rust 코딩 에이전트 작업 관리 | MIT | bc4569032bb730eb4f8263c5a40954bb4c1a8233 | v1.11.7 |
| 13 | https://github.com/twbs/bootstrap | 175640 | +310 | 반응형 웹 UI | MIT | 47b59d6a50f7a8623a2c7abf479cd343f52bf99c | v5.3.9 |
| 14 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | 168430 | +1255 | 디자인 시스템·접근성 가이드 | MIT | 96cb393334889490f551333ebbc0257852df712e | v2.15.0 |
| 15 | https://github.com/fastrepl/anarlog | 13777 | +648 | 로컬 회의록·전사 | MIT | 9bbb7ab19c379b246b253877747171ed287dec34 | desktop_v2.0.21 |
| 16 | https://github.com/earendil-works/pi | 128932 | +534 | 에이전트 SDK/CLI | MIT | a6f957f279b5ae6285b0e72070719d962ba17c20 | v1.11.0 |
| 17 | https://github.com/Jakubantalik/transitions.dev | 7874 | +495 | CSS UI 모션 | 혼합: 도구 MIT, 경쟁 라이브러리 재배포 제한 | b5a62e101c4dab56a63be5fd7839378131ebbeb7 | 미확인 |
| 18 | https://github.com/vitejs/vite | 85020 | +291 | 웹 개발·빌드 | MIT | 46e06b19a2c4052e51b7a40f60644c0a1e2eccda | v8.4.5 |
| 19 | https://github.com/Leonxlnx/cinetic | 11506 | +1287 | 제품 홍보 영상 제작 | MIT | 3f7836b6b7b49f09c4b9768d8930b1ca8004164b | v3.0.0 |
| 20 | https://github.com/hacksider/Deep-Live-Cam | 101456 | +858 | 동의 기반 얼굴 합성 연구 | AGPL-3.0 | b8ecb07079e4659ba186cd1a1b47b483b2081b94 | 미확인 |

### 외부 출처 분리
A https://trending.ddewhurst.com/ 12/24 09:00 KST, 표시 증가순 23개; 사이트 헤더 +7233, 합산 재계산하지 않음. GitHub Trending/API 원자료라 독립 증거 아님. 공식 페이지와 다른 표본/시각.
| 외부 순위 | 원본 | Today |
| --- | --- | --- |
| 1 | https://github.com/NVIDIA/NOCA | +2957 |
| 2 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | +1249 |
| 3 | https://github.com/kalil0321/reverse-api-engineer | +851 |
| 4 | https://github.com/ruvnet/RuView | +649 |
| 5 | https://github.com/earendil-works/pi | +526 |
| 6 | https://github.com/alibaba/open-code-review | +414 |
| 7 | https://github.com/mrdoob/three.js | +150 |
| 8 | https://github.com/n8n-io/n8n | +139 |
| 9 | https://github.com/vllm-project/vllm | +55 |
| 10 | https://github.com/golang/go | +45 |
| 11 | https://github.com/pydantic/pydantic | +34 |
| 12 | https://github.com/appwrite/appwrite | +34 |
| 13 | https://github.com/sveltejs/svelte | +24 |
| 14 | https://github.com/keycloak/keycloak | +23 |
| 15 | https://github.com/apache/kafka | +17 |
| 16 | https://github.com/electron/electron | +17 |
| 17 | https://github.com/mlflow/mlflow | +14 |
| 18 | https://github.com/gohugoio/hugo | +14 |
| 19 | https://github.com/mongodb/mongo | +7 |
| 20 | https://github.com/dmlc/xgboost | +5 |
| 21 | https://github.com/eslint/eslint | +4 |
| 22 | https://github.com/evanw/esbuild | +4 |
| 23 | https://github.com/solidjs/solid | +1 |

B https://trendrepo.dev/ 12/24 09:20 KST, 미국 Pacific 자정 이후 부분일, Above pace 정렬. 이름만 확인한 후보 원본/권리는 NOT_RUN, 동명이인 URL 임의 지정 금지.
| 외부 순위 | 표시명 | 총 스타 | Today | Above pace |
| --- | --- | --- | --- | --- |
| 1 | elio | 1603 | +1485 | +1485 |
| 2 | skyfall | 1853 | +1400 | +1186 |
| 3 | WinRust | 11450 | +2019 | +1055 |
| 4 | blood | 7342 | +2439 | +1013 |
| 5 | tailremote | 15095 | +1347 | +949 |
| 6 | lossless-scaling | 672 | +672 | +672 |
| 7 | forge-neo-remi | 4672 | +656 | +659 |
| 8 | Harmonic-Reasoning | 437 | +434 | +432 |
| 9 | usb-rea | 1405 | +549 | +382 |
| 10 | Rustyrar | 493 | +420 | +381 |
| 11 | Last-Drop | 383 | +382 | +381 |
| 12 | inferrax | 338 | +337 | +336 |
| 13 | sandbox-runtime | 7989 | +339 | +327 |
| 14 | open-remote | 881 | +545 | +316 |
| 15 | open-intelligent-ui | 1149 | +329 | +303 |
| 16 | slopsans | 417 | +335 | +279 |
| 17 | aidlc-workflows | 7058 | +286 | +221 |
| 18 | hacker-news-undocumented | 4119 | +233 | +217 |
| 19 | imsg | 215 | +215 | +215 |
| 20 | demolab | 8607 | +264 | +206 |

C https://zhuikan.com/b/daily/2026-12-23 독립 일간 스냅샷 차분, 예정 UTC 02/14 (KST 11/23시), 정확 보드 적용 시각 미표시. 아래 확인한 19개; 12/24 보드는 시각 귀속 불확실 제외. 서로 다른 지표 합산 금지.
| 외부 순위 | 원본 | 표시 증가 |
| --- | --- | --- |
| 1 | https://github.com/stablyai/orca | +4403 |
| 2 | https://github.com/NVIDIA/NOCA | +2876 |
| 3 | https://github.com/the-shop/mitnc | +2034 |
| 4 | https://github.com/ruvnet/RuView | +1812 |
| 5 | https://github.com/Ray-lea/Argus | +1642 |
| 6 | https://github.com/walidboulanouar/freefall | +1640 |
| 7 | https://github.com/ccch1mneyyy/dsh-Go | +1524 |
| 8 | https://github.com/HuhDept/WinRust | +1444 |
| 9 | https://github.com/anthropics/rattle | +1326 |
| 10 | https://github.com/Leonxlnx/cinetic | +1322 |
| 11 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | +1304 |
| 12 | https://github.com/Koimsurai/Arke | +1169 |
| 13 | https://github.com/google/GNM | +1144 |
| 14 | https://github.com/gelenmedya/rustyfiles | +1139 |
| 15 | https://github.com/BaaRai/ARTEX | +1054 |
| 16 | https://github.com/morluto/rea | +1035 |
| 17 | https://github.com/pingdotgg/t3code | +989 |
| 18 | https://github.com/PopostAI/popost | +935 |
| 19 | https://github.com/hacksider/Deep-Live-Cam | +932 |

### 독립 기술 발굴 (공식 TOP20 밖)
최근 30일 생성 GitHub 검색: AI coding agent, MCP agent, reverse engineering code graph, n8n workflow, visual regression UI, test automation security, local LLM, data automation; 추가 codegraph, visual regression, agent evals, MCP, workflow automation, UI design, local inference. 복합 코드그래프/UI 회귀/테스트 보안 검색 일부 0건; 별도 web 키워드 및 n8n release 검색 수행, 불완전한 검색 결과는 성장/생성 확정 아님. 10시대 KST 조회(후보별 분 미기록), 모든 실제 실행/절감 UNMEASURED/NOT_RUN.
| 우선 | 원본 | 스타/증가 출처 | 생성/릴리스 | HEAD | LICENSE | 기능/환경/최소 비교 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | https://github.com/PostHog/tastelab | 776 (GitHub 표시), 증가 미확인 | 정확 생성일 미확인; 최근 30일 검색 결과; v0.2.1 (12/21 페이지 표시) | 5a83a91710c380f80beda410a48583f079bc51c1 | LICENSE/MD/TXT 404 | 로컬 MCP 브라우저에서 UI 선택·문구 수정·주석·스케치, Windows x64 표기; 승인 단계 보완. 권리 미확인 설치/재배포 HOLD; 자체 시안 3→2 및 피드백 회수 시험 설계 |
| 2 | https://github.com/future-agi/omega | 2985 (GitHub API), 증가 미확인 | 12/10 16:24 KST 생성; latest 접근 실패 | 7a8d395b9aba9d19bbd08053443070005428153a | Apache-2.0 원문 일부 | Node 22.18+, TS/Python client; 장기 작업, 승인, 테스트/평가, 체크포인트. 기존 개발 검수 보완; 유료 모델/컨테이너 제외; 합성 작업 5개 도구 순서·중단·재개·실패 비교 |
| 3 | https://github.com/21ar/open-ui | 약 3600 (GitHub), 증가 미확인 | 정확 생성일 미확인; 최근 30일 검색 결과; latest 접근 실패 | e12565d59c7d980fa5bb6c4682a8d550dbc22db5 | LICENSE/MD 404 | README 2400+ 인터랙션/500+ 앱 주장; DESIGN.md 참조; 문서 열람 GPU 불필요. 원본 영상/브랜드/자산 재사용 금지; 자체 UI 3개 터치·키보드·reduced-motion 시험 |
| 4 | https://github.com/PopostAI/popost | 약 9900 (GitHub), 12/23 Rank Radar +935 (그 시점 총 9269) | 생성일 미확인; readme-media-20261214 (미디어 자료 릴리스) | a5118600c3602be5c5a59d7e421425f27c8c60f1 | Apache-2.0 기반 추가 제한 원문 확인 | Node ^20.19 또는 >=22.12; 자체 미디어·편집/출력, 모델/서비스 유료 가능; 자체 조직 내 유료 고객 작업 및 결과물 판매 허용, 소프트웨어 판매/외부 호스팅/상업 파생 배포는 별도 서면 허가; 타사 콘텐츠 복제 금지. 자체 영상 3개 편집·출력 비교, 외부 서비스 HOLD |

근거: 각 원본 README/LICENSE/commit, https://api.github.com/repos/future-agi/omega ; https://github.com/PostHog/tastelab/releases/tag/v0.2.1 ; https://github.com/PopostAI/popost/releases/tag/readme-media-20261214 . Popost은 호스팅·소프트웨어 판매 제한, 결과물 권리와 분리. 설치 및 자산 복제 금지.
### 변경된 릴리스
- https://github.com/NVIDIA/NOCA/releases/tag/v0.0.2 : SBOM/Windows 추출·스크린샷 좌표 개선, Codex 샌드박스 Docker 로컬 이미지 필요.
- https://github.com/alibaba/open-code-review/releases/tag/v1.15.1 : 도구 호출 상한 수정·설정 오류 세션 해제·OTEL metrics none 존중·근거 수집 이후 불필요 탐색 감소. 실제 정보유출/토큰 절감 미검증.
- https://github.com/fastrepl/anarlog/releases/tag/desktop_v2.0.21 : 12/23 새 릴리스, 상세 변경 미확인.
- https://github.com/kalil0321/reverse-api-engineer/releases/tag/v0.19.0 : 격리 실행/API 계약 연구, 제3자 무단 접근 금지.
- https://github.com/n8n-io/n8n/releases : 12/23 stable 3.7.5, v2.50.19, 3.8.1 pre-release 분리; 하위 워크플로 실행 데이터/자격증명 수정. fair-code/Enterprise 제한.
### 분석: 기존 프로젝트 연계
| 적용 프로젝트 | 기술 원본 URL | 구체적 활용 | 판단 | 검증 상태 |
| --- | --- | --- | --- | --- |
| REA_WEB·FFAX | https://github.com/PostHog/tastelab | 사용자 선택 및 문구·주석 피드백을 구현 전 수집 | 승인 잠금 보완 연구; 권리 HOLD | README·commit 확인, LICENSE 미확인; 제품/Windows NOT_RUN |
| HAE·SOVIA·IAE_dev·MLA·EAI | https://github.com/future-agi/omega | 장기 작업 체크포인트·승인·평가·실패 재개 | 기존 검수 절차와 비교; 설치/유료 호출 금지 | README·LICENSE 일부·commit 확인; 제품/Windows NOT_RUN |
| REA_WEB·FFAX | https://github.com/21ar/open-ui | 실제 인터랙션의 일반 패턴과 DESIGN.md 비교 | 자체 UI 구현만; 자산 재사용 권리 HOLD | README·commit 확인, LICENSE 미확인; 제품/Windows NOT_RUN |
| REA_WEB·FFAX | https://github.com/PopostAI/popost | 권리 보유 영상·이미지의 편집 가능한 제작 흐름 | Cinetic 비교, 엔진 판매/호스팅 HOLD | README·LICENSE·commit 확인; 제품/Windows NOT_RUN |
| HAE·LA·IAE_dev | https://github.com/NVIDIA/NOCA | v0.0.2 SBOM 및 스크린샷/좌표·격리 개선 | 문서 비교, Docker/VM 제약 HOLD | README·LICENSE 일부·commit·release 확인; 제품/Windows NOT_RUN |
| HAE·SOVIA·IAE_dev | https://github.com/alibaba/open-code-review | v1.15.1 도구 호출 상한·세션 해제·텔레메트리 설정 | 검수 보완, 독립 감사 대체 금지 | README·LICENSE 일부·commit·release 확인; 제품/Windows NOT_RUN |
| HAE·IAE_dev·DBVORA·PayPal | https://github.com/n8n-io/n8n | 12/23 v3.7.5/2.50.19 하위 워크플로 실행 데이터 및 자격증명 처리 | 합성 데이터 문서 비교; 상용 호스팅·실거래 HOLD | README·LICENSE.md 일부·commit·release 확인; 제품/Windows NOT_RUN |
| REA_WEB·DBVORA | https://github.com/kalil0321/reverse-api-engineer | v0.19.0 격리 실행과 API 계약 경계 연구 | 자체 허가된 테스트만 | README·LICENSE 일부·commit·release 확인; 제품/Windows NOT_RUN |

KIC·UGREEN·candle_scraper 신규 직접 근거 부족 NO_CHANGE. 중앙 정본 HEAD f80b36e21b079e7993ab5d995ee7a87a26658a5f, AGENTS/STATUS 앞부분·§0J/§0E 및 30개 상품 마스터 확인. 개별 제품 최신 코드 비교 NOT_RUN. [전체 연계 원장](../TECH_PROJECT_LINKAGE.md).
### 제안: 독립 상품 TOP3
| 기존 후보 | 원본·관찰일 | 고객 | 납품물 | 가격·기간·난이도 추정 | 권리·위험 | 차별화·검증 |
| --- | --- | --- | --- | --- | --- | --- |
| WEB-04 보강 | https://github.com/PostHog/tastelab · 2026-12-24 | 소형 SaaS·웹 제작사 | 자체 UI 시안 3→2, 선택/피드백 기록, 접근성 명세 | 4만~15만원 / 1~3일 / 중 | LICENSE 미확인, 도구 재배포 금지; 자체 산출물만 별도 검토 | 구현 전 승인 기준 잠금; 주석 보존·권리·실기기 검증 |
| DEV-02 보강 | https://github.com/future-agi/omega · 2026-12-24 | 소규모 AI 개발팀 | 합성 작업 5개 평가 시나리오·도구 순서·실패/재개 보고 | 5만~15만원 / 2~4일 / 중상 | Apache-2.0 고지/NOTICE 및 모델·종속물 별도 | 출력뿐 아니라 승인·중단·재현성 평가, 비용·Windows 확인 |
| MEDIA-03 보강 | https://github.com/PopostAI/popost · 2026-12-24 | 소형 SaaS·셀러 | 권리 보유 영상 15~30초 MP4·편집 명세 | 5만~10만원 / 1~3일 / 중 | 추가제한 라이선스: 내부 고객 제작 및 콘텐츠 판매 허용, 소프트웨어 판매·외부 호스팅 별도 허가 | 자체 소재만, 텍스트/타임라인 수정·폰트·음원·모델·출력 검증 |

기존 후보 보강 3개, 신규 SKU 0. 가격/기간은 추정(기존 50% 정책 수준), 시장·실행·권리 게이트 UNASSESSED. 신규 인덱스 25개(외부 목록만 확인 항목은 구분), 기존 69개 초기 이력 및 30개 마스터 보존. 코드/CI/권한/배포/설치/유료 호출/고객 원본 전송 없음. 원격 저장은 별도 검증 결과에 따름.


## DAILY-2026-12-25

- 조사 시작 09:57 KST; 후보별 정확 조회 분 미기록. 공식 https://github.com/trending (Today/Any), 18개 실제 표시; 19~20 미표시. 갱신 시각 미표시. 공식 순위 재정렬 금지. 이전 12/24 20개와 비교, Orca·DemoLab·Monty·Sandbox Runtime 등 재등장/신규 원본 확인. 공식 순위의 총 스타와 Today 증가량은 다른 출처 수치와 합산하지 않음.
- 중앙 정본 kmong-productization@abefa31a40c191b6f5665a7d9c314126f55947e9의 AGENTS/STATUS/정책·상품 마스터 조회. SOVIA 공개 README상 설계 단계/게이트웨이 미구현; ORBIT 연구 README 참고. 제품 실제 최신 코드와의 비교 NOT_RUN. 공개 설계 이상 비공개 정보 기록하지 않음.

### 사실 — 공식 Today
| 공식 순위 | 원본 URL | 총 스타 | Today 표시 증가 | 기능/사례 | LICENSE 확인 | README | 최근 commit | latest release |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | 170029 | +1251 | UI 설계·접근성 가이드 | MIT | 확인 | 26c1ca9b3fe6dd9fc50f51f924ee179800bd9444 | v2.15.0 |
| 2 | https://github.com/google-gemini/demolab | 9391 | +560 | Gemini 데모·웹 디자인·연구 스킬 | Apache-2.0 | 확인 | 19edd061dae1c4d792928177b7b8a16f0de8e7b6 | 404 미확인 |
| 3 | https://github.com/google/skills | 27447 | +267 | Google 제품 개발 가이드 | Apache-2.0 | 확인 | 89b3b354b947a4a19d5f729591f52c4542526eb4 | 404 미확인 |
| 4 | https://github.com/NVIDIA/NOCA | 12304 | +1669 | 격리 PC 에이전트·승인 흐름 | Apache-2.0 | 확인 | 0807956d52a0da2664259973ceb5d1e9122dd00f | v0.0.2 |
| 5 | https://github.com/earendil-works/pi | 129397 | +422 | 코딩 에이전트 루프·CLI | MIT | 확인 | 011a543e56dd40396cb22bc291880a418d9a971c | v1.11.0 |
| 6 | https://github.com/stablyai/orca | 210787 | +3035 | 다중 CLI 에이전트 운영·원격 UX | MIT | 확인 | c1c70ed7ddd3f2bf6620bac274aadd6d0a824624 | v1.4.322 (12/25 00:06 KST) |
| 7 | https://github.com/kalil0321/reverse-api-engineer | 10000 | +986 | 허가된 자체 웹 API 계약 연구 | MIT | 확인 | 3a4443a404ac90fe197e6cfadc04840a462d7c4c | v0.19.0 |
| 8 | https://github.com/f/prompts.chat | 181117 | +127 | 프롬프트 보관·공유 | MIT 코드/CC0 데이터 선언 | 확인 | 0b5fb18b0302d9d49e22eb5b7c9ab071885bf468 | 404 미확인 |
| 9 | https://github.com/hacksider/Deep-Live-Cam | 101901 | +450 | 동의 기반 얼굴 합성 연구 | AGPL-3.0 | 확인 | b8ecb07079e4659ba186cd1a1b47b483b2081b94 | 2.9 |
| 10 | https://github.com/alibaba/open-code-review | 60848 | +444 | 정적 분석·LLM 코드 검수 | Apache-2.0 | 확인 | c11be7a982bf241a14957c265e4fdeb242b280e6 | v1.15.1 |
| 11 | https://github.com/BerriAI/litellm | 65774 | +75 | 다중 모델 게이트웨이·비용/로그 | MIT 일반부/Enterprise 별도 | 확인 | 1c7ce1d04507aa6d60f06a329e21102c176d749c | v1.115.0 |
| 12 | https://github.com/fastrepl/anarlog | 14174 | +373 | 로컬 우선 회의 기록 | MIT | 확인 | ac057865f2b4f72950134904b3cc442b0648bcac | desktop_v2.0.21 |
| 13 | https://github.com/anthropics/skills | 211888 | +414 | 에이전트 업무별 스킬 | 루트 404; docx·skill-creator Apache-2.0 원문 일부, 나머지 개별 미확인 | 확인 | 719bc4d770751e89b8937629f83a2f87bcdef070 | 404 미확인 |
| 14 | https://github.com/pingdotgg/t3code | 111014 | +1051 | 다중 코딩 CLI·모바일 상태 관리 | MIT | 확인 | d0fb04dff072d23cc97ae5bf90d03aa2d6521cd1 | v0.1.17 |
| 15 | https://github.com/anthropics/sandbox-runtime | 8363 | +435 | OS 수준 파일·네트워크 접근 제한 | Apache-2.0 | 확인 | 47408b1994099a3c42dbb849e95d225dbfabaf2b | v0.0.84 |
| 16 | https://github.com/pydantic/monty | 9859 | +118 | Rust 기반 제한된 Python 실행기 | MIT | 확인 | 96f3a8edaf3fe794255a9a24c73f5b63a19c9e2a | v1.7.0 |
| 17 | https://github.com/Thysrael/Horizon | 16933 | +361 | 뉴스 집계·AI 브리핑 | MIT | 확인 | 4791f6bf46553cd46e2aef6ed8e6c0275745c208 | v2.0.0 (12/24 16:45 KST) |
| 18 | https://github.com/x119/OpenIHU | 228 | +37 | 차량 인포테인먼트 SDK 연구; 안전·권리 HOLD | 루트 LICENSE 404; 미확인 | 확인 | c66f53067735426f26921a8feee35b5ea079269f | 404 미확인 |

README 18/18 일부 확인, LICENSE 루트 16/18 및 anthropics/skills 개별 2개 원문 확인; OpenIHU 루트 미확인. commit 18/18; latest 13/18 성공 (404 5건은 미확인). 종속물 전체 감사/실행 NOT_RUN. 출처: 각 원본 GitHub API/README/LICENSE, https://github.com/trending.

### 외부 A (GitHub 원자료, 독립 증거 아님)
https://trending.ddewhurst.com/ 12/25 09:00 KST, Today 표시 스타 증가순. 사이트 합계 12474 표시, 행 수치 별도 보존.
| 외부 순위 | repo | 표시 증가 |
| --- | --- | --- |
| 1 | https://github.com/stablyai/orca | +3015 |
| 2 | https://github.com/NVIDIA/NOCA | +1654 |
| 3 | https://github.com/kalil0321/reverse-api-engineer | +1391 |
| 4 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | +1267 |
| 5 | https://github.com/pingdotgg/t3code | +1050 |
| 6 | https://github.com/google-gemini/demolab | +550 |
| 7 | https://github.com/hacksider/Deep-Live-Cam | +447 |
| 8 | https://github.com/alibaba/open-code-review | +440 |
| 9 | https://github.com/anthropics/sandbox-runtime | +429 |
| 10 | https://github.com/earendil-works/pi | +424 |
| 11 | https://github.com/anthropics/skills | +417 |
| 12 | https://github.com/fastrepl/anarlog | +378 |
| 13 | https://github.com/Thysrael/Horizon | +360 |
| 14 | https://github.com/google/skills | +265 |
| 15 | https://github.com/f/prompts.chat | +146 |
| 16 | https://github.com/pydantic/monty | +124 |
| 17 | https://github.com/BerriAI/litellm | +80 |
| 18 | https://github.com/x119/OpenIHU | +37 |

### 외부 B (독립 스타 이력)
https://trendrepo.dev/ 12/25 09:20 KST; 미국 태평양 자정부터 부분일, Above pace 순; 음수/이상치는 사이트 그대로, 원인 미검증. 이름만 보이는 비선정 repo 개별 검증 NOT_RUN.
| 순위 | 표시명 | 총 스타 | Today | Above pace |
| --- | --- | --- | --- | --- |
| 1 | Luna-Translator | 6967 | 543 | 2098 |
| 2 | Edge0 | 9721 | 167 | 1571 |
| 3 | dsh-desktop | 19030 | 59 | 1478 |
| 4 | omega | 4602 | 1447 | 1256 |
| 5 | paywall-expert | 1078 | 1075 | 1073 |
| 6 | moss | 1113 | 963 | 963 |
| 7 | alma | 934 | 934 | 934 |
| 8 | ExecOrchestra | 2403 | 169 | 828 |
| 9 | PC-PORT-GTA-VI | 773 | 773 | 773 |
| 10 | Orkas | 5438 | 11 | 728 |
| 11 | autoharness | 7788 | 32 | 713 |
| 12 | future-agi | 4759 | 727 | 593 |
| 13 | sandstorm | 5361 | 44 | 575 |
| 14 | utopia | 7160 | 2 | 540 |
| 15 | monid | 5456 | 20 | 465 |
| 16 | Deepgraph | 2424 | -3 | 454 |
| 17 | jiuwenswarm | 6470 | 9 | 449 |
| 18 | andee | 3666 | 0 | 444 |
| 19 | InWorld | 980 | 0 | 428 |
| 20 | heard | 1703 | -1 | 385 |

### 외부 C (독립 스냅샷 차분)
https://zhuikan.com/b/daily/2026-12-24 ; 02:00/14:00 UTC (11:00/23:00 KST) 예정 수집; 실제 스냅샷 기준시각 미표시. 최초 직접 열기 Internal Error, 검색 색인 경유 원본 조회 성공. 12/25 보드는 조사 시작 시점 이후 수집 가능성으로 제외. WinRust 다중 owner 동일/유사 데이터는 독립 성장으로 합산 금지.
| 순위 | 표시 원본 | 증가 |
| --- | --- | --- |
| 1 | https://github.com/anomalyco/blood | +3112 |
| 2 | https://github.com/ccch1mneyyy/dsh-Go | +2722 |
| 3 | https://github.com/HuhDept/WinRust | +2640 |
| 4 | https://github.com/Lemxy/WinRust | +2527 |
| 5 | https://github.com/The-Rustceeans/WinRust | +2526 |
| 6 | https://github.com/LewisOrton/tailremote | +1814 |
| 7 | https://github.com/NVIDIA/NOCA | +1805 |
| 8 | https://github.com/Ray-lea/Argus | +1751 |
| 9 | https://github.com/kalil0321/reverse-api-engineer | +1528 |
| 10 | https://github.com/stablyai/orca | +1264 |
| 11 | https://github.com/walidboulanouar/freefall | +1251 |
| 12 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | +1234 |
| 13 | https://github.com/alphaXiv/OpenResearch | +1184 |
| 14 | https://github.com/the-shop/mitnc | +1094 |
| 15 | https://github.com/morluto/rea | +1055 |
| 16 | https://github.com/Koimsurai/Arke | +1053 |
| 17 | https://github.com/pingdotgg/t3code | +1042 |
| 18 | https://github.com/Leonxlnx/cinetic | +1012 |
| 19 | https://github.com/PopostAI/popost | +979 |

20위 이하 원문 개별 검증 미완료; B/C 별도 독립 방식, A는 공식 원자료와 중복. 모든 출처의 관측 시각/기간 혼합 금지.

### 독립 발굴 사실 및 분석 (공식 밖)
GitHub 검색 created:>=2026-11-25 stars:>100 및 agent automation, MCP coding, reverse engineering code graph, n8n workflow, visual regression UI, agent evaluation sandbox, local LLM, data automation 각각 조회; 웹 검색 병행. 검색 결과 일부 별/생성 메타 미제공 → 선정 원본 API 개별 조회. 7개 전부 README·LICENSE 원문 일부 및 commit 확인, latest 3개 성공 나머지 404. 저스타 후보는 기술적 중요성 선정, 급성장 입증 아님. 원본 실행·설치·유료 호출 NOT_RUN. 비용/속도/품질/Windows UNMEASURED.
| 중요도 | 원본 URL | 생성일 | API 총 스타 | 기간 증가 출처 | LICENSE | commit | latest | 분석/비교시험 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | https://github.com/abdelrahmanwesamgad/agentaudit | 12/22 03:30 KST | 246 | B 41위 +246 (09:20) | MIT+Commons Clause; 기능 의존 유료 서비스·판매 금지 | 9b55a26f88e37795949a69a847ec8acd6f3345e9 | v0.1.28 (12/25 06:11 KST) | 읽기 전용 설정·자동실행·MCP 감사, Rust·무의존·Windows 표기; 내부 설계 비교, 배포/유료 사용 HOLD. 정상/위험 합성 설정 20개, 오탐·미탐·비밀 미출력 검증. |
| 2 | https://github.com/Harrypatria/ui-medic-skill | 12/24 00:50 KST | 4 | 미확인 | MIT 원문 (API NOASSERTION) | 7786d57f3a518f8eb3345497d7d5e412407d1fc1 | v1.1.2 (12/24 05:37 KST) | 25개 UI 감사 스킬·증거 등급·Playwright, Python 3.11 표기. 합성 UI 10개 오류, 수정 전후·모바일·키보드·오탐 비교. 최신 신규 저스타 후보, 급성장 입증 아님. |
| 3 | https://github.com/breviary/eutropius | 12/24 22:06 KST | 1 | 미확인 | MIT | 7d580730fc0b6b38f827e36870d33db51a9b8068 | 404 미확인 | 로컬 호출/상속/변경 영향 그래프; Python >=3.11, Docker/API키 불필요 표기. 12개 Django 자체 평가 67458→33822 토큰, 92→100% 관계 (독립 미검증). RemGraph·grep 대비 동일 10개 과제. |
| 4 | https://github.com/mirabase/mirabase | 12/07 18:34 KST | 1476 | 미확인 | Apache-2.0 | 81960ffab1ccd4da52d463aadd13f6a0a06cff8e | v0.11.8 (12/19) | 버전 자료·메모리에서 토큰 예산과 근거를 포함한 context pack; MCP/REST, Compose 또는 클라우드 경로. 자체 LoCoMo 82% 입력 감소/96% 전체 문맥 대비 정확도 유지 주장; 환경 HOLD, 비공개 자료 반출 금지. |
| 5 | https://github.com/adaptyteam/paywall-expert | 12/24 10:17 KST | 1087 | B 5위 +1075 (09:20) | MIT | 403a53cadb6864f423a3c2ad2cb1c5bf7 | 404 미확인 | 구독 가격/전환율/순매출/표본 불확실성 판단, Python 3.8+ 무패키지 계산기. 합성 데이터로 산식·신뢰구간·수수료 검증, 실제 결제 금지. |
| 6 | https://github.com/yetone/alma | 12/24 21:09 KST | 1160 | B 7위 +934 (09:20) | MIT | ffd0e5582181b2c25b0d8188d705ff0a19fac1bd | 404 미확인 | herdr GUI, 다중 Codex/Claude/pi, SQLite·Go·Node22+/pnpm10·암호화 릴레이 주장. Orca/T3Code/ORBIT 설계 비교, 외부 연결·권한 HOLD. |
| 7 | https://github.com/Miftahul87/deterministic-agent-eval-harness | 11/29 22:22 KST | 2 | 미확인 | MIT | 8ae08c6f952c28934c9c24031a26c4f0aa13792e | 404 미확인 | 숨은 테스트·테스트 변조 차단·시간/메모리 제한·결정론적 판정. 컨테이너 요구로 환경 HOLD; 자체 검수 독립 정답·원본 불변 연구. |

별도 핵심 확인: https://github.com/pydantic/monty README 제한 Python 3.15 언어 구현, 호스트 패키지 pyproject requires-python >=3.11 (Windows 휠 미확인); 파일/네트워크/환경 직접 접근 차단 주장, 허용 호스트 함수·mount가 경계. https://github.com/anthropics/sandbox-runtime README Windows 전용 사용자/Windows Filtering Platform/제한 토큰 명시, 실제 권한 변경 금지. https://github.com/google-gemini/demolab 의 frontend skill Apache-2.0·시각 확인 지침; Gemini 자체 평가를 GPT 성능으로 전용 금지. https://github.com/BerriAI/litellm 일반부 MIT/Enterprise 별도, 유료 모델과 개인정보 로그 제외. n8n 공식 문서 https://github.com/n8n-io/n8n-docs/blob/main/docs/changelog/README.md 확인: 12/08 Assistant self-host Business/Enterprise; 모델·sandbox 외부 데이터 경계. 신규 릴리스 전수 미확인. 로컬 LLM Windows Gufo port https://github.com/jaacMusic/gufo-win 은 AMD Strix Halo 전용, 현 GTX 1050 Ti 부적합; 개별 LICENSE/commit 미확인. 게임 재구현 조사 https://github.com/maluramichael/awesome-reverse-engineer-anything 및 decompilation topic 참고, 타사 게임 IP 재사용/판매 제외. 다른 분야 신규 중요 후보 미선정은 부재 증명 아님.

### 보안 주요 변화
https://snyk.io/blog/leaderboardcoup-skills-sh-malicious-agent-skills/ (12/22, JFrog 12/21 연구 인용): 악성 AI 스킬 대규모 유통 및 Windows 정보탈취 보고. 사용자 장치 감염 여부 미확인. 외부 스킬 인기/안전 배지 신뢰 금지, 정확 SHA 고정·원문 및 실행 파일 검사 우선; 설치 금지. agentaudit 최신 원문 Commons Clause는 유료 컨설팅/호스팅 등 기능 의존 판매도 제한, 독립 구현 설계 연구만. https://github.com/abdelrahmanwesamgad/agentaudit/blob/main/LICENSE.

### 기존 프로젝트 연계 (제안)
| 적용 프로젝트 | 기술 원본 URL | 구체적 활용 | 판단 | 검증 상태 |
| --- | --- | --- | --- | --- |
| SOVIA·HAE·IAE_dev | https://github.com/abdelrahmanwesamgad/agentaudit | 외부 repo 열기 전 자동실행·스킬·MCP 위험 검출, 비밀값 미노출 | 내부 설계 비교; Commons Clause 유료 사용 HOLD | README·LICENSE 일부·commit 확인; 제품 소스/Windows/비용 NOT_RUN |
| REA_WEB·FFAX·ORBIT | https://github.com/Harrypatria/ui-medic-skill | UI 감사 결과의 관측/추론 구분, 반응형·접근성·회귀 | 우선 비교 | README·LICENSE 일부·commit 확인; 제품 소스/Windows/비용 NOT_RUN |
| HAE·SOVIA·IAE_dev·DBVORA | https://github.com/breviary/eutropius | 변경 영향 및 호출/상속 관계 근거와 토큰 절감 | RemGraph/grep 비교 | README·LICENSE 일부·commit 확인; 제품 소스/Windows/비용 NOT_RUN |
| MLA·EAI·HAE·SOVIA | https://github.com/mirabase/mirabase | 버전·출처·권한을 포함한 공통 context pack | Docker/Cloud HOLD; 로컬 설계 비교 | README·LICENSE 일부·commit 확인; 제품 소스/Windows/비용 NOT_RUN |
| PayPal·KIC | https://github.com/adaptyteam/paywall-expert | 합성 가격/수수료/순매출 및 표본 불확실성 검증 | 계산기 설계만; 실제 거래 금지 | README·LICENSE 일부·commit 확인; 제품 소스/Windows/비용 NOT_RUN |
| HAE·LA·IAE_dev·ORBIT | https://github.com/yetone/alma | 작업자 상태·사용자 개입·릴레이 권한 UX | 원격 연결 HOLD; 설계 비교 | README·LICENSE 일부·commit 확인; 제품 소스/Windows/비용 NOT_RUN |
| SOVIA·IAE_dev·HAE | https://github.com/Miftahul87/deterministic-agent-eval-harness | 숨은 테스트·후보 변조 방지·자원 제한 | 컨테이너 HOLD | README·LICENSE 일부·commit 확인; 제품 소스/Windows/비용 NOT_RUN |
| REA_WEB·FFAX·ORBIT | https://github.com/google-gemini/demolab | 목적 기반 디자인 명세·시각 검증; 모델별 우열은 미측정 | 스킬 원문 비교; 유료 이미지 호출 금지 | README·LICENSE 일부·commit 확인; 제품 소스/Windows/비용 NOT_RUN |
| SOVIA·HAE·LA | https://github.com/anthropics/sandbox-runtime | OS 수준 파일/네트워크 차단, Windows 전용 사용자/WFP 경계 | 권한 변경 금지; Windows 실행 HOLD | README·LICENSE 일부·commit 확인; 제품 소스/Windows/비용 NOT_RUN |
| SOVIA·DBVORA·MLA·EAI | https://github.com/pydantic/monty | 허용 함수 기반 제한 Python 실행 및 반출 차단 연구 | 일반 Python 호환/호스트 콜백 검증 전 HOLD | README·LICENSE 일부·commit 확인; 제품 소스/Windows/비용 NOT_RUN |
| SOVIA·HAE·MLA·EAI | https://github.com/BerriAI/litellm | 모델별 비용·라우팅·로그·데이터 경계 | Enterprise 분리·비밀/유료 호출 HOLD | README·LICENSE 일부·commit 확인; 제품 소스/Windows/비용 NOT_RUN |
| HAE·SOVIA·IAE_dev | https://github.com/stablyai/orca | v1.4.322 신규 버전, 다중 개발 작업 모니터링 | 릴리스 존재 확인, 변경 상세/원격 연결 HOLD | README·LICENSE 일부·commit 확인; 제품 소스/Windows/비용 NOT_RUN |
| HAE·IAE_dev | https://github.com/Thysrael/Horizon | v2.0.0 뉴스 수집·일간 보고 구조 | 별도 소스·시간·중복 검증 설계 | README·LICENSE 일부·commit 확인; 제품 소스/Windows/비용 NOT_RUN |

UGREEN·candle_scraper NO_CHANGE; 신규/변화 연계 13행. [전체 연계 원장](../TECH_PROJECT_LINKAGE.md). 공개 SOVIA/ORBIT 설계 비교, 원본 제품 코드/실기기 미검증. 제품 도입/출시 아님.

### 독립 상품 TOP3 (제안)
| 기존 후보 | 원본·조사일 | 고객 | 납품물 | 가격·기간·난이도 추정 | 권리·위험 | 차별화·검증 |
| --- | --- | --- | --- | --- | --- | --- |
| WEB-04/WEB-01 보강 | https://github.com/Harrypatria/ui-medic-skill · 2026-12-25 | 웹 제작사·SaaS | 화면 3개 감사, 재현 증거·우선순위·수정안 | 4만~15만원 / 1~3일 / 중 | MIT 고지·도구/고객 소스 권리 | Observed/Inference 분리, 합성 오류 10개·오탐·모바일/접근성 |
| DEV-03 보강 | https://github.com/breviary/eutropius · 2026-12-25 | 유지보수 팀 | 함수 관계·변경 영향 지도·근거·인수인계 | 6만~18만원 / 2~4일 / 중상 | MIT 고지·종속물·분석 권리 | 정답 10개·누락·RAM·원본 불변 |
| DATA-01 기존 CSV 분석 보강(구독 가격 실험 옵션, 신규 SKU 미확정) | https://github.com/adaptyteam/paywall-expert · 2026-12-25 | 구독형 앱·SaaS 운영자 | 비식별 집계 CSV 분석·순매출/표본/수수료 시뮬레이션 리포트 | 5만~15만원 / 1~3일 / 중 | MIT 고지·통계 가정·고객 데이터 권리; 실제 결제/가격 변경 제외 | 전환율과 순수익 분리, 산식·신뢰구간·표본검증 |

기존 ID 유지, 신규 SKU 0. 가격·기간 추정, 독립 재현/권리/시장 검증 전 판매 HOLD. agentaudit를 기반으로 유료 감사 판매하지 않음. 원본·코드·배포·권한·CI·고객 정보 변경/공개 및 유료 API 호출 없음. 저장은 원격 커밋/readback으로 별도 검증.


## 2026-12-26 — DAILY-2026-12-26 (09:57 KST 조사 시작)

### 사실: 공식 Today 및 외부 스냅샷
- https://github.com/trending?since=daily : Internal Error (원인 미확인). https://github.com/trending : Today, Language Any, 14개 행 직접 관측. 직접 표시 첫 행 dsh-Go, Horizon 없음; 외부 RepoWatch/Mackeabit은 Horizon 1위 포함 15개. 공식 순위의 원래 1~20 위치를 복원하지 않고 직접 관측 순서만 보존. 15~20번째 직접 행 미확인; 원래 순위 귀속 차이 미해결. 공식 갱신시각 미표시.
| 직접 관측 순서(공식 페이지) | 원본 URL | 표시 Today | 총 스타 | 기능·사례 | LICENSE 일부 | 최근 HEAD | latest release |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | https://github.com/ccch1mneyyy/dsh-Go | +2386 | 77433 | 모바일 코딩 에이전트 세션·승인 | AGPL-3.0 | 9a2c6fe1f1323c2e1cf013cd44e453a0ef8190f2 | v2.3.3 |
| 2 | https://github.com/google-gemini/demolab | +882 | 10073 | 디자인·연구 데모 스킬 | Apache-2.0 | 19edd061dae1c4d792928177b7b8a16f0de8e7b6 | 미확인 |
| 3 | https://github.com/alibaba/open-code-review | +455 | 61205 | 정적 분석+AI 코드 감사 | Apache-2.0 | 428089487c36fb6a6212076958ef53b389d25ff9 | v1.15.2 |
| 4 | https://github.com/mlflow/mlflow | +95 | 30252 | AI 실험·추적·평가 | Apache-2.0 (LICENSE.txt) | 5e65ab3835eda66004a3d3f37d0c6cc7f532ecde | v3.19.0 |
| 5 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | +1963 | 171543 | UI 디자인 가이드 | MIT | 91feba57786a35c2b397ce060ed9075f0179b447 | v2.15.0 |
| 6 | https://github.com/kalil0321/reverse-api-engineer | +1522 | 11297 | 허가된 API 계약 분석 | MIT | 3a4443a404ac90fe197e6cfadc04840a462d7c4c | v0.19.0 |
| 7 | https://github.com/Gamer92000/echo-dot-assist | +293 | 3679 | 기존 Echo 기기의 로컬 음성 단말 연구 | MIT | 98bcdb39d0be4020129456b51714a06644d8589c | 미확인 |
| 8 | https://github.com/ccch1mneyyy/dsh-TUI | +55 | 9613 | 코딩 에이전트 터미널 UI | MIT | e6502f69d8f4fcccd2775c00c8f7ad07b76313e8 | v0.21.4 |
| 9 | https://github.com/pydantic/monty | +281 | 10151 | 제한 Python 실행 | MIT | 39a02a1feb657ce151dd52afa4f00441f44164ac | v1.7.0 |
| 10 | https://github.com/armanlife/arman-vpn-client | +396 | 2400 | 비공식 VPN 클라이언트 | GPL-3.0 | dd90ff99e4e2aa3006154ef12a37e58cc0629689 | v1.0.24 |
| 11 | https://github.com/thesysdev/openui | +301 | 25833 | 스트리밍 생성형 UI | MIT | 10e7c709c56425341a3282514c44bc8997c6b161 | @openuidev/vue-lang@1.3.2 |
| 12 | https://github.com/BerriAI/litellm | +267 | 66008 | 모델 게이트웨이·비용 기록 | MIT 일반부/Enterprise 별도 | b7f912aebb8055b1af85eee0813e2afe7a0875be | v1.115.1 |
| 13 | https://github.com/0x0funky/agent-sprite-forge | +127 | 7335 | 2D 게임 스프라이트 제작 | MIT | 7dc3d1edf07ee29392ae300a20a165f428e40b0d | v1.0.1 |
| 14 | https://github.com/pingdotgg/t3code | +1283 | 112033 | 다중 코딩 에이전트 원격 UI | MIT | 18edef415d017be68be748e15703ff83f5ec7830 | v0.1.17 |

14개 README·LICENSE(MLflow LICENSE.txt) 원문 일부 및 HEAD 개별 확인, release 12/14 확인(두 latest 페이지 접근 실패). 실행·종속물 전수 감사 NOT_RUN.
- 외부 RepoWatch https://repowatch.top/en/daily/2026-12-26 : 08:04 KST(07:04 Shanghai), 15개, 총 +11332; Horizon 1위 +1026/17968, 이어 위 14개와 동일 순서, 외부 캡처이며 공식 직접 순위에 삽입 금지. Horizon 개별 README·MIT·HEAD 0f93905bba27881965b0672abb78ea6ebc736c2f·v2.0.0 확인. https://www.mackeabit.co.kr/trending/ 06:11 KST 15개 표시, 동일 원자료의 별도 스냅샷.
- A https://trending.ddewhurst.com/ : 09:00 KST, GitHub Trending/API 기반 증가량순 15개, +11245 표시; 독립 증거로 중복 계산 금지.
| A 순위 | 저장소 | Today |
| --- | --- | --- |
| 1 | dsh-Go | +2375 |
| 2 | UI UX Pro Max | +1962 |
| 3 | Reverse API Engineer | +1504 |
| 4 | T3 Code | +1281 |
| 5 | Horizon | +950 |
| 6 | DemoLab | +870 |
| 7 | OpenCodeReview | +469 |
| 8 | OpenUI | +354 |
| 9 | Arman VPN | +340 |
| 10 | Monty | +294 |
| 11 | echo-dot-assist | +281 |
| 12 | LiteLLM | +271 |
| 13 | Agent Sprite Forge | +142 |
| 14 | dsh-TUI | +83 |
| 15 | MLflow | +69 |

- B https://trendrepo.dev/ : 09:20 KST 갱신, 미국 태평양 자정 이후 부분일, Above pace 정렬. 재조회 수치 변동 가능; 합산 금지. 아래 관측 상위 20개 및 후보에 해당하는 #24/#29/#40는 별도 기술표 참고.
| B 순위 | 저장소 | 총 스타 | Today | Above pace |
| --- | --- | --- | --- | --- |
| 1 | smooth | 2693 | +2547 | +2448 |
| 2 | hybrid-cls-v2 | 909 | +908 | +907 |
| 3 | t3os | 648 | +648 | +648 |
| 4 | openui | 25989 | +601 | +406 |
| 5 | Luna-Translator | 7766 | +777 | +392 |
| 6 | bloodshot | 347 | +347 | +347 |
| 7 | ARTEX | 52818 | +891 | +314 |
| 8 | android-reels-blocker-benchmarks | 288 | +288 | +288 |
| 9 | talktofit-3d-exercises | 676 | +332 | +252 |
| 10 | claude-code-action | 10800 | +305 | +251 |
| 11 | zapret-discord-youtube | 38258 | +24 | +223 |
| 12 | obscura | 44346 | +654 | +220 |
| 13 | nit | 227 | +218 | +217 |
| 14 | gitignore | 176882 | +207 | +206 |
| 15 | Hello-World | 4384 | +206 | +204 |
| 16 | cat-cursor | 337 | +250 | +191 |
| 17 | Horizon | 18021 | +727 | +190 |
| 18 | hyperbox | 1975 | +265 | +174 |
| 19 | dyno | 174 | +173 | +172 |
| 20 | dsh-TUI | 9657 | +205 | +170 |

- C https://ghtrends.dev/daily/ : 12/26 게시판이나 실제 집계 12/24 UTC 전체(12/24 09:00~12/25 09:00 KST), GitHub star history 기반 별도 수집; 정확한 게시 시각 미표시. Rank Radar https://zhuikan.com/b/daily/2026-12-25 는 Internal Error로 C 대체. 외부 B·C 비선정 원본의 개별 검사 NOT_RUN.
| C 순위 | 저장소 | 12/24 UTC 별 수 |
| --- | --- | --- |
| 1 | stablyai/orca | +2978 |
| 2 | yetone/alma | +2898 |
| 3 | ccch1mneyyy/dsh-Go | +2534 |
| 4 | 성인 콘텐츠 생성기 링크 모음 (연구 제외) | +2222 |
| 5 | anomalyco/blood | +2128 |
| 6 | RxinnotRstar/Rxinns-video-museum | +1830 |
| 7 | future-agi/omega | +1799 |
| 8 | nextlevelbuilder/ui-ux-pro-max-skill | +1777 |
| 9 | HuhDept/WinRust | +1653 |
| 10 | Ray-lea/Argus | +1371 |

### 별도 핵심 기술 (연구 우선순위, 공식 순위 아님)
| 순위·원본 | 총 스타 / 기간 증가 출처 | 생성일/나이 | 릴리스 | LICENSE 일부 | HEAD | 기능/환경 | 연계 및 최소 시험 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1. https://github.com/Abomination81/magic-scraper | B #24: 508 / +300 | 12/24 (외부 OSS Radar) | v3.0.0a69 pre-release | MIT | 8206d57c63ef3b7e45a15d1e35d990f7049a76a2 | Python 3.11+, 저장된 HTML 오프라인 예제; 필드 근거·체크섬·재개 | DBVORA/candle_scraper; 합성 자료만, 접근 통제 우회/유료 호출 제외; 20개 정답·결측·중복·재개 검증 |
| 2. https://github.com/VerDevWeb/autoQA | 미확인 / 미확인 | 미확인 | 미확인 | Apache-2.0 | 8cb0988ddbf78916eb97c5461263b9a428f42967 | Node.js/Playwright/LangGraph, DOM 압축, 콘솔·네트워크 관측, 로컬 Ollama 표기 | QE/REA_WEB; 10개 합성 웹 결함·오탐·실제 재현·모델 판단 오류; 외부 메일/업로드 금지 |
| 3. https://github.com/nexu-io/opentv | API 2547 / 미확인 | 12/15 01:35 KST | v0.1.13 | Apache-2.0 | 0ea7284d858d50765fa2b21e411ae31f056a8939 | Node.js 22.19+, Electron, 편집 가능한 영상 DAG·FFmpeg; 유료 모델·구독 존재 | FFAX; 자체 영상 15초 3종 비교, 생성 모델/템플릿 권리·렌더 시간·비용 별도 |
| 4. https://github.com/notinferred/keypaste | B #40: 2167 / +113 | 09/06 08:53 KST (API) | latest 접근 실패; README 1.0 | AGPL-3.0 | 7e8166a800a6820b34b57f322d904012251bef24 | Windows 지원 표기, KDBX 기반 승인·비밀 전달; 실제 비밀값 사용 금지 | BOA/HAE; 값 없는 합성 정책의 허용/거부·로그·자식 프로세스 누출 검사 설계; 권리·실비밀 HOLD |
| 5. https://github.com/anomalyco/bloodshot | B #6: 347 / +347 | B new today, 정확일 미확인 | GitHub latest 접근 실패; README 0.1.0 | MIT | 315e473b39a70b3fcb76b9de99bc66f5edcbb30b | Blood 0.0.23, macOS arm64/Linux CLI, Windows 실험적 소스 빌드; 코드 기반 3D·프레임 QA | FFAX; 결정론적 렌더 검증 방식 연구, Windows 직접 실행 HOLD |
| 6. https://github.com/Symbolia-Assurance/hybrid-cls-v2 | B #2: 909 / +908 | 12/25 (GitDiscover, B new today) | latest 접근 실패 | MITNC-1.0, Anthropic 제외 | 78d19da6ecf10075975d2916eb6814da847ef89a | Python 3.10+ PyTorch 2.2+; 개발자 실험 48GB L40S, cold 27.19 MiB != 전체 VRAM, peak 34.46–35.53 GiB | AXI/MLA/EAI; 메모리·정확도 비교 설계만, 4GB 직접 실행 부적합, 라이선스 HOLD |
| 7. https://github.com/rammcodes/rust-studio | B #29: 136 / +136 | B new today, 정확일 미확인 | 미확인 | LICENSE 접근 실패 | 54e9b4e120c6a036ac932b91f64139f82905510c | Windows 스크린 녹화·클릭 확대·커서 보정·MP4/GIF; 미서명 바이너리 | FFAX; 설치·재배포 HOLD; 자체 녹화의 품질·FPS·메모리 비교 설계 |
| 8. https://github.com/sidwebworks/nit | B #13: 227 / +218 | B 41일령, 정확일 미확인 | v1.19.1 | AGPL-3.0; 브랜드 제외 | 5babd7f885ae576abc506ef8ce6faca7a953167e | Rust/Bun/mise; 공식 AI 기능 키 필요, Windows 미확인 | QE/HAE; PR 탐색·근거 리뷰 UX 비교, 직접 도입 HOLD |
| 9. https://github.com/fursonek/smooth | B #1: 2693 / +2547 | B 1일령, 정확일 미확인 | v0.4.1; README 0.5 early | GPL-3.0 | 54532c464760170e32c128003fa35e560bff170e | Windows 11 Rust 셸, 에이전트 상태와 로컬 사용량 표시, 클립보드 | ORBIT; UX 참고만, 셸 변경·계정 자료·클립보드 접근 HOLD |
| 10. https://github.com/pingdotgg/t3os | B #3: 648 / +648 | B 4일령, 정확일 미확인 | v0.0.4 alpha | MIT | 64f8339fbc3339f6f07db2ece8818860bf2983a2 | Ubuntu 26.04 기반 전용 PC; 디스크 삭제, 에이전트 전체 권한·암호 없는 sudo, 디스크 미암호화 | HAE/SOVIA; 권한 경계의 반면교사; 설치 금지, 환경/보안 HOLD |

10개 README 및 HEAD 확인; LICENSE 9/10 일부 확인, rust-studio 미확인. 실제 실행·설치·비용/품질/시간 절감 UNMEASURED/NOT_RUN. 정확한 후보별 분 단위 조회시각 미기록(이번 오전 조사). 외부 B 숫자는 관측값; 생성일과 증가량 미확인 항목을 추정하지 않음. OpenTV API https://api.github.com/repos/nexu-io/opentv; keypaste API https://api.github.com/repos/notinferred/keypaste (생성일만, 과거 캐시). Magic Scraper 생성일 https://ossradar.net/repo/Abomination81/magic-scraper; 프리릴리스 https://github.com/Abomination81/magic-scraper/releases. UI 검수 https://github.com/VerDevWeb/autoQA. OpenTV의 비용 1/10 주장은 미검증. Hybrid CLS의 캐시 크기와 전체 VRAM은 구별. 상업권 보류 대상 코드 재사용 금지.
- GitHub 검색 created:>=2026-11-26 sort:stars-desc 8개 분야 각각 수행: agent automation / coding agent MCP / reverse engineering code graph / n8n workflow / visual regression UI / agent test security / local LLM / data automation. 각 5개 반환, 역공학 3개. 웹 키워드 추가 검색 병행. 최근 생성 검색은 순증가 측정 아님; 검색 반환에 날짜/별 수 없는 경우 별도 출처 확인; 전수 조사 아님.
- 중요 기존 릴리스: OpenCodeReview v1.15.2(12/25) 작업 대기 이후 토큰 예산 재확인·PR 종료 취소·SDK retry 설정 https://github.com/alibaba/open-code-review/releases/tag/v1.15.2 ; LiteLLM v1.115.1(12/25) 선택적 spend-log collector/PgBouncer 구성에서 DB 비밀번호 요구 https://github.com/BerriAI/litellm/releases/tag/v1.115.1 ; n8n 12/24 stable v3.7.6·v2.50.20, beta 3.8.2 별도 https://github.com/n8n-io/n8n/releases?expanded=true . 기존 버전 대비 확인된 문서 변화; n8n 이번 README/LICENSE/HEAD NOT_RUN. n8n 상업 호스팅 제한 별도 검토.
### 분석: 기존 프로젝트 연계 (전체 표)
| 적용 프로젝트 | 기술 원본 URL | 활용 | 판단 | 검증 상태 |
| --- | --- | --- | --- | --- |
| DBVORA·candle_scraper | https://github.com/Abomination81/magic-scraper | 필드별 출처·체크섬·결측·재개 | 합성 저장 파일만 비교 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| REA_WEB·FFAX·SOVIA/QE | https://github.com/VerDevWeb/autoQA | DOM·콘솔·네트워크 기반 기능 회귀 및 관측/추론 분리 | 우선 비교 설계 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| FFAX | https://github.com/nexu-io/opentv | 영상 장면 DAG와 FFmpeg 출력·수정 원본 | 유료 모델 금지, 권리/환경 비교 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| SOVIA/BOA·HAE | https://github.com/notinferred/keypaste | 비밀값 요청 단위 승인·로컬 감사 로그 | AGPL·보안 HOLD | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| FFAX | https://github.com/anomalyco/bloodshot | 프레임 독립 렌더·결정론적 QA | Windows 환경 HOLD | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| AXI·MLA·EAI | https://github.com/Symbolia-Assurance/hybrid-cls-v2 | 긴 컨텍스트의 메모리 계층별 비교 및 실패 경계 | GPU·MITNC 권리 HOLD | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| FFAX | https://github.com/rammcodes/rust-studio | 제품 시연 녹화의 클릭 줌·커서 보정 | 미서명·LICENSE HOLD | README/commit 확인, LICENSE·실행 NOT_RUN/미확인; 제품 코드 비교 NOT_RUN |
| HAE·IAE_dev·SOVIA/QE | https://github.com/sidwebworks/nit | PR 리뷰 시 변경 위치·정의 탐색 | AGPL·유료 기능·Windows HOLD | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| ORBIT·HAE·LA | https://github.com/fursonek/smooth | 사용량 및 승인 대기 표시 UX | 셸/클립보드 변경 금지 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| HAE·SOVIA | https://github.com/pingdotgg/t3os | 전용 작업 환경의 권한·디스크·복구 위험 반면교사 | 설치 금지 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| REA_WEB·FFAX·ORBIT | https://github.com/thesysdev/openui | 등록 컴포넌트 기반 생성 UI 및 이벤트 경계 | 합성 UI 비교 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| FFAX·REA_WEB | https://github.com/0x0funky/agent-sprite-forge | 2D 캐릭터·게임 자산 일관성 및 투명 배경 | 자체 자산·모델 권리 검증 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| HAE·LA·IAE_dev·ORBIT | https://github.com/ccch1mneyyy/dsh-Go | 모바일 승인·세션 상태 UX | AGPL·원격 연결 HOLD | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| HAE·SOVIA/QE·IAE_dev | https://github.com/alibaba/open-code-review | v1.15.2 작업 대기 후 토큰 예산 재확인·종료 PR 작업 취소 | 기존 검수와 문서 비교 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| SOVIA/BOA·MLA·EAI | https://github.com/BerriAI/litellm | v1.115.1 선택적 spend-log sidecar DB 비밀번호 요구 변경 | 실행·환경변수 변경 금지 | README·LICENSE 원문 일부·commit 확인; 제품 코드/Windows/비용 NOT_RUN |
| HAE·IAE_dev·DBVORA·PayPal | https://github.com/n8n-io/n8n | 12/24 v2.50.20 S3 삭제 요청 무결성 및 v3.7.6 승격 오류 수정 | 합성 회귀·실거래 금지 | 공개 릴리스 확인; 이번 README/LICENSE/HEAD 및 제품/Windows NOT_RUN |

KIC·UGREEN: 신규 근거 부족 NO_CHANGE. 전체 16행. [TECH_PROJECT_LINKAGE.md](../TECH_PROJECT_LINKAGE.md) 참조. 공개 SOVIA README 12/26의 ML·QE 역할 분리 및 BOA/ORBIT 업무 경계 비교; AXI 공개 연구 README의 추론 경량화 목적과 비교. 중앙 정책 branch HEAD c4a574aed897088e49475ad3f4dd3886b77629cc/AGENTS·STATUS·정본 일부 확인(읽기 전용). 제품별 최신 원본 코드 직접 비교 NOT_RUN.
### 제안: 독립 상품 TOP3 (기존 후보 보강, 신규 SKU 0)
| 기존 후보 | 원본·조사일 | 고객 | 납품물 | 추정 가격·기간·난이도 | 권리·위험 | 차별화·검증 |
| --- | --- | --- | --- | --- | --- | --- |
| WEB-02 보강 | https://github.com/Abomination81/magic-scraper · 2026-12-26 | 소형 판매자·데이터 담당 | 권리 보유 HTML/CSV 필드 20종 정제·근거·오류/재개 보고 | 5만~17.5만원 / 1~2일 / 중 | MIT 고지·종속물; 접근 권리·개인정보·유료 기능 제외 | 필드 출처 및 체크섬; 정답·결측·중복·재개 확인 |
| WEB-01 보강 | https://github.com/VerDevWeb/autoQA · 2026-12-26 | 웹 제작사·SaaS | 화면 3개·시나리오 10개·재현 근거·수정 우선순위 | 4만~15만원 / 1~3일 / 중상 | Apache-2.0 고지/NOTICE·모델 약관·사이트 허가; 외부 전송 금지 | 콘솔/네트워크와 화면 동작 연결; 오탐·실제 재현·부작용 확인 |
| MEDIA-03 보강 | https://github.com/nexu-io/opentv · 2026-12-26 | 온라인 판매자·소형 SaaS | 자체 권리 소재 15~30초 MP4·장면 명세·수정본 | 5만~12만원 / 1~3일 / 중상 | Apache-2.0 코드; 템플릿·폰트·음원·모델 별도, 유료 호출 금지 | 동일 대본 3종 렌더 및 한글 자막·권리 검증 |

가격·기간 추정, 출시/실행/고객 자료 처리 NOT_RUN. 기존 30개 후보 및 69개 초기 조사 기록 보존, 신규 후보 중복 확인. 모든 기술 설치·유료 API·제품 코드·권한·CI·배포 변경 금지 준수. 저장 검증은 별도 커밋/readback.


## DAILY-2026-12-27 (09:57 KST 조사 시작)

### 사실 — 공식 Today
- https://github.com/trending?since=daily 는 Internal Error, 원인 미확인. https://github.com/trending 직접 열람 성공, Today 표시 15행의 순서와 수치를 기록. 16~20위 미표시/미확인. 공식 페이지 자체의 갱신 시각은 미표시; 첫 검색 스냅샷과 직접 조회 총 스타 수가 달라 직접 조회 값만 사용. 주간·월간은 이번 일간 범위 아님.
| 순서 | 원본 URL | Today 증가 | 총 스타 | 핵심 기능·사례 | LICENSE 확인 범위 | HEAD | latest release |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | https://github.com/Thysrael/Horizon | +1295 | 19545 | 뉴스 수집·요약 / 일간 보고 | MIT | e7d54dbc20b2b299c36a5d2f7d66a3f8e5e1daac | v2.0.0 |
| 2 | https://github.com/0x0funky/agent-sprite-forge | +519 | 8007 | 게임 스프라이트·맵 제작 | MIT | dfdb45086a2a660443215f5780d73c1b0bae401a | v1.0.2 |
| 3 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | +1280 | 172944 | 디자인 가이드·UI 검수 | MIT | 6ee57c6a2942d0ab868b022229f5a20c306e9f9a | v2.15.0 |
| 4 | https://github.com/google/or-tools | +247 | 15283 | 제약 최적화 / 일정·배차 | Apache-2.0 | 017b6e219a35be26bc8ae6ce5b23218e8f606549 | v9.15 |
| 5 | https://github.com/kalil0321/reverse-api-engineer | +1377 | 12828 | 허가된 웹 API 계약 분석 | MIT | 523fa9809818e04a296859d47a7f111666c966fb | latest 접근 오류 |
| 6 | https://github.com/anthropics/claude-code-action | +251 | 11004 | PR·이슈 지원 코딩 에이전트 | MIT | a1c1ca95b1c7d4bc259239f197fef687e3c00ebf | v1 |
| 7 | https://github.com/thesysdev/openui | +910 | 26760 | 생성 UI 컴포넌트·스트리밍 | MIT | 10e7c709c56425341a3282514c44bc8997c6b161 | @openuidev/vue-lang@1.3.2 |
| 8 | https://github.com/alibaba/open-code-review | +437 | 61864 | 정적 규칙+AI 코드 검수 | Apache-2.0 | 428089487c36fb6a6212076958ef53b389d25ff9 | v1.15.2 |
| 9 | https://github.com/google-gemini/demolab | +736 | 10761 | 창작·프론트엔드 데모 스킬 | Apache-2.0 | 19edd061dae1c4d792928177b7b8a16f0de8e7b6 | latest 접근 오류 |
| 10 | https://github.com/future-agi/future-agi | +698 | 6458 | 에이전트 추적·평가·시뮬레이션·가드레일 | Apache-2.0 | 25d536f1cbdffec86c213887eab3d59cf124d08a | v1.68.2 |
| 11 | https://github.com/sergebulaev/linkedin-skills | +214 | 7246 | LinkedIn 글 작성·콘텐츠 기획 | MIT | 690673a8f3a35af334ce5b816dce40d533bad9fe | v1.1.33 |
| 12 | https://github.com/meta/astryx | +230 | 37818 | React 19+ 디자인 시스템 / 컴포넌트 표준화 | MIT | 4b448dfac8d11c6d63106f70193194f2e4032494 | v0.7.36 |
| 13 | https://github.com/RxinnotRstar/Rxinns-video-museum | +851 | 6305 | 영상 아카이브 / 권리 확인 전 재사용 금지 | 미확인 | 4d094f8504fe800d8bde184338d5abd1c3b939df | latest 접근 오류 |
| 14 | https://github.com/opendatalab/MinerU | +51 | 86272 | PDF·Office 구조 추출 / 문서 검색 | Apache-2.0+추가 조건(LICENSE.md) | a59839375e15e946fe62fa9bf2e28b2e17b63f60 | 4.5.5 |
| 15 | https://github.com/agegr/pi-web | +126 | 9293 | 로컬 코딩 에이전트 브라우저 UI | MIT | 7e668475b98810b91d8ef0e86b1136018d30f837 | v0.25.0 |

README 15/15, LICENSE 원문 일부 14/15(MinerU LICENSE.md 별도 확인), HEAD 15/15, latest release 12/15 확인(3건 접근 오류). HEAD 날짜 자체와 전체 종속물·실행은 미검증. MIT 고지 보존; Apache-2.0 고지/NOTICE·특허 조항 확인 필요. MinerU는 표준 Apache만이 아님: 월간 활성 이용자 1억 초과 또는 월매출 2천만 USD 초과 시 별도 상업 라이선스, 제3자 온라인 서비스에는 사용 표시 의무. https://github.com/opendatalab/MinerU/blob/master/LICENSE.md . 영상 박물관 저작권·LICENSE 미확인으로 재사용 HOLD. 전일 대비 직접 행 순서 변화: Horizon 이번 1번째, sprite-forge 13→2, UI UX 5→3, OR-Tools·Future AGI 등 등장. 소스 시각 다름에 따른 변화이며 순증가 추정 아님.

### 외부 트렌딩 (공식과 분리)
- https://trending.ddewhurst.com/ : 12/26 20:00 UTC = 12/27 05:00 KST, Today 증가량 정렬, 15개. 공식 원자료를 재정렬한 복제이므로 독립 근거 아님. #1 reverse-api-engineer +1377, #2 Horizon +1295, #3 UI UX Pro Max +1280, #4 openui +910, #5 Rxinns-video-museum +851, #6 demolab +736, #7 future-agi +698, #8 agent-sprite-forge +519, #9 open-code-review +437, #10 claude-code-action +251, #11 or-tools +247, #12 astryx +230, #13 linkedin-skills +214, #14 pi-web +126, #15 MinerU +51.
- https://trendrepo.dev/ : Today 미국 Pacific 자정(12월 PST, KST 17시) 이후 부분일, Above pace 정렬, 정확 갱신 시각 미표시. #1 bloodshot 총 2900/+1936, #2 Agent-Reach 125114/+1392, #3 everything 12338/+909, #4 blood-browser 2055/+1276, #7 MinerU 86300/+564, #19 nanolize 3679/+521. Above pace와 실제 Today는 구별. 원본 URL 미해결 항목은 후보로 추천하지 않음.
- 독립 교차: https://gittrend.io/ : 12/25 날짜 표시, star velocity 정렬(기준 시각/타임존 미표시). #1 yetone/alma +3.4k, #2 stablyai/orca +2.5k, #3 ccch1mneyyy/dsh-Go +2.3k, #4 anomalyco/blood +2.0k, #6 reverse-api-engineer +1.5k. 전일 이전 스냅샷이므로 오늘 숫자로 합산하지 않음. https://github.com/patrick-creates/rising-repos-tracker : 12/25 스냅샷 30일 일평균 #1 orca 2501.3/day, #2 dsh-Go 1489.1/day. 순증가/오늘 값 아님. 독립 기간/수집 차이로 동일 시각 교차 검증 PARTIAL.

### 순위 밖 핵심 기술 (별도 연구, 최대 10 중 4개)
| 원본 URL | 별·생성 정보 | LICENSE | HEAD | 최신 릴리스 | 실제 조건·판단 |
| --- | --- | --- | --- | --- | --- |
| https://github.com/NVlabs/nanolize | trendrepo #19, 총 3679 / Today +521 / 7d +2148, 22일령 | Apache-2.0 | 940679f08ea7666a84a7cdf4b09557a5a0502dd7 | latest/API 접근 오류, 정확 생성일 미확인 | 코드 축소와 렌더 결과 보존; 전체 영상 harness는 Linux Slurm/4 CUDA GPU/유료 모델 세션 필요. 소형 CPU 실험만 후보. 개발자 공개 비용 12/23~24 연구 및 README 참고; 자체 절감 UNMEASURED. |
| https://github.com/StanislavV01/pdfctx | 최근 30일 검색 반환, 생성일·총 스타·증가량 미확인 | MIT | 7df13d190d296eb2a1b13afb1672861bc703f336 | latest/API 접근 오류 | Python 3.11+, 문서 구획·페이지 좌표·로컬 검색/MCP. 이전 조사 후보; HEAD 재확인, 신규 릴리스 미확인. 기존 파서와 비교용; 자체 성능 UNMEASURED. |
| https://github.com/MorMar7/marrow-rea-studio | 최근 30일 검색 반환, 생성일·총 스타·증가량 미확인 | MIT (GUI), REA 엔진 별도 | cb16ff9e68af46de93a24e93e32e22a21a2aaa61 | latest NOT_RUN | REA 6.8.0 별도 설치 전제, README는 상류 utabk/marrow 링크. fork/상류 차이 미검증; Windows 지원 주장만, 허가된 자체 샘플 비교 전 HOLD. |
| https://github.com/bizzono/aegis-graph | 최근 30일 검색 반환, 생성일·총 스타·증가량 미확인 | 비상업/유료 상업 이중 라이선스 | cfe0dd161bd532e90bd9902a778bf8dbbde54747 | latest NOT_RUN | WASM 코드 보호 연구, Rust/도구체인 필요. 유료 상업권 때문에 제품 재사용 HOLD; 성능 주장 미검증. |

- 8개 분야 독립 GitHub 검색(created:>=2026-11-27 sort:stars-desc): agent automation, coding agent MCP, reverse engineering code graph, n8n workflow, visual regression UI, agent test security, local LLM, data automation. 각 5개(역공학 3개) 반환, 검색 메타데이터에 스타/생성일 누락; 조건부 후보 선별만, 신규 급성장 전수 검증 불가. 별도 웹 검색도 수행. 12/22 n8n 3.8.0 릴리스 문서의 Assistant 노드 정책/MCP 등록부 탐색 확인: https://github.com/n8n-io/n8n/releases?after=n8n-core%400.63.0 ; 12/24 v2.50.20 보안/무결성 변경은 전일 이미 보고. 신규 변화 근거 불충분으로 n8n 연계 반복 없음. nanolize 공개 README https://github.com/NVlabs/nanolize 및 12/23~24 결과 https://github.com/NVlabs/nanolize/blob/main/nano-code2video/harness/docs/RESULTS.md : 전체 영상의 높은 모델·GPU 비용 때문에 원래 full harness 도입 보류. 정확 개별 분 단위 시각 미기록(오전 조회).
- 중요 발견 TOP3: ① OR-Tools 바로 시험 후보(승인 후 합성 10개 일정 문제에서 기존 탐욕 배정/정확 탐색과 비교), ② Future AGI 대체 검토(고정 20개 합성 에이전트 실패의 추적·평가 일치 및 토큰/메모리 비교, 설치 요건 미확인), ③ nanolize 보류/소형 비교(동일 15초 영상 프레임·음성·코드·시간·비용, GPU/유료 모델 금지). 현재 TEST-LAB 01~07 및 별도 EXP-08의 실행 범위를 변경하지 않는다. 속도/비용/품질 UNMEASURED.

### 분석 — 기존 프로젝트 연계 (전체 신규/변화 표)
| 적용 프로젝트 | 기술 원본 URL | 구체적 활용 | 판단 | 검증 상태 |
| --- | --- | --- | --- | --- | --- |
| DBVORA·HAE | https://github.com/google/or-tools | 합성 일정·자원 배정의 제약 만족 및 최적화 | 우선 비교시험 설계 | README·LICENSE 일부·HEAD 확인; 제품 코드/Windows/비용 NOT_RUN |
| SOVIA/QE·AXI·MLA·EAI | https://github.com/future-agi/future-agi | 에이전트 도구 호출·실패 추적 및 독립 평가 원장 | 무료 로컬 구조 비교, 설치/유료 HOLD | README·LICENSE 일부·HEAD 확인; 제품 코드/Windows/비용 NOT_RUN |
| FFAX·AXI | https://github.com/NVlabs/nanolize | 동일 결과 보존을 전제로 코드 간소화·영상 렌더 비교 | 소형 CPU 후보, 전체 GPU harness HOLD | README·LICENSE 일부·HEAD 확인; 제품 코드/Windows/비용 NOT_RUN |
| REA_WEB·FFAX·ORBIT | https://github.com/meta/astryx | 토큰·컴포넌트 표준과 접근성 비교 | React beta 호환성 검토 | README·LICENSE 일부·HEAD 확인; 제품 코드/Windows/비용 NOT_RUN |
| HAE·LA·IAE_dev | https://github.com/agegr/pi-web | 기존 세션 재개 및 로컬 상태 표시 | 세션 접근·원격 노출 HOLD | README·LICENSE 일부·HEAD 확인; 제품 코드/Windows/비용 NOT_RUN |
| SOVIA/QE·HAE | https://github.com/anthropics/claude-code-action | 이슈/PR 자동응답과 승인형 작업 분리 | CI/권한 변경 금지, 문서 비교 | README·LICENSE 일부·HEAD 확인; 제품 코드/Windows/비용 NOT_RUN |
| DBVORA·SOVIA/QE | https://github.com/opendatalab/MinerU | 복잡한 표·문서 구조 추출과 페이지 근거 | 추가 상업 조건·4GB 환경 HOLD | README·LICENSE 일부·HEAD 확인; 제품 코드/Windows/비용 NOT_RUN |
| FFAX·REA_WEB | https://github.com/0x0funky/agent-sprite-forge | v1.0.2 iPhone 검은 건물 렌더 결함 회귀 | 모바일 합성 자산 비교 | README·LICENSE 일부·HEAD 확인; 제품 코드/Windows/비용 NOT_RUN |

중앙 kmong-productization 읽기 전용 HEAD 1b5b5be5cc3c9db96bde2d8b811998256623f84b, AGENTS/STATUS 일부 확인. 과거 원장과 비교, 제품별 최신 코드·실기기·정확한 비용 미검증. KIC·PayPal·UGREEN·candle_scraper 신규 근거 없음 NO_CHANGE. 다른 기존 후보는 재추천 중복 생략. [연계 원장](../TECH_PROJECT_LINKAGE.md).

### 제안 — 독립 판매 TOP3 (기존 ID 보강, 신규 SKU 0)
| 기존 후보 | 원본·조사일 | 고객 | 납품물 | 추정 가격·기간·난이도 | 권리·위험 | 차별화·검증 |
| --- | --- | --- | --- | --- | --- | --- |
| DATA-01 보강(제약 일정 옵션) | https://github.com/google/or-tools · 2026-12-27 | 소기업·업무 배정 담당 | CSV 입력·일정표·제약 위반·불가능 사유 보고 | 8만~25만원 / 2~4일 / 중상 | Apache-2.0 고지·NOTICE·종속물; 실제 인사/운영 결정 금지 | 탐욕 배정 대비 제약 충족률·정답 소형 문제·불가능 입력·시간 |
| DEV-02 보강 | https://github.com/future-agi/future-agi · 2026-12-27 | 소형 AI 개발팀 | 합성 에이전트 실행 추적·오류 유형·평가표 | 7만~20만원 / 2~4일 / 중상 | Apache-2.0 고지·의존물·모델 서비스 별도, 무료 로컬만 | 실패 원인과 비용·정답 연결; 데이터 누출·오탐·재현 |
| MEDIA-03 보강 | https://github.com/NVlabs/nanolize · 2026-12-27 | 소형 영상 제작자·개발팀 | 자체 권리 소재 15초 영상 소스·렌더 전후 비교·수정 가이드 | 6만~18만원 / 2~4일 / 상 | Apache-2.0 코드; 모델·폰트·소재 별도; GPU/유료 harness 제외 | 기존 FFmpeg 대비 프레임·음성 일치·총시간·메모리; CPU-only 검증 전 판매 HOLD |

추정 가격·기간, 실제 수요/실행/상업권 검증 NOT_RUN. 제품 수정·배포·권한·CI·유료 호출 없음. 공식 15/20 관측, 후보별 메타데이터 일부 누락으로 조사 PARTIAL.


## 2026-12-29 — DAILY-2026-12-29 (10:00 KST 시작)

### 사실 — 공식 Today 11개 표시 / 12~20 미확인
https://github.com/trending?since=daily 는 도구 Internal Error, 기본 https://github.com/trending 에서 Date range Today 및 11개 실제 표시 순서 확인. 조회 분 단위 별도 미기록, 12/29 오전 KST. 전 항목 README 앞부분, LICENSE 원문 일부, HEAD SHA 및 releases/latest 확인. 실제 실행 및 커밋 상세 검토 NOT_RUN.

| 표시 순위 | 원본 URL | 총 스타 | Today 증가 | 기능/사례 | LICENSE | HEAD | 최신 릴리스 |
|---:|---|---:|---:|---|---|---|---|
| 1 | https://github.com/0x0funky/agent-sprite-forge | 10681 | +1490 | 2D 게임 자산·프레임 검수 | MIT | 76e432ef1901038731ef4404508fe63ab9468342 | v1.1.3 |
| 2 | https://github.com/Thysrael/Horizon | 22624 | +1851 | 뉴스/기술 브리핑 | MIT | 746636a825e737408178eb0a34d0ce55a13e160c | v2.1.0 |
| 3 | https://github.com/thisnick/agent-wechat | 3475 | +873 | 메신저 인터페이스 | MIT | 06ecc2f2def6cee634e3f5df248ac4eb4d7bfb31 | v4.18.0 |
| 4 | https://github.com/BitterSecurity/Decepticon | 28179 | +1547 | 보안 평가 연구; 허가된 격리 환경 한정 | Apache-2.0 | 5c8c0ca5a8cc2da9c822f9180546588c262974ed | v2.2.2 |
| 5 | https://github.com/NVIDIA/warp | 8673 | +680 | 물리 시뮬레이션 | Apache-2.0 | 39433fae3470d30b0de570652ebedbf2595583b2 | v1.20.1 |
| 6 | https://github.com/lusor-ai/lusor | 2580 | +922 | 모바일 앱 테스트 인프라 | MIT | 27ac994dcb92f11088af0d63aa4163e28b9070fb | v0.7.14 |
| 7 | https://github.com/google/or-tools | 16514 | +604 | 제약 일정 최적화 | Apache-2.0 | b85fcd789ad87c853a9c558ace1eec7e05dddf11 | v9.15 |
| 8 | https://github.com/yushui2022/Moltskin-Browser | 1675 | +532 | 브라우저 프로필 격리 연구; 탐지 회피 기능 도입 제외 | MIT | f7f3bffecd2aeb1c62d932d63a186bc09cb29802 | v1.0.20 |
| 9 | https://github.com/Panniantong/Agent-Reach | 128593 | +2228 | 공개 자료 수집 | MIT | 6b0b283ef90c6078ba1e49d84bfd8b1b24b05722 | v1.6.3 |
| 10 | https://github.com/opendatalab/MinerU | 88287 | +1076 | 문서 표·그림·캡션 구조화 | Apache-2.0+추가 조건 | 61a9969cc6090da503be4c00dd91b761ae31cad3 | 4.5.6 |
| 11 | https://github.com/sergebulaev/linkedin-skills | 8906 | +911 | LinkedIn 콘텐츠 초안 | MIT | 690673a8f3a35af334ce5b816dce40d533bad9fe | v1.1.33 |
| 12~20 | 미확인 | — | — | — | — | — | — |

### 외부 교차 조사 (공식 순위 아님)
- https://trending.ddewhurst.com/ 12/29 09:00 KST: GitHub Today 증가량 정렬, 11개. 1 Agent-Reach +2228, 2 Horizon +1851, 3 Decepticon +1547, 4 agent-sprite-forge +1490, 5 MinerU +1076, 6 lusor +922, 7 linkedin-skills +911, 8 agent-wechat +873, 9 warp +680, 10 or-tools +604, 11 Moltskin +532. 동일 공식 원천이므로 독립 증거 아님.
- https://trendrepo.dev/ 12/29 08:20 KST, 12/28 미국 태평양 자정 이후 부분 일간, Above pace 정렬. #7 claymation +814 (초과 +813), #9 tinyasr +1465 (초과 +750), #11 keypaste +669 (초과 +663, 12/26 기존 후보). 상단 다수는 권리/실체 불확실한 배포·게임 관련 항목이라 도입 제외.
- https://ghtrends.dev/daily/ 12/29 게시, 실제 12/27 UTC 전체(12/27 09:00~12/28 09:00 KST), stargazer history 별도 집계: #1 blood +3245 #2 HeyPuter/everything +2674 #3 orca +2627 #4 smooth +2569 #5 mmrt +2258 #6 Agent-Reach +2079 #7 superdesk +2034 #8 dsh-Go +1813 #9 Horizon +1740 #10 WinRust +1650. 최신 12/28 UTC 집계는 아직 미정. 시각이 다른 수치를 합산하지 않음.

### 순위 밖 발굴 (우선순위)
1. https://github.com/lymvista/DeskDive — 공개 README·HEAD 50ff35c76e33451383e3ec1faee7a252f86c4093; LICENSE-MIT/Apache 앞부분 확인; v0.5.2 12/26; GitHub 총 약 6.8k, 외부 주간 3381 증가/총 6.5k(12/27 게시 자료, 기간 정확한 종료시각 미확인). 생성일 미확인(외부 open-source date 12/18은 12/17 discussion과 모순). Windows x64 비서명, 약 19.5MiB 실행물, 모델 RAM 별도. 로컬 화면 관찰·물리 입력 중지·확인 경계 비교, 모델 및 실행 NOT_RUN.
2. https://github.com/dkaraush/tinyasr — README·LICENSE GPL-3.0·HEAD 8bdecc4d2bdd3eb53f3c7961372f8b102ea86dd0; 모델 카드 GPL-3.0; releases 페이지 게시 릴리스 없음. TrendRepo #9, 총 3192 / Today +1465 / 7d +2690 / 30d +3108, 49일령(정확 생성일 미확인). Rust SIMD CPU/WASM, 모델당 30~38MiB README 주장. 한국어 정확도·CPU 호환·메모리 NOT_RUN.
3. https://github.com/fournarin/claymation — README·LICENSE MIT·HEAD 2d72aa3e17947acc6191364746fe877ed7275f57; releases 접근 오류, README npm 예시 1.5.0. 외부 12/11 생성(미확정 API), TrendRepo #7 총865 / Today +814 / 7d +821 / 30d +865all. GitHub 별도 스냅샷 829. Node 22.20+, three.js, FFmpeg; WebGL/네이티브 gl 호환·실행 NOT_RUN.
4. https://github.com/colbymchenry/codegraph — README·LICENSE MIT·HEAD c0cf8180a8b519dff4b5ffdc075dd1e5fff50f9b; 11/30 v1.6.7 Codex prompt hook과 구조 탐색 개선. 생성일/총 스타/증가 미확인. Windows x64 번들 Node 지원 문서; 자동 hook·설치 금지. 토큰·탐색 정확도 NOT_RUN.

검색 범위: GitHub repo 검색 created:>=2026-11-29 stars:>200 / topic:mcp / workflow automation / codegraph / visual testing / local llm / data extraction, 웹 AI 개발 자동화·MCP·재구현/역공학·n8n·UI/UX·시각 회귀·보안 테스트·로컬 LLM/데이터. 검색 응답에 생성일/스타 필드가 없어 필터 충족을 독립 확인하지 못한 결과는 확정 급성장 후보로 세지 않음. 공개 API 개별 metadata 접근 오류, 일부 후보 누락 가능. 4개 신규 원본 및 공식 신규 4개는 기존 이력에서 중복 없음 확인.

### 변화 근거와 연구 제안
- Horizon v2.1.0 12/28: 공개 Trending 수집·중복 제거·재시도 개선. 기존 수집과 동일 입력 30건에서 정확도·중복·실패 기록 대조. https://github.com/Thysrael/Horizon/releases/tag/v2.1.0
- MinerU 4.5.6: 캡션/각주 연결 및 Middle JSON 2.1, SDK/서버/UI 동시 호환 점검 필요. Apache-2.0 추가 조건(월간 활성 1억 초과 또는 월 매출 2천만 USD 초과 별도 라이선스, 온라인 서비스 표시 의무). https://github.com/opendatalab/MinerU/releases/tag/mineru-4.5.6-released
- agent-sprite-forge v1.1.3: 숫자 프레임 정렬·PowerShell 5.1 편집 파일 개선; 외부 모델 호출 제외. https://github.com/0x0funky/agent-sprite-forge/releases/tag/v1.1.3
- OR-Tools는 기존 test-lab trend/v1 T01과 중복. 추가 시험 신설 없음.
- TOP3: DeskDive(권한/비서명 HOLD, 안전한 합성 화면 20개에서 기존 관찰·중지·승인 비교), tinyasr(우선 시험, 한국어 30개 음성 CER·시간·RSS·타임스탬프), claymation(비교시험, 자체 3장면에서 수정 시간·품질·렌더 실패 비교). 모두 실측 전 UNMEASURED, 설치/도입/실행 NOT_RUN.

### 기존 프로젝트 연계 — 제안
공개 README 확인: HAE d7e50d11, AXI f472a4f4, REA_Web f90d717f, DBVORA b8c00a64, IL-LABS-SOVIA 60ae141b, test-lab trend/v1 23e2a86a. 문서상 기능과 후보를 비교한 것이며 코드 검수·실행 아님. FFAX/MLA/EAI/IAE_dev 개별 최신 설계 미확인. KIC·PayPal·UGREEN·candle_scraper 새로운 근거 없음(NO_CHANGE).
| 적용 프로젝트 | 기술 원본 URL | 구체적 활용 | 판단 | 검증 상태 |
|---|---|---|---|---|
| HAE·LA·AXI | https://github.com/lymvista/DeskDive | 합성 데스크톱 화면 관찰·중단·확인 경계 | 비교시험 설계; 비서명 실행 HOLD | README·LICENSE 일부·HEAD 확인; 제품 실제 코드/Windows/비용 NOT_RUN |
| SOVIA/BOA·ORBIT | https://github.com/lymvista/DeskDive | 화면 실행 전후 확인·실패 폐쇄 및 사용자 개입 | 비교시험 설계; 권한 변경 금지 | README·LICENSE 일부·HEAD 확인; 제품 실제 코드/Windows/비용 NOT_RUN |
| IL LABS MOTION·AXI | https://github.com/dkaraush/tinyasr | CPU 음성인식·자막·타임스탬프 | Whisper 대조; GPL 재배포 HOLD | README·LICENSE 일부·HEAD 확인; 제품 실제 코드/Windows/비용 NOT_RUN |
| REA_WEB·FFAX | https://github.com/fournarin/claymation | 권리 보유 장면의 코드 기반 애니메이션·웹 hero | 비교시험 설계 | README·LICENSE 일부·HEAD 확인; 제품 실제 코드/Windows/비용 NOT_RUN |
| MLA·EAI·IAE_dev·AXI | https://github.com/colbymchenry/codegraph | 변경 영향·caller/callee 컨텍스트 선택 | 읽기 전용 대조; 훅 변경 금지 | README·LICENSE 일부·HEAD 확인; 제품 실제 코드/Windows/비용 NOT_RUN |
| DBVORA·SOVIA | https://github.com/opendatalab/MinerU | 4.5.6 그림/표·캡션 연결 및 bbox 회귀 | 스키마 호환·권리 HOLD | README·LICENSE 일부·HEAD 확인; 제품 실제 코드/Windows/비용 NOT_RUN |
| FFAX·REA_WEB | https://github.com/0x0funky/agent-sprite-forge | v1.1.3 프레임 숫자 정렬·PowerShell 5.1 인코딩 회귀 | 합성 입력 비교 | README·LICENSE 일부·HEAD 확인; 제품 실제 코드/Windows/비용 NOT_RUN |
| HAE | https://github.com/Thysrael/Horizon | v2.1.0 공개 Trending 수집·중복 제거·웹훅 재시도 | 현재 조사 파이프라인과 비교; 외부 전송 금지 | README·LICENSE 일부·HEAD 확인; 제품 실제 코드/Windows/비용 NOT_RUN |
전체 8행은 [TECH_PROJECT_LINKAGE.md](../TECH_PROJECT_LINKAGE.md) 참조.

### 독립 상품 후보 TOP3 — 추정/기존 후보 보강, 신규 SKU 없음
| 기존 후보 | 원본·조사일 | 고객 | 납품물 | 추정 가격·기간·난이도 | 권리·위험 | 차별화·검증 |
|---|---|---|---|---|---|---|
| 기존 로컬 음성 녹취·자막 보강 | https://github.com/dkaraush/tinyasr · 2026-12-29 | 강의자·영상 제작자 | 권리 보유 오디오→SRT·텍스트·오류표 | 5만~15만원 / 1~3일 / 중 | GPL-3.0 코드·모델, 전달 시 해당 소스 제공 등 의무 및 종속물 검토; 영상 권리 | Whisper와 한국어 CER·타임스탬프·CPU/RSS 비교 |
| MEDIA-03 보강 | https://github.com/fournarin/claymation · 2026-12-29 | 소형 웹 제작사·브랜드 | 자체 소재 6~15초 루프 MP4·편집 가능한 장면 코드 | 6만~18만원 / 2~4일 / 중상 | MIT 고지·THIRD_PARTY_NOTICES·폰트/소재/코덱 권리 | 동일 장면 3종, 수정 전후 프레임 품질·렌더 시간·WebGL 검증 |
| 기존 코드/SQL 구조 분석 보강 | https://github.com/colbymchenry/codegraph · 2026-12-29 | 유지보수 팀 | 함수 관계·변경 영향 지도·근거 리포트 | 8만~20만원 / 2~4일 / 중상 | MIT 고지·종속물·소스 권한·텔레메트리 확인; 자동 설치 금지 | 20개 정답 질의에서 검색 대비 재현율·토큰·RAM 측정 |

출처: 공식 Trending, 각 공개 원본 README·LICENSE·release, 위 외부 3곳, https://github.com/OpenGithubs/github-weekly-rank/blob/main/README.md, https://huggingface.co/TelegramMessenger/TinyASR, https://silentstars.dev/projects/fournarin--claymation/, https://github.com/colbymchenry/codegraph/releases. 조사 PARTIAL(공식 12~20 미표시, 일부 정확 생성일/조회 시각/증가량 미확인). 외부 호출·설치·제품 코드·배포·권한·CI 변경 없음. 12/28 미저장 보고는 소급하지 않음.


## DAILY-2026-12-28 · PARTIAL · RECOVERED_FROM_CHAT

12월 28일 오전 자동 조사 응답에서 확인 가능한 항목만 12월 29일에 복구했다. 당시 공식 전체 순위와 개별 저장소 URL, 순위별 증가량 매칭은 미확인이다. 29일 목록으로 대체하지 않는다.

당시 기능별 증가 표시 메모는 AI 데모 제작·재현 +505, 음성 인식 +148, 업무용 소프트웨어 재구현 +1,465, 모바일 에이전트 +46, GPU 물리 시뮬레이션 +208이다. 공식 순위·저장소 통계 집계에서 제외한다. 기술 후보는 Reverse API Engineer, Orca, MinerU, LangConfig로 확인된다. 원문 일부만 회수되어 전체 TOP20과 검증표는 미복구다.

### 12/28 추가 근거 · 공식 순위에서 제외

외부 SrcLog 주간 추정 순위: stablyai/orca +18,700. gelenmedya/rustyfiles +7,600. morluto/rea +7,400. BaaRai/ARTEX +7,000. serverless-stack/blood +6,200. affaan-m/ECC +4,400. future-agi/omega +4,000. Thysrael/Horizon +3,900.

# 2026-12-29 과거 일간 보고 보완

예약 실행 시각과 당시 대화 요약을 대조했다. 아래는 부분 복구본이다. 미기재 이름·순위·링크는 미확인이다. 외부 집계는 공식 순위와 분리하며 12/15 총 스타와 전후 날짜의 대응에 불일치가 있어 증감 계산에서 제외한다. 원문 웹 재검증은 미실행. 상품 제안은 [후보 원장](../PRODUCT_IDEAS.md)에 별도 기록했다.

## DAILY-2026-12-06

PARTIAL · KST · 533a1218-823c-8327-8d4f-35d827cca404

공식 GitHub Trending 조회 성공, 표시 14개(15~20 미표시), 공식 Today 합계 +6,931. 프로젝트명 원문은 누락됐고 기능표에는 Infisical, omlx, Unsloth, skills, Bitcoin, Strata, llama.cpp, Cursor Plugins, OpenUI, free-claude-code, Figma MCP Guide, Chrome DevTools MCP, awesome-design-md, wacrm.

외부 TrendRepo 순위: icm-architect +2,780, xerj +1,521, larp +1,855, mcpfs +1,150, Argus +1,036, freebie-radar +599, free-face-recognition +454, dramaclaw +6, WinRust +404, FreeHand +679.

## DAILY-2026-12-07

PARTIAL · KST · c89b8192-bd68-8333-92f3-46dd855abeb6

공식 순위 미확인. 외부 Trending Repos 표시 순서는 icm-architect +2,723, Strata +1,170, OpenUI +1,056, Infisical +702, Unsloth +476, OpenWorker +427, Chrome DevTools MCP +405, wacrm +357, omlx +306, Basalt +304, Bitcoin +276, Decepticon +73.

## DAILY-2026-12-08

PARTIAL · KST · 9e892593-a778-832b-9156-94a93db2d33f

공식 Trending Internal Error로 공식 TOP20·증가량 미확인. Trending Repos 외부 순위 16개(+13,164): OpenCLI +124, archify +712, magnitude +1,026 등. TrendRepo 별도 순위: FreeHand +1,825, Hentai-Park +1,123, Game-Anything +1,107 등.

## DAILY-2026-12-09

PARTIAL · KST · 4ff25356-c4a8-8323-8238-b49b1380a704

공식 GitHub Trending 접근 실패(Internal Error), 공식 TOP20·증가량 미확인. Trending Repos 외부 TOP20은 09:00 KST 기준이나 프로젝트명이 검색 결과에서 누락됨(1~20위, 21위 미확인).

외부 TrendRepo: hindsight +1,419(추세초과 +1,330), covex-neuron +1,259, moss +1,193, anneal +752, Arke +936, awesome-claude-trading +550, learnharness +672, fastsh +544, Luna-Translator +534, relay-hub +329, dsh-desktop +327, Argus +922, system-design-mastery +272, ipadn +261.

## DAILY-2026-12-10

PARTIAL · KST · 157602cd-25d8-8321-9bbb-46871262a4b0

공식 Trending `Internal Error`로 공식 TOP20·증가량 미확인. 외부 Trending Repos 12개(+6,331): context-mode 1위 +1,598, Hindsight 2위 +1,573, LangBot 7위 +265 등.

## DAILY-2026-12-11

PARTIAL · KST · 81bacaa8-0ae0-832d-9749-13f6f8df70c6

공식 GitHub Trending `Internal Error`, 공식 TOP20·증가량 미확인. 외부 Trending Repos 12개, 총 +9,548(09:00 KST). 프로젝트: Hindsight, magnitude, AI Money Maker Handbook, locally-uncensored, GPUI, LangBot, context-mode, Hermes Agent, World Monitor, Elasticsearch, MiniMax Code, Salesforce Skills. 핵심: GPUI +948/4,508, Hermes Agent +384/270,205, World Monitor +239/92,263.

## DAILY-2026-12-12

PARTIAL · KST · 8dd3a5cf-fec4-8325-8af6-1ae432a7a0ed

공식 GitHub Trending은 Internal Error로 공식 TOP20·증가량 미확인. 외부 Trending Repos는 15개 중 8개 세부만 확보, 합계 +8,883. 식별 프로젝트: LangBot, AI Money Maker Handbook, Hindsight, GPUI, World Monitor, ponytail, xtool, context-mode.

핵심 프로젝트 ponytail(총 209,376, Today +643), awesome-design-md(총 135,072, 스냅샷 +1,600), mcpfs(총 2,403, 스냅샷 +1,319). 별도 후보 icm-architect +2,810, orca +1,880, sculta +1,707, Strata +1,171.

## DAILY-2026-12-13

PARTIAL · KST · 5dd287b4-55e8-8331-a2aa-bca547c4b49b

공식 GitHub Trending `Internal Error`, 공식 TOP20·증가량 미확인. Trending Repos 외부 순위 1 Hentai-Park +1,618(총 9,791), 2 security-audit-skill +1,416(86,289), 3 context-mode +1,274(37,890), 4 ponytail +1,109(210,586), 5 ARTEX +1,090(39,185), 6 LangBot +927(23,895), 7 GPUI +649(5,998), 8 World Monitor +607(93,514), 9 Hermes Agent +342(271,123). 10~12 미확인.

## DAILY-2026-12-14

PARTIAL · KST · 75eab7db-a480-8329-b8f0-1bcddb2b0e07

공식 GitHub Trending은 Internal Error로 TOP20·공식 증가량 미확인. 외부 Trending(00:00 UTC/09:00 KST) 식별 순위: 1 Hentai-Park 11,584/+1,646, 2 ponytail 211,914/+1,316, 3 context-mode 39,030/+1,059, 4 security-audit-skill 87,013/+820, 5 World Monitor 94,138/+604, 6 Hermes Agent 271,650/+576, 7 llmfit 40,172/+202, 8 libredesk 4,174/+134, 9 Shannon 53,382/증가량 미확인.

## DAILY-2026-12-15

PARTIAL · KST · 37831b4d-37f4-8321-9ff3-f0a2a5716e32

공식 GitHub Trending 접근 실패(Internal Error), 공식 TOP20·증가량 미확인. 외부 Trending 09:00 KST 기준 13개 중 1~8위 식별: context-mode 14,898(+3,377), HyperFrames 40,298(+1,527), libredesk 104,100(+1,514), Shannon 4,946(+768), Hermes Agent 54,049(+673), llmfit 272,280(+671), free-claude-code 40,736(+547), 8위 프로젝트 79,997(증가량 미확인).

## DAILY-2026-12-16

PARTIAL · KST · 0dedc76c-a2ec-832d-aee4-24ca081be162

공식 GitHub Trending은 `Internal Error`로 TOP20·공식 증가량 미확인. 외부 Trending(2026-12-16 09:00 KST)은 11개 식별, 전체 +12,732. 1위 HyperFrames +3,193, 2위 Hentai-Park +2,654, 3위 Decepticon +1,685, 4위 Horizon +1,216, 5위 context-mode +968, 6위 Hermes Agent +953, 7위 skills +672, 8위 rusty-teams +621, 9위 superpowers +588, 10위 OpenAI Plugins +106, 11위 Kronos 증가량 미확인.


## DAILY-2026-12-30

조사 시작 2026-12-30 10:00 KST; 조회 회차 내 개별 서버 시각 미표시. 상태 PARTIAL (공식 11개 표시, 12~20 미표시; 전체 실행·권리 검증 NOT_RUN). 기준 대상 HEAD ffd58a0dd261aa1a8c4c4a0d385c206f62076758. 중앙 정책/상태/상품 마스터의 12/30 조회 HEAD 35e3b9505c86d0105bf92fed5d3dc4215a93ee5b, 정본 §0J·SWU §0E·AGENTS 및 일간 정책/BRANCH_README 확인. 제품별 최신 실제 소스와 실기기 비교는 NOT_RUN. 기존 30 후보·69 원본 및 이전 기록 보존.

### 사실 — 공식 Today 표시 그대로

출처 https://github.com/trending (Date range Today; 언어 필터 없음). 검색 스니펫과 직접 페이지 총수가 달라 직접 페이지 단일 표 채택. 표시 합계 +12,648. 순위는 표시 순서, 증가량은 GitHub 표시값으로 KST 24h 직접 측정 아님. 원본 README 앞부분, LICENSE 원문 일부, HEAD commit 11/11 조회; latest release 링크 10/11 태그 확인, everything은 릴리스 없음 표시. HEAD 조회 시점과 웹 릴리스 스냅샷 시점은 다를 수 있다. LICENSE/NOTICE/종속물 전수·실행 모두 NOT_RUN.

| 순위 | 원본 repo | 총 stars | stars today | 기능/실용 사례 | LICENSE 확인 범위 | HEAD commit | latest release |
|---:|---|---:|---:|---|---|---|---|
| 1 | https://github.com/0x0funky/agent-sprite-forge | 12964 | +2028 | 게임 스프라이트·프레임·지도 제작 | MIT | b04eff2879d7197150dc0cc62ced638d3f0ddeb8 | v1.2.1 |
| 2 | https://github.com/BitterSecurity/Decepticon | 30344 | +2514 | 보안 평가 에이전트; 허가된 방어 평가만, 실제 실행 제외 | Apache-2.0 | 4a2fe170dc0569b2229fe95cee30b06531297c57 | v2.2.2 |
| 3 | https://github.com/Thysrael/Horizon | 23742 | +1223 | 뉴스 선별·정리 자동화 | MIT | 746636a825e737408178eb0a34d0ce55a13e160c | v2.1.0 |
| 4 | https://github.com/thisnick/agent-wechat | 5103 | +1875 | 메시지 클라이언트·CLI; 자체 합성 메시지 계약 연구 | MIT | 06ecc2f2def6cee634e3f5df248ac4eb4d7bfb31 | v4.18.0 |
| 5 | https://github.com/shinyobjectz/raea | 7745 | +222 | React/TS 기반 GPU 렌더·영상/3D·게임 | FSL-1.1-ALv2; 경쟁 용도 제한 | 5f761ae65c7e409565887e58dceea9791af5322e | v0.2.0 (12/13) |
| 6 | https://github.com/infiniflow/ragflow | 96653 | +273 | 문서 파싱·근거 검색·업무 지식 질의 | Apache-2.0 | a14bbb40cd8f6eacf50d60d7b4f78a60b74514e9 | v1.1.0 (12/07) |
| 7 | https://github.com/Panniantong/Agent-Reach | 130212 | +1682 | 공개 자료 검색·수집; 약관과 접근권 제한 | MIT | 6b0b283ef90c6078ba1e49d84bfd8b1b24b05722 | v1.6.3 |
| 8 | https://github.com/mattpocock/skills | 360758 | +1073 | 개발 스킬·요구사항/테스트 절차 | MIT | 558baad362af1352fb24c7998d758ba15ed8d581 | v1.3.2 |
| 9 | https://github.com/pbakaus/impeccable | 132984 | +528 | UI 디자인 검토·품질 기준 | Apache-2.0 | 98b3a9d307d5e2477bac5fba66b557c8728bf3ad | engine-v0.1.58 (12/29) |
| 10 | https://github.com/HeyPuter/everything | 17423 | +865 | 업무 소프트웨어 대체 구현 모음; 자체 요구사항 비교 | MIT | 29453aee8ca22aa6128d7eb7a5e91353de000631 | GitHub 릴리스 없음 표시 |
| 11 | https://github.com/NousResearch/hermes-agent | 277492 | +365 | 개인 에이전트·기억·예약 UX | MIT; OAuth 클라이언트/제3자 자격증명 별도 | f223df8517064b0de196b200baca8951f400c3d4 | v1.1.2 (12/27 notes, 12/28 페이지) |

12~20위 미표시/미확인. 12/29 기록과 비교하면 agent-sprite-forge/Horizon/agent-wechat 재등장; v1.2.1 스프라이트 프레임·타일 회귀, raea와 ragflow의 렌더/검색 기능이 주목된다. 전체 전일 순위가 부분 조사라 정확한 순위 변동 전수 산출 안 함.

### 독립 외부 보드 — 공식과 분리

A https://trending.ddewhurst.com/ 12/30 00:00 UTC = 09:00 KST; stars today 내림차순, 11개 +12,696. GitHub Trending/API 기반 추적기라 공식과 원천 일부 공유, 독립 측정으로 과장하지 않음. 순위/총/증가: 1 Decepticon 30350/+2508; 2 agent-sprite-forge 12964/+2086; 3 agent-wechat 5106/+1877; 4 Agent-Reach 130214/+1676; 5 Horizon 23744/+1197; 6 skills 360760/+1134; 7 everything 17431/+692; 8 impeccable 132986/+561; 9 hermes-agent 277495/+390; 10 raea 7748/+295; 11 ragflow 96653/+280. A와 공식 11개 공통, 숫자/순서는 별도.

B https://trendrepo.dev/ 12/30 00:20 UTC = 09:20 KST; Today는 미국 Pacific 자정부터, 기본 Above pace(전일 페이스 초과) 순서. https://trendrepo.dev/about 는 별도 오래된 랭킹 사례도 표시하므로 오늘 보드 기준시각 사용. 관심 행 순위/총/Today/above: 2 gflow4ai 2064/+2064/+2064; 3 plugins 30313/+1779/+1540; 6 tinyasr 6673/+2769/+1287(HTML 표시로 기존 dkaraush/tinyasr와 동일 경로 미확정); 8 ReadmeProof 1189/+1181/+1180; 9 idorbite 1951/+1103/+1104; 10 CIFirstAid 1012/+1003/+1002; 12 everything 17442/+1212/+646; 13 raea 7754/+793/+628; 16 co-op 547/+545/+545; 17 tinydroid 2234/+1217/+527; 22 mobile-runner 788/+524/+384. B는 GitHub star 이력과 독자 페이스 집계를 사용하며 A와 모집단/기간이 다름. B 순위는 일부 관심 행만 기록, bare name과 원본은 설명 일치로 식별한 잠정 매칭(별도 GitHub 원본 접근 확인); 정확 소유자 불명·위험 소프트웨어는 후보 제외. 총량/증가 합산 금지. 외부 값 자체의 신뢰성·급증 원인 미검증.

### 순위 밖 독립 발굴 (중요도순, 분석/제안)

GitHub 공개 repo 검색 8개 분야 created:>=2026-11-30 stars:>=50 is:public, 각 최대 3개: AI coding automation 3, coding agent MCP 3, reverse engineering codegraph 0, n8n workflow automation 1, UI visual regression screenshot 0, software testing security 2, local LLM inference 3, data automation SQL 0. 반환 메타데이터에 생성일/스타 수 없음; 이름만 보고 신규 고유 후보 확정 안 함. 별도 웹 검색 AI 자동화/MCP, 코드그래프·역공학, UI 시각 검증, n8n/워크플로, 보안/테스트, 로컬 추론, SQL/데이터 수행. 개별 후보 이름 검색 및 README/LICENSE/commit/release 검토. 누락 위험: 키워드/검색색인 지연, repo API 생성일 접근 실패, 외부 보드 bare name 매칭 한계. 정확 생성일 없는 것은 추정하지 않음. 3개 동일 제작자 도구의 급상승은 품질·독립성 보장 아님.

| 후보 | 외부 수치/발견 근거 | LICENSE 확인 범위 | HEAD | release 확인 | 요구사항 | 활용·권고·최소 시험 |
|---|---|---|---|---|---|---|
| https://github.com/zuhairhalawa/ReadmeProof | B #8, 총 1,189 / Today +1,181 / above +1,180; 2개월령, 정확 생성일 미확인 | MIT | 3db27b86d24215a4e28de15673f037feeced9328 | README npm 0.1.0; GitHub latest Internal Error | Node CLI; 정적 검사 오프라인, 실행 검사는 Docker 전용 | 바로 비교시험: 해총·HAE·IAE_dev 납품 README/실행 지침 검증. 정상/오류 20개 합성 문서, 기존 체크리스트 대비 누락·오탐·시간. 정적 통과와 실제 실행 구분. Docker 경로 제외. |
| https://github.com/zuhairhalawa/CIFirstAid | B #10, 총 1,012 / Today +1,003 / above +1,002; 2개월령, 정확 생성일 미확인 | MIT | a10308b25eea001f671b6cd36ba859b05ad99446 | README v0.1.0; latest Internal Error | Node/TypeScript; 로컬 저장 로그만, GH 자격증명 연결 불필요 | 바로 비교시험: 해총·HAE·IAE_dev·SOVIA 오류 원인과 근거 줄 압축. 합성 로그 20개, 원인 분류/근거 일치율/토큰/시간; 원인 미확인과 진단 성공 구별. |
| https://github.com/zuhairhalawa/idorbite | B #9, 총 1,951 / Today +1,103 / above +1,104; 53일령, 정확 생성일 미확인 | MIT | e393baf7677e74ed1404f9b3eebe3790c4042b76 | latest Internal Error; npm 미게시 README | Node 20+; TS 정적 분석, API 키 불필요(저자) | 바로 비교시험: SOVIA/QE·HAE·DBVORA, 승인된 합성 코드 20개에서 권한 경계 누락 탐지율·오탐·시간; 결과는 후보 경고이지 취약점 확정 아님. 실제 대상 호출 금지. |
| https://github.com/LeoBernazzoli/co-op | B #16, 총 547 / Today +545 / above +545; 14일령. 외부 SilentStars 12/15 14:48 생성(타임존 미표시, API 미확인) | MIT | 13c35a27051eb65eb5ba4b67e8bc183efda09c4f | v2.0.3 (12/28 페이지) | 팀 릴레이·플러그인; 비밀 공유 위험, 실제 환경 미확인 | HOLD: 해총·IAE_dev의 충돌 사전 예측. v2.0.3 이전 암호화 필터 파일 평문 공유 결함 공개; 합성 오프라인 diff 20쌍에서만 충돌 탐지 설계. 릴레이/훅/실코드 공유 금지. |
| https://github.com/Plicerin/freecode | 웹 발견; 정확 생성일·총 stars·증가 미확인, 최근 12/13 commit | MIT | eae4c57334d2e11563e1d55d319c32f679c85d78 | README 0.1.20 (12/12), GitHub 릴리스 없음 표시(검색 스냅샷) | Node 20+ 또는 Bun; mock 및 Ollama 경로; Docker 실행 경계 제외 | 비교시험: AXI·MLA·EAI/HAE, 같은 합성 과제에서 검증 영수증, 권한 거부, 재시도 및 예산 처리 비교. mock 결과를 모델 성능으로 집계 금지; 기존 실행기 대체 미승인. |
| https://github.com/zhinea/tinydroid | B #17, 총 2,234 / Today +1,217 / above +527; 1일령. 외부 GitDiscover 12/28 생성, 정확 API 미확인 | PolyForm Noncommercial 1.0.0; README의 개인 개발자 예외 문구와 LICENSE/릴리스 상업 제약 확인 필요 | 97f9aec16dd7eade85f2c5feaa5429af5eb84718 | v0.11.5 (12/29) | Android 11 호환 계층; Windows x64/브라우저; 미서명 및 텔레메트리 | HOLD: REA_APP·HAE 모바일 QA. 저자 Linux 368개 앱 중 169 정상 기능, 179 시작만 확인, 20 실패; 50MB 주장 독립 미검증. 권리·공급망·네트워크 검토 전 설치/업무 적용 금지. |
| https://github.com/andrew-babo/gflow4ai | B #2, 총 2,064 / Today +2,064 / above +2,064; new today. GitDiscover/Trend Tower 12/29 생성; API 미확인 | MIT 코드; Flow 서비스 약관·크레딧·미디어 권리 별도 | f59c14e683b7ba7df1412496f8bebc94b6df58d5 | README 0.5.15 (12/29); GitHub 릴리스 없음 표시 | Windows 10/11 x64 Chrome, Node 22+/Bun 빌드; 미서명·외부 계정 의존 | HOLD: FFAX·IL LABS Motion 큐 복구/중복 제출 방지 설계 참고. 무료 코드가 무료 생성 의미 아님. 계정·터널·로고 제거·실서비스 자동화 미실행. 합성 작업 큐만 검토. |
| https://github.com/nassim-arifette/mobile-runner | B #22, 총 788 / Today +524 / above +384; 11일령, 정확 생성일 미확인 | README MIT OR Apache-2.0; LICENSE 경로 404, 전문 미확인 | 461a6ff2cf907197a244971711efe88de84f6c19 | v0.2.0 | Android/iOS 모의 장치; RAM 검사 안내, Windows/iOS 실제 호환 미확인 | HOLD: REA_APP·HAE. 현 PC VM 금지·iOS 환경 제약. 문서 수준 검토만, 승인된 자체 앱의 동일 테스트 계약 비교. |
| https://github.com/n8n-io/n8n | 공개 12/29 릴리스 별도 발굴; 생성일·총 stars·증가 이번 미확인 | Sustainable Use License / Enterprise 별도 | a6ba875f7f6535e0b5022702e6a98b2edcc4edd3 | n8n@2.50.21 (12/29, ca72e16) | 자체 호스팅·워크플로; 모델과 sandbox 비용 별도 | 비교시험: HAE·UGREEN·DBVORA·PayPal. MCP로 저장된 워크플로 버전도 정리 대상에 포함하는 변경. 합성 버전/복구/보존 계약 시험 제안. 운영 DB·CI 변경 금지. |

추가 원천: https://github.com/n8n-io/n8n/releases/tag/n8n%402.50.21 ; https://github.com/LeoBernazzoli/co-op/releases/tag/v2.0.3 ; https://github.com/zhinea/tinydroid/releases/tag/v0.11.5 ; https://github.com/shinyobjectz/raea/releases/tag/v0.2.0 ; https://silentstars.dev/projects/leobernazzoli--co-op/ ; https://gitdiscover.org/repositories/andrew-babo/gflow4ai ; https://gitdiscover.org/repositories/zhinea/tinydroid ; 각 원본 README/LICENSE/releases/latest. README 앞부분/HEAD 9/9, LICENSE 8/9(모바일 404), 4종 latest 태그( co-op, tinydroid, mobile-runner, n8n 특정 릴리스), 2종 GitHub 릴리스 없음, 3종 latest 접근 오류. ReadmeProof/CIFirstAid/idorbite는 CPU-first 후보; Node 요구 버전 일부만 확인. 4GB VRAM/16GB RAM/Windows 환경 적합성 및 개발시간/토큰 절감 UNMEASURED, 직접 실행·설치·외부 계정 연결 금지. raea API 생성 2026-10-18 18:08:48 UTC, API 총 7795는 공식 목록 7745와 별도; FSL 내부 사용/허용 전문 서비스와 경쟁 제공 제한 구분, 제품 대체 HOLD. RAGFlow v1.1.0 단일 프로세스 모드 저자 설명만, 현 PC 호환 미확인. Hermes v1.1.2 기억 변경 리뷰·파일 버전 복구 참고. 사용자 승인 전 권한/운영 변경 없음.

### 기존 프로젝트 연계 분석

| 적용 프로젝트 | 정확한 원본 URL | 활용 기능 | 판단 | 검증 상태 |
|---|---|---|---|---|
| 해총·HAE·IAE_dev | https://github.com/zuhairhalawa/ReadmeProof | README 계약의 파일·스크립트·링크 정적 검증 | 비교시험; Docker 실행 제외 | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| 해총·HAE·IAE_dev·SOVIA/QE | https://github.com/zuhairhalawa/CIFirstAid | 로컬 CI 로그 원인·근거 추적·토큰 절감 검증 | 비교시험; 비식별 합성 로그 | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| SOVIA/QE·HAE·DBVORA | https://github.com/zuhairhalawa/idorbite | JS/TS API 권한 계약 누락 후보 | 방어적 합성 정적 비교 | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| 해총·IAE_dev | https://github.com/LeoBernazzoli/co-op | 변경 충돌 사전 감지·분리 작업 조율 | 공유/릴레이 HOLD; 2.0.3 보안 수정 확인 | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| AXI·MLA·EAI·HAE | https://github.com/Plicerin/freecode | 검증 영수증·로컬 모델 어댑터·실행 거부 | mock/실모델 구분 비교 | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| REA_APP·HAE | https://github.com/zhinea/tinydroid | 가벼운 Android 호환성·앱 검수 | 권리/텔레메트리/미서명 HOLD | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| REA_APP·HAE | https://github.com/nassim-arifette/mobile-runner | 모바일 테스트 그룹 및 자원 한도 | 환경·권리 HOLD | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| FFAX·IL LABS MOTION | https://github.com/andrew-babo/gflow4ai | 작업 큐 중단 후 중복 없는 재개 | 계정/과금/권리 HOLD; 합성만 | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| FFAX·REA_WEB·IL LABS MOTION | https://github.com/shinyobjectz/raea | 편집 코드·프레임·GPU 렌더 비교 | FSL 경쟁 용도 및 4GB 호환 HOLD | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| MLA·EAI·DBVORA·SOVIA | https://github.com/infiniflow/ragflow | 문서 검색·인용·단일 프로세스 배치 개념 | 기존 검색 보완; 실제 자원/권리 검증 | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| HAE·IAE_dev·MLA | https://github.com/NousResearch/hermes-agent | 기억 변경 검토·파일 복구 UX | 합성 비교; 외부 OAuth/예약 변경 금지 | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| REA_WEB·FFAX·ORBIT | https://github.com/pbakaus/impeccable | UI 비평·감사·접근성 기준 | 비교시험; 자동 설치 금지 | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| REA_WEB·REA_APP·IAE_dev | https://github.com/HeyPuter/everything | 자체 앱 요구사항/기능 동등성 검수 | 소스·상표·자산 권리 별도; 직접 복제 금지 | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| FFAX·REA_WEB | https://github.com/0x0funky/agent-sprite-forge | v1.2.1 프레임 순서·끝 상태·타일 좌표 회귀 | 권리 보유 합성 장면 비교 | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |
| HAE·UGREEN·DBVORA·PayPal | https://github.com/n8n-io/n8n | v2.50.21 MCP 저장 버전 정리·보존/복구 검증 | 합성 비교; 실DB·실결제 금지 | README·LICENSE 일부·HEAD 확인 범위(모바일 LICENSE 미확인); 제품 코드/Windows/실행/비용 NOT_RUN |

KIC·candle_scraper 이번 직접 신규 연계 NO_CHANGE. 이미 있는 Trend Lab 등 다른 repo에 쓰지 않음. [연계 원장](../TECH_PROJECT_LINKAGE.md). 

### 독립 납품 TOP3 — 제안, 기존 후보 보강

| 기존 후보 | 원본·조사일 | 고객 | 납품물 | 추정 제안가·기간·난이도 | 권리/위험 | 차별화·검증 |
|---|---|---|---|---|---|---|
| 기존 DEV-06/개발 검수 보강 | https://github.com/zuhairhalawa/ReadmeProof · 2026-12-30 | 소형 개발팀·외주 인수자 | README 3개·설치 계약·파일/줄 근거·정적 검사 보고서 | 4만~12만원 / 1~2일 / 중 | MIT 고지·종속물; 정적 검사만, 명령 자동 실행 금지 | 정상/결함 20개, 실제 설치 검증 별도; 누락·오탐·시간 |
| 기존 CI 장애 진단 후보(2026-11-20 opensre) 보강 | https://github.com/zuhairhalawa/CIFirstAid · 2026-12-30 | 소형 SaaS·개발팀 | 비밀 제거 로그 최대 5개·원인/근거 줄·재현 계획 | 6만~18만원 / 1~3일 / 중 | MIT 고지·종속물·로그 권리; 원격 GH 연동 제외 | 단순 요약보다 원인 증거, 합성 로그 20개와 비밀 마스킹·오탐 |
| 기존 DEV-01 코드 보안 감사 보강 | https://github.com/zuhairhalawa/idorbite · 2026-12-30 | 자체 JS/TS API 운영팀 | 승인된 사본의 권한 일관성 검토표·근거·수정 권고 | 8만~25만원 / 2~4일 / 중상 | MIT 고지·종속물, 고객 코드 외부 전송/실서비스 호출 금지 | 정답 합성 권한 계약 20개 및 오탐 검수; 정적 후보와 확인된 결함 구분 |

가격은 50% 정책 고려한 제안가 가설, 기간 추정. 제품 개발·고객 수요·권리/재배포 전문·실행 미검증, 사전 게이트 UNASSESSED/출시 HOLD. 새 SKU 0. 납품물은 기존 내부 repo 없이 별도 작성할 수 있는 보고서 가설이다. 오늘은 합성 시험 설계만, 코드/설치/실서비스/CI/배포/권한/유료 API 변경 없음. 사용자 개인정보·고객 코드 미기록.


## DAILY-2026-12-31

조사 시작 2026-12-31 10:00 KST 무렵; 개별 조회시각은 회차 내, 초 단위 미확인. PARTIAL: 공식 Today 16개, 17~20 미표시. 기준 daily HEAD 56ca6ef8815c8611b5559783c6b504077609059d. 중앙 HEAD c7157e09dc838a4552887b2bc07074aff9d65bbe AGENTS·정본 §0J/§0E·STATUS/HANDOFF 및 일간 정책/BRANCH_README·기존 30개 마스터·69개 원본 누적 원장 조회. 제품별 실제 최신 코드 비교는 NOT_RUN. 기존 이력 보존.

### 사실 — 공식 Today (언어 전체)
출처 https://github.com/trending 직접 페이지 표시 순서; 검색 색인 및 외부와 숫자 차이 때문에 혼합하지 않음. 표시 증가량 합계 +17516. README 앞부분 16/16 조회, LICENSE 원문 앞부분 14/16 식별(1,16 미확인), 최근 커밋 API 16/16(최근 조회 결과; 릴리스와 같은 SHA라고 가정하지 않음), latest 태그 13/16, 3개는 게시 릴리스 없음 표시. 각 원본 /README.md·/LICENSE(또는 LICENSE.md)·/commits·/releases/latest 참고. 실제 실행·종속 라이선스 감사 NOT_RUN.

| 공식 순위 | 원본 | 총 stars | Today 증가 | 기능/사례 | LICENSE 일부 | 최근 commit | release |
|---:|---|---:|---:|---|---|---|---|
| 1 | https://github.com/cursor/plugins | 32610 | +2631 | 개발 도구 플러그인 규격·통합 | 미확인 | af458a9b16b38f5777f6961c27cd628910380dfa | 게시 릴리스 없음 |
| 2 | https://github.com/0x0funky/agent-sprite-forge | 14735 | +2252 | 2D 캐릭터·맵·게임 그래픽 제작 | MIT | b04eff2879d7197150dc0cc62ced638d3f0ddeb8 | v1.2.1 |
| 3 | https://github.com/mattpocock/skills | 362352 | +1703 | 개발 절차·요구 분석·테스트 스킬 | MIT | 558baad362af1352fb24c7998d758ba15ed8d581 | v1.3.2 |
| 4 | https://github.com/OpenBMB/VoxCPM | 46671 | +487 | 다국어 음성 합성·동의 기반 음성 디자인 | Apache-2.0 | 300e4260b509066151d623dc9c0aa922cf82232b | 2.0.3 |
| 5 | https://github.com/pbakaus/impeccable | 133977 | +1077 | UI 비평·디자인 품질 점검 | Apache-2.0 | 98b3a9d307d5e2477bac5fba66b557c8728bf3ad | engine-v0.1.58 |
| 6 | https://github.com/BitterSecurity/Decepticon | 32052 | +2028 | 보안 평가 연구; 승인된 방어 범위만 | Apache-2.0 | 39dea04949ec9016cb6cc844dfae36e1689861f2 | v2.2.2 |
| 7 | https://github.com/infiniflow/ragflow | 97195 | +626 | 문서 검색·근거 연결 인프라 | Apache-2.0 | 74473e9631c37846ea3b9236a988f1abd47eb3e6 | v1.1.0 |
| 8 | https://github.com/thisnick/agent-wechat | 5774 | +978 | 메신저 연동; 현재 개발 중단·릴리스 제거 | MIT | a85312d07758d66836d1b88b3ca93579ea4bde2a | 게시 릴리스 없음 |
| 9 | https://github.com/coreyhaines31/marketingskills | 69905 | +409 | 카피·SEO·전환 분석 절차 | MIT | 47035bbd89c1b472dc54c011189d234d68e9c234 | v2.14.66 |
| 10 | https://github.com/opendatalab/MinerU | 89686 | +487 | 문서 표·OCR·구조 추출 | Apache-2.0+추가 조건 | 60228aa09f6cddd46949b95759aeeb2cb1ea2473 | 4.5.8 |
| 11 | https://github.com/firecrawl/firecrawl | 226364 | +504 | 허가된 웹 자료 구조화 | AGPL-3.0 | fb17b5f2203761c76769d57e5216b890d60b775a | v2.11.0 |
| 12 | https://github.com/obra/superpowers | 346103 | +580 | 재사용 가능한 개발 방법론 | MIT | 522986dabe61efd8bee711a6ffe30df679cf6195 | v7.1.0 |
| 13 | https://github.com/physicsdolphin/nv-uefi-unlocker | 5818 | +1217 | GPU 펌웨어 변경 연구; 위험으로 제외 | GPL-2.0 본문 | d2d0646fe53f634df5a9f491d8abfbcf4f780cc3 | v2.2.1 |
| 14 | https://github.com/yushui2022/Moltskin-Browser | 2797 | +600 | 브라우저 프로필 격리; 우회 기능 제외 | MIT | 39d00ea93ec7dd7d64aa4e3f9a9dff0da6dd0e68 | v1.0.21 |
| 15 | https://github.com/NousResearch/hermes-agent | 278198 | +779 | 개인 에이전트·기억 관리 | MIT | 932ca7f918800d141232facbfdbbed7cbafcdc64 | v1.1.2 |
| 16 | https://github.com/togg53192-cmd/jailbreaks | 32913 | +1158 | 안전 정책 우회 자료; 연구/상품 제외 | 미확인 | bebb230c4cc3960e17da0aedbefb2757298558f4 | 게시 릴리스 없음 |
|17~20|미표시|미확인|미확인|—|NOT_RUN|NOT_RUN|NOT_RUN|

### 외부 별도 관측
A https://trending.ddewhurst.com/ 12/31 00:00 UTC=09:00 KST, 16개, 표시 합계 +17,262. 사이트는 GitHub Trending과 API 원자료 이용, 독립 인기 증거 아님. 일간 stars today 정렬.
| 외부 순위 | repo | 총 스타 | 표시 증가 |
|---:|---|---:|---:|
| 1 | https://github.com/cursor/plugins | 32614 | +2574 |
| 2 | https://github.com/0x0funky/agent-sprite-forge | 14738 | +2326 |
| 3 | https://github.com/BitterSecurity/Decepticon | 32057 | +2052 |
| 4 | https://github.com/mattpocock/skills | 362353 | +1689 |
| 5 | https://github.com/physicsdolphin/nv-uefi-unlocker | 5822 | +1170 |
| 6 | https://github.com/togg53192-cmd/jailbreaks | 32916 | +1164 |
| 7 | https://github.com/pbakaus/impeccable | 133977 | +1065 |
| 8 | https://github.com/thisnick/agent-wechat | 5774 | +1024 |
| 9 | https://github.com/NousResearch/hermes-agent | 278200 | +776 |
| 10 | https://github.com/infiniflow/ragflow | 97196 | +635 |
| 11 | https://github.com/obra/superpowers | 346104 | +541 |
| 12 | https://github.com/yushui2022/Moltskin-Browser | 2798 | +520 |
| 13 | https://github.com/firecrawl/firecrawl | 226364 | +515 |
| 14 | https://github.com/OpenBMB/VoxCPM | 46672 | +495 |
| 15 | https://github.com/opendatalab/MinerU | 89687 | +403 |
| 16 | https://github.com/coreyhaines31/marketingskills | 69905 | +313 |

B https://trendrepo.dev/ 12/31 00:20 UTC=09:20 KST, US Pacific 12/30 00:00부터 일부 일간 창; Above pace 정렬. 선별 표시 #1 wet-pixels 1806/+1806all/above +1806, #6 blood 28777/+3825/above +1027, #9 tinyasr 11799/+3547/above +587, #13 brainmaxxing 1070/+402/above +368, #16 translate-book 2948/+287/above +281. 의심스러운 배포·게임 우회 관련 항목 제외. 원본 미식별 후보는 확정하지 않음. https://trendrepo.dev/about 방법론과 표 지표 분리; all은 전체 스타.

C https://zhuikan.com/b/daily 12/31 보드, UTC 02/14 스냅샷 차분(정확 표본 시각 미확인; 10시 KST 이후 시각으로 가정하지 않음). 별도 독립 수집 설명 확인, warming up 안내 병기. 표시 상위 10개만 발췌.
| 외부 순위 | repo | 총 스타 | 표시 증가 |
|---:|---|---:|---:|
| 1 | https://github.com/stablyai/orca | 225691 | +2903 |
| 2 | https://github.com/anomalyco/blood | 28110 | +2848 |
| 3 | https://github.com/dkaraush/tinyasr | 11329 | +2646 |
| 4 | https://github.com/cursor/plugins | 32448 | +2267 |
| 5 | https://github.com/morluto/rea | 517030 | +1541 |
| 6 | https://github.com/togg53192-cmd/jailbreaks | 32810 | +1315 |
| 7 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | 176546 | +840 |
| 8 | https://github.com/BitterSecurity/Decepticon | 31874 | +811 |
| 9 | https://github.com/DietrichGebert/ponytail | 222591 | +787 |
| 10 | https://github.com/Ray-lea/Argus | 45229 | +775 |

B와 C는 별도 집계 방식의 교차 관측; TinyASR·blood 상승이 공통이며 수치를 합산하지 않음.

### 추가 독립 발굴·분석
GitHub 공개 검색 created:>=2026-12-01 stars:>=50 is:public 조건으로 8개 주제(AI 개발 자동화, 코딩 agent MCP, 역공학 codegraph, n8n workflow, UI visual regression, security testing, local LLM inference, data automation) 각 최대 4개 조회. 역공학·UI 0건; 나머지 결과는 이름만 반환되어 생성일·총수 독립 확인 미완. 웹 8개 주제 키워드 검색과 정확한 후보명 재검색 수행. 최신 날짜 포함 다중 검색은 n8n 쪽에 편중됐으며 후보별 전수 발견·정확 생성일은 PARTIAL. 최근 생성일 API 직접 접근 오류; 외부 날짜는 별도 표기. 확인 회차 10:00 KST 무렵. 아래 6개는 공식 TOP16과 별개이며 이전 소개 중 유의미한 변화만 재기록.

| 원본 | 관측 근거 | 확인한 원본/버전 | 환경·비용·검증 |
|---|---|---|---|
| https://github.com/dkaraush/tinyasr | 기존 재평가; TrendRepo #9 11,799 / Today +3,547 / 7d +11,267 / above +587; Radar #3 별도 11,329/+2,646; 51일령, 정확 생성일 미확인 | README·Apache-2.0 LICENSE 앞부분·HEAD c2e03f26442ab2e4b9e14c3919a85eede2f86d84; 릴리스 없음. 12/30 제작자 변경 확인; HF 카드 Apache-2.0, HF LICENSE 접근 실패 | Rust x86 CPU/WASM; 파일 30~38MiB, 최신 README RAM 약 120MiB(저자 주장). 종속물·훈련데이터 권리/고정 SHA 확인 후 Whisper 비교 |
| https://github.com/DeadInternetStudios/wet-pixels | TrendRepo #1 1,806/+1,806all(신규), 외부 Trend Tower 12/30 생성·1,429 stars(별도 스냅샷), 정확 API 생성시각 미확인 | README·MIT LICENSE·HEAD 43d41088d260bf9024a34468a14c3b249dafde9c; v0.2.0-alpha.1 12/30 표시, 프리릴리스 | Python 3.10+/Pillow 10+, Windows 안내 확인; 조명 렌더 Godot 4.8 및 GPU 필요. 자체 스프라이트 3종에서 기존 도구와 프레임/피벗·렌더/수정 시간 비교 |
| https://github.com/poteto/brainmaxxing | TrendRepo #13 1,070/Today +402/above +368, 10개월령; 정확 생성일 미확인 | README·MIT LICENSE·HEAD ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc; latest 접근 실패 | Markdown vault, Claude Code hooks; Codex 호환 미확인. 원리만 합성 기억 30건 비교; 세션 원문 수집/훅 설치 금지 |
| https://github.com/A7s-AI/a7s-builder | 최근 30일 GitHub 검색 후보; 12/18 발표 자료; 정확 생성일/현재 총 stars/증가 미확인(2주 전 웹 118 stars) | README·MIT LICENSE·HEAD 88de6702858e4d7497622851ee4fbb059d715b75; v1.8.0 | Node 24+/pnpm, 로컬 프리뷰와 서비스 운영 비용 분리. Cloudflare·결제·원격 AI 필요 가능, 실제 도입 HOLD; 로컬 합성 설계의 모듈 경계만 검토 |
| https://github.com/deusyu/translate-book | TrendRepo #16 2,948/Today +287/above +281, 9개월령; 정확 생성일 미확인 | README·MIT LICENSE·HEAD b1873731cb2de47a9cac8a1ffa8ebf71c00e78c1; v2.8.0 | Python 3.9+, Pandoc, Calibre, Windows WSL 명시; 현 환경 직접 적용 HOLD. 문단 정렬·용어집·재개 구조만 비교, 번역권·외부 모델 비용 별도 |
| https://github.com/n8n-io/n8n | 기존 중요 릴리스; 생성일/총 stars/기간 증가 미확인 | 12/30 v2.50.22, stable 3.7.8, beta 3.8.4 공개 릴리스 확인; 이번 README/LICENSE/HEAD NOT_RUN | IME 표현식 유지·워크플로 목록 성능·테스트 실행 경계 개선; 기존 fair-code 상용 호스팅 제한·실환경 확인 전 도입 HOLD |

핵심 TOP3: 1) TinyASR 재평가 — https://github.com/dkaraush/tinyasr/activity 및 https://github.com/dkaraush/tinyasr/issues/80 (12/30 제작자 Apache-2.0 변경 설명), https://huggingface.co/TelegramMessenger/TinyASR 카드 확인. 기존 12/29 GPL 기록 보존, 신규 버전 권리 재검토. 모델 원문 LICENSE 접근 실패·종속 데이터 권리 미완료. T05 합성/권리 확보 음성 30건 Whisper 대비 CER/RTF/RSS·타이밍; 2) Wet Pixels — https://github.com/DeadInternetStudios/wet-pixels/releases/tag/v0.2.0-alpha.1 및 https://github.com/DeadInternetStudios/wet-pixels/blob/main/docs/install.md, MIT 변경 프리릴리스(렌더러 변경 없음). 자체 장면 3개 비교. 3) Brainmaxxing — 기억 30개에 수정·철회·출처 충돌 삽입, 기존 기억 방식 대비 최신 사실 회수·폐기정보 오사용·토큰/시간 비교. 자동 훅/실제 채팅/권한 변경 금지. 모두 시험 권고 또는 HOLD이지 실행 결과 아님.

중요 변화: Agent WeChat README 개발 중단/다운로드 제거, https://github.com/thisnick/agent-wechat/releases 릴리스 없음. 높은 인기에도 신규 채택 HOLD. MinerU https://github.com/opendatalab/MinerU/releases/tag/mineru-4.5.8-released 12/30 혼합 방향 스캔·누락 표·중복 문자 개선. n8n https://github.com/n8n-io/n8n/releases 12/30 업데이트. GTX1050Ti 4GB에 UEFI 변경 도구는 적합 근거 없음, 시스템 변경 금지. 브라우저 우회 및 안전 우회 자료 도입 제외. VoxCPM 모델 사양·가중치 권리 미검토로 신규 도입 보류. 기타 동일 기능/릴리스 반복 추천하지 않음. 절감 효과 UNMEASURED.

### 기존 프로젝트 연계 (제안)
| 적용 프로젝트 | 기술 원본 URL | 활용 | 판단 | 검증 상태 |
|---|---|---|---|---|
| IL LABS MOTION·AXI | https://github.com/dkaraush/tinyasr | Apache-2.0 변경된 코드와 가중치 기준 한국어 전사·타임스탬프 | T05 기존 비교시험의 권리 재검토 우선; 실측 전 도입 금지 | README·LICENSE 일부·commit·HF 카드 확인; 제품/Windows/권리 전문 NOT_RUN |
| REA_WEB·FFAX | https://github.com/DeadInternetStudios/wet-pixels | 동일 스프라이트에 조명·날씨·피벗 데이터 적용 | 기존 Sprite Forge/렌더러 대조; 알파·GPU 검증 | README·MIT 일부·commit·pre-release·설치문서 확인; 제품/Windows/실행 NOT_RUN |
| 해총·HAE·AXI·MLA·EAI | https://github.com/poteto/brainmaxxing | 기억 정리·철회·출처·원칙 변경 감사 | 기존 기억 비교시험 보강, 훅 설치/실채팅 반출 금지 | README·MIT 일부·commit 확인; release 미확인; 제품/Windows NOT_RUN |
| HAE·IAE_dev·PayPal | https://github.com/A7s-AI/a7s-builder | 승인된 합성 앱 설계의 모듈·결제 상태·로컬 프리뷰 분리 | 문서 비교; 외부 계정·배포·실결제 HOLD | README·MIT 일부·commit·release 확인; 제품/Windows NOT_RUN |
| DBVORA·MLA·EAI | https://github.com/deusyu/translate-book | 문단 정렬·용어집·중단 후 재개 | 자체 문서 합성 비교 설계; WSL·모델 비용 HOLD | README·MIT 일부·commit·release 확인; 제품/Windows NOT_RUN |
| DBVORA·SOVIA·RuleLens | https://github.com/opendatalab/MinerU | 4.5.8 회전 페이지·분할 표·중복 텍스트 수정 회귀 | 합성 문서 비교; 추가 상업 조건 HOLD | README·LICENSE 일부·commit·release 확인; 제품/Windows NOT_RUN |
| HAE·UGREEN·PayPal·DBVORA | https://github.com/n8n-io/n8n | 2.50.22 IME/목록 필터·3.7.8 테스트 경계 회귀 | 문서 비교; 제품 버전 변경/실결제 금지 | 릴리스 확인; README/LICENSE/HEAD·제품/Windows NOT_RUN |
| HAE·LA | https://github.com/thisnick/agent-wechat | 외부 메신저 종속 도구의 유지보수 중단 대응 | 신규 채택 HOLD; 대체 검토, 기존 연동 임의 변경 없음 | README·MIT 일부·commit·릴리스 제거 확인; 제품/Windows NOT_RUN |

KIC·candle_scraper 신규 연계 NO_CHANGE. 나머지 반복 기술은 변경 근거 없는 재추천 생략. [전체 연계 원장](../TECH_PROJECT_LINKAGE.md). 제품 실제 구현/도입·독립 검증 아님.

### 독립 납품 TOP3 (기존 후보 보강)
| 기존 후보 | 원본·조사일 | 고객 | 납품물 | 가격·기간·난이도 추정 | 권리/위험 | 차별화·검증 |
|---|---|---|---|---|---|---|
| 기존 로컬 음성 녹취·자막 보강 | https://github.com/dkaraush/tinyasr · 2026-12-31 | 영상 제작자·강의자 | 권리 보유 오디오 SRT·텍스트·타이밍 오류표 | 5~15만원 / 1~3일 / 중 | 최신 Apache-2.0 확인; 구 GPL판과 구분, HF LICENSE 전문·훈련자료·종속권리 검토 | Whisper 대비 합성/권리 보유 한국어 30건 CER·RTF·RSS·타이밍 |
| 기존 MEDIA-03/게임 자산 연구 보강 | https://github.com/DeadInternetStudios/wet-pixels · 2026-12-31 | 자체 IP 보유 인디 게임팀 | 자체 캐릭터 3종 스프라이트·프레임 메타데이터·조명 비교본 | 6~20만원 / 2~4일 / 중상 | MIT 고지; 샘플·에셋 별도 권리·알파 버전 | 기존 제작 방식과 동일 자산 프레임/피벗·수정 시간·Godot 4.8 검증 |
| 기존 AI-02/문서 구조화 보강 | https://github.com/opendatalab/MinerU · 2026-12-31 | 소형 문서관리팀 | 고객 권리 보유 표/문서의 Markdown·JSON 및 원문 대조표 | 5~15만원 / 1~3일 / 중상 | Apache-2.0 추가 조항, 상용 및 모델 권리 확인 전 판매 HOLD | 회전·분할 표 20개, 누락·중복·페이지 정합성·RAM |

가격은 제안가 추정(기존 정책의 50% 고려), 시장 수요·기간·성능 실측 없음, 신규 SKU 0, 출시 HOLD. 제품 코드·CI·배포·권한·고객 원본·유료 호출·설치 변경 없음. 타 브랜치 쓰기 없음.
