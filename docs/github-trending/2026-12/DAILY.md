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
