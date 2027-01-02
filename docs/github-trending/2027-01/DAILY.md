# GitHub 일간 조사 — 2027-01

## DAILY-2027-01-01

조사 시작 2027-01-01 10:05 KST 무렵; 개별 원본 조회는 회차 내, 초 단위 미확인. PARTIAL: 공식 Today 11/20, 12~20 미표시. 기본 URL 직접 열람 스냅샷 사용, ?since=daily는 도구에서 3개월 전 색인 표시로 제외. 기준 daily HEAD 70cfc9f02b2d60a67fe3113976eabcf0ac97fb2a. 중앙 HEAD 6bb8a913fcc83791865f1467edb1420ac9332740 및 AGENTS/정본 §0J/§0E/STATUS/HANDOFF 읽기 전용. 전일 일간·정책/BRANCH_README·30개 마스터·69개 원본 누적 인덱스 확인. 주요 제품 기본 README 확인(공개 범위), 실제 작업 브랜치 소스 대조 NOT_RUN; HAE는 필수 통합 구조 보존, n8n/외부 엔진은 비교/어댑터 연구만. 

### 사실 — 공식 Today
출처 https://github.com/trending (언어 전체, 실제 표시 순서, 총 증가 +8048). 공식 페이지의 표시 증가값이지 실측 24시간 차분 아님. README 앞부분 11/11, LICENSE 원문 일부 11/11, 최신 commit API 11/11, latest release API 11/11. 전체 파일 및 종속권리 감사 아님.

|순위|원본|총 스타|Today 표시|기능/사례|README|LICENSE 원문 일부|최신 commit|latest release|
|---:|---|---:|---:|---|---|---|---|---|
| 1 | https://github.com/0x0funky/agent-sprite-forge | 15913 | +1251 | 2D 캐릭터·맵/자체 게임 자산 | 앞부분 확인 | MIT | e751e86cf5dfb49845c9dc6c21ac4e26e4e11c95 | v1.2.2 |
| 2 | https://github.com/mattpocock/skills | 363572 | +1482 | 명세·개발 절차 스킬/검수 체크리스트 | 앞부분 확인 | MIT | 558baad362af1352fb24c7998d758ba15ed8d581 | v1.3.2 |
| 3 | https://github.com/KeygraphHQ/shannon | 55986 | +178 | 웹/API 보안 평가/허가된 방어 연구만 | 앞부분 확인 | AGPL-3.0 | 79b79a9a003682293ec589b60adcb48bcec283e4 | v3.7.1 |
| 4 | https://github.com/opendatalab/MinerU | 90548 | +971 | 문서 구조 추출/표·페이지 근거 | 앞부분 확인 | Apache-2.0+추가 조건 | 60228aa09f6cddd46949b95759aeeb2cb1ea2473 | 4.5.8 |
| 5 | https://github.com/soxoj/maigret | 42901 | +134 | 사용자명 기반 공개 정보 검색/개인정보 위험 검토만 | 앞부분 확인 | MIT | ea04ca2f7a8681cd07c20c1a676d82de29138dbd | v0.6.8 |
| 6 | https://github.com/firecrawl/firecrawl | 227331 | +1192 | 웹 문서 추출/허가된 콘텐츠 구조화 | 앞부분 확인 | AGPL-3.0 | ec940138f15c4e46c958b498e635e1c55eb7bf74 | v2.11.0 |
| 7 | https://github.com/shinyobjectz/raea | 9527 | +430 | 코드 기반 영상·3D/자체 장면 렌더 | 앞부분 확인 | FSL-1.1-ALv2 | b93fc4a0676b26431537b3cb64536d27299cd49a | v0.3.1 |
| 8 | https://github.com/hatchet-dev/hatchet | 8742 | +22 | 지속 실행 작업 큐/DAG·재시도 | 앞부분 확인 | MIT | 9cd8eebfae55a60f83ee1bb47457e34c1e54ec63 | v0.123.4 (engine latest API); Ruby SDK 0.16.0 12/31 |
| 9 | https://github.com/bytedance/deer-flow | 88251 | +403 | 장기 실행 에이전트/작업 위임·근거 검색 | 앞부분 확인 | MIT | ef5af203ad024435dc9c93f85f310abac423a777 | v2.2.0 |
| 10 | https://github.com/physicsdolphin/nv-uefi-unlocker | 7724 | +1777 | GPU 펌웨어 변경 연구/실행 금지 | 앞부분 확인 | GPL-2.0 본문 | e6241d3a514bbac918b07dd8b016b3634b652966 | v2.2.1 |
| 11 | https://github.com/OpenBMB/MiniCPM-o | 28028 | +208 | 음성·시각 멀티모달/로컬 모델 검토 | 앞부분 확인 | Apache-2.0 코드 | 7b03afe0852a3507a8177b5c75f831679dcb195b | 20250527 |
|12~20|미표시/미확인|—|—|—|NOT_RUN|NOT_RUN|NOT_RUN|NOT_RUN|

### 외부 별도 조사
- A https://trending.ddewhurst.com/ : 1/1 00:00 UTC=09:00 KST, stars today 정렬, 11개 +8048. 공식 원자료 공유(독립 증거 제외). 순서: nv-uefi-unlocker 1777, skills 1482, agent-sprite-forge 1251, firecrawl 1192, MinerU 971, raea 430, deer-flow 403, MiniCPM-o 208, shannon 178, maigret 134, hatchet 22. 공식 총 stars와 다른 시점.
- B https://trendrepo.dev/ : 1/1 00:20 UTC=09:20 KST, US Pacific 자정 이후 부분일(12/31 PT), Above pace 정렬. 원천 GH Archive/검색 발견+GitHub star history 별도 수집 https://trendrepo.dev/about. 상단 다수 부적합 후보(권리/안전) 제외. 관심행 #13 reverse-api-engineer 17,290/+927/above+415, #14 bleed 981/+511/+392, #15 raea 9551/+697/+380, #16 unslop-dashboard 312/+310/+309, #17 picgrep 304/+303/+302, #27 LastKV 732/+416/+207. 'all'은 생성 이후 전체. 다른 시각 API 총과 합산 금지.
- C https://zhuikan.com/b/daily : 1/1 날짜 표시, 독립 스냅샷 차분(UTC02/14 수집 설명; 조회 시작이 02 UTC 전이므로 실제 기준시각 미확인). #1 Orca 228160/+2469, #2 Blood 32104/+1906, #3 Soup 11494/+1411, #4 TinyASR 14384/+1272, #5 reverse-api-engineer 17141/+1133. B/C 독립 집계 방식 교차, 표본/기간 차이. TinyASR 기존 라이선스 재추천 중복 생성 없음.
- 추가 8분야 GitHub 공개 검색(created>=2026-12-02 stars>=50 public, 최대 3/분야): AI developer automation 1, coding agent MCP 3, reverse engineering codegraph 0, n8n workflow automation 1, UI visual regression screenshot 0, security testing 3, local LLM inference 3, data automation 3. 검색 결과 생성일/총 stars 미반환, 키워드별 웹 검색도 수행. 후보는 원본 조회+별도 트래커로 선정. 키워드/색인 지연으로 누락 가능; 부적합 결과는 미채택.

### 순위 밖 핵심 기술 (중요도순, 원본 README 웹·라이선스 파일 일부/HEAD API/릴리스 확인 범위)
|원본|생성 KST|API 총 stars|외부 관측(별도)|LICENSE 일부|HEAD|release|검토/최소 시험|
|---|---|---:|---|---|---|---|---|
| https://github.com/sunmodza/picgrep | 2026-12-30 03:36 KST | 314 | TrendRepo #17 total 304 / Today +303 / above +302 (09:20 KST) | MIT | 38396ae40cd739bf7c1fe0b4b8c0b8aeb86bc5be | v0.3.4 (12/31 14:56 KST) | Rust/ONNX CPU·Windows, 로컬 이미지 OCR·레이아웃·중복 필터. 모델팩별 MIT/Apache·AGPL·NC 등 상이; 자동 설치·원격 연결 금지. 합성 이미지 100개, 정답 F1·콜드/웜 시간·RAM·열람 이미지 수. 개발자 v0.2.1 평가 0.953 vs 0.787 F1 및 토큰 3.2배 감소 주장; 독립 실측 아님. 기존 시각검사/프레임 검색 보완. |
| https://github.com/MakazhanAlpamys/Soup | 2026-02-20 20:05 KST | 11501 | Rank Radar #3 total 11494 / daily +1411, 보드 1/1; 정확 스냅샷 시간 미확인 | Apache-2.0 | 6f3a9ead18ecfea58e8436acfefe0df604c6c415 | v0.78.1 (11/25 19:04 KST) | 8B QLoRA 층별 GPU 적재, RTX3050 Laptop 4GB 저자 결과: post-repair peak 2.40GB·208.6tok/s; 이전 3.32GB·119.6은 클럭/패턴 차이로 직접 비교 불가. v0.77+ Python3.11~3.13, Docker 이미지 CUDA12.8; 1050Ti Pascal/Windows/16GB RAM 호환 미확인 HOLD. 작은 모델 동일 데이터·LoRA/평가·peak VRAM/RAM·walltime·망각·누수 비교; 가중치 권리 별도. |
| https://github.com/anomalyco/bleed | 2026-12-29 23:47 KST | 1027 | TrendRepo #14 total 981 / Today +511 / above +392 | MIT | 9d86f3ce30396ef3f8e486a838af587ad820d770 | latest API 404; 12/30 alpha.9 공개, 다른 alpha 태그도 존재 | WebAssembly/WebGPU·WebGL2 대체, 디자인/사진 편집·HTML→레이어·CSS/PNG/SVG export, Windows x64 alpha 미서명; 원격 MCP는 데이터 경유 가능, 로컬 모드만 연구. 3개 자체 화면 import/export·텍스트/레이아웃·수정 시간·네트워크/RAM 검증. 폰트·모델·에셋 권리 별도. |
| https://github.com/yasirnoori/unslop-dashboard | 2026-12-31 16:01 KST | 322 | TrendRepo #16 total 312 / Today +310 / above +309 | MIT | dfdefd48ee9116746b7d3be188c71133bb2d510d | latest API 404 | Claude 스킬, 데이터 유지하면서 대시보드 간격/색/타이포 정리. 기존 Impeccable·UI 기준 비교, 자동 훅 설치 금지. 합성 UI 3개 값·동작 불변/접근성·모바일·사람 평가; 모델 비용과 폰트/아이콘 권리 별도. |
| https://github.com/Zefan-Cai/LastKV | 2026-12-30 13:50 KST | 742 | TrendRepo #27 total 732 / Today +416 / above +207 | MIT | 16481546c8b85acbe2e6f663ad0b69990330e0e4 | latest API 404 | 마지막 층 KV 공유 연구, PyTorch/Python3.10+, LLM/NVS CPU 경로, 영상 CUDA. 8B 가중치와 종속권리 별도; 동일 아키텍처/가중치 통제 어려우면 HOLD. 소형 모델에서 컨텍스트별 RSS/정확도/지연 비교. 현재 PC 직접 실행 미검증. |

우선순위 picgrep(바로 비교시험 설계) → Soup(하드웨어 사전검증 HOLD) → Bleed(브라우저/로컬 편집 구조 비교, 실행 보류). LastKV와 기존 KV 경량화 연구는 아키텍처 차이를 통제한다. 저사양 CPU 우선; GTX1050Ti Pascal은 RTX3050과 다르다. 모든 절감 가능성은 가설.

### 기존 기술의 유의미한 변화
- https://github.com/n8n-io/n8n/releases 12/31 2.50.23 및 stable 3.7.9: 실행 저장 데이터 누락 처리, 2.x 큐 job-finished 오류 크기 제한. 이전 2.50.22/3.7.8 기록 유지. https://github.com/n8n-io/n8n README 웹 확인; LICENSE 원문/최신 HEAD 별도 NOT_RUN; fair-code 상용/호스팅 검증 필요.
- https://github.com/0x0funky/agent-sprite-forge/releases/tag/v1.2.2 (1/1 04:33 KST): Codex 플러그인, Godot/LDtk 레이어 및 GIF 루프 수정. 저자 3015 이미지 동일 주장, 독립 실측 아님.
- https://github.com/shinyobjectz/raea/releases/tag/v0.3.1 (12/31 05:19 KST): 하드웨어 ray tracing, 영상 텍스트 검사, 작은 로컬 ASR. 저자 RTX4070 2.1→0.07초/프레임, GTX1050Ti 적용 불가/미검증; 영어 ASR 오류 증가 5.6→9% 주장, 동일 품질 아님. FSL 경쟁 사용 제약 검토 전 재배포 HOLD.
- https://github.com/hatchet-dev/hatchet/releases 12/31 Ruby SDK 0.16.0 작업 상태 웹훅; durable queue 비교, 최신 API 엔진 태그와 SDK 구분. 외부 인기 자료는 품질 보장 아님.
- 신규 기술의 원문: https://github.com/sunmodza/picgrep ; https://github.com/MakazhanAlpamys/Soup ; https://github.com/anomalyco/bleed ; https://github.com/yasirnoori/unslop-dashboard ; https://github.com/Zefan-Cai/LastKV. 각 원본 README/LICENSE/commits/release와 위 추적기. API metadata (생성/총수)와 tracker 증가를 분리. picgrep v0.2.1 개발자 벤치마크는 현 최신 릴리스의 독립 검증 아님.

### 분석 — 기존 프로젝트 연계 전체
| 적용 프로젝트 | 정확 기술 URL | 구체적 활용 | 판단 | 검증 상태 |
|---|---|---|---|---|
| REA_WEB·FFAX·MOTION·SOVIA/QE | https://github.com/sunmodza/picgrep | 합성 화면·상품 이미지 OCR/배치 검색/중복 및 위치 검수 | 우선 비교; 모델팩 상업권/자동 설치 검토 | README 웹·LICENSE 일부·HEAD·release 확인; 제품/Windows NOT_RUN |
| AXI·MLA·EAI | https://github.com/MakazhanAlpamys/Soup | 층 스트리밍으로 저 VRAM 학습·어댑터 검증 | Pascal/CUDA/Windows 확인 전 HOLD, 소형 모델 연구 | README·LICENSE 일부·HEAD·release 확인; 제품/Windows NOT_RUN |
| REA_WEB·FFAX·IAE_dev | https://github.com/anomalyco/bleed | 편집 가능한 화면 명세·HTML→레이어·출력 비교 | 브라우저/로컬 문서 우선, 미서명/원격 MCP HOLD | README·LICENSE 일부·HEAD·alpha 확인; 제품/Windows NOT_RUN |
| REA_WEB·FFAX·ORBIT | https://github.com/yasirnoori/unslop-dashboard | 기존 대시보드 수치/동작 보존 UI 개선 | 기존 UI 검사 기준에 비교; 자동 스킬 설치 금지 | README·LICENSE 일부·HEAD 확인; release 404; 제품/Windows NOT_RUN |
| AXI·MLA·EAI | https://github.com/Zefan-Cai/LastKV | KV 공유·긴 컨텍스트 메모리 연구 | 가중치·모델 호환 확인 전 HOLD | README·LICENSE 일부·HEAD 확인; release 404; 제품/Windows NOT_RUN |
| HAE·LA·IAE_dev·UGREEN | https://github.com/hatchet-dev/hatchet | 지속 작업 큐·멱등 재시도·상태 이벤트 | 기존 실행부 대체 아님; 합성 큐 20건 비교, 서버 설치/권한 금지 | README·LICENSE 일부·HEAD·release 확인; 제품/Windows NOT_RUN |
| HAE·LA·IAE_dev·MLA·EAI | https://github.com/bytedance/deer-flow | 작업 위임·근거 검색·재개 구조 | 문서 비교; 외부 모델/컨테이너 금지 | README·LICENSE 일부·HEAD·release 확인; 제품/Windows NOT_RUN |
| FFAX·MOTION·REA_WEB | https://github.com/shinyobjectz/raea | v0.3.1 렌더·텍스트 검수 및 저용량 음성인식 | FSL 경쟁 사용 제한 및 RTX 벤치 일반화 금지; GPU/권리 HOLD | README·LICENSE 일부·HEAD·release 확인; 제품/Windows NOT_RUN |
| REA_WEB·FFAX | https://github.com/0x0funky/agent-sprite-forge | v1.2.2 Codex 플러그인·레이어/루프 회귀 | 자체 스프라이트 비교; 설치·유료 생성 금지 | README·LICENSE 일부·HEAD·release 확인; 제품/Windows NOT_RUN |
| HAE·UGREEN·PayPal·DBVORA | https://github.com/n8n-io/n8n | 2.50.23/3.7.9 누락 실행 데이터 및 큐 오류 크기 처리 | 합성 재개/상태 검증; 실결제/DB/배포 변경 금지 | release 및 README 웹 확인; LICENSE/HEAD·제품/Windows NOT_RUN |

KIC·candle_scraper 신규 직접 연계 NO_CHANGE. 개인정보 수집 도구/펌웨어 변경은 도입 후보 제외. [연계 원장](../TECH_PROJECT_LINKAGE.md). 신규 인덱스 URL 10개(기존 URL 대소문자 무시 중복 제거). 

### 제안 — 독립 납품 TOP3
| 기존 후보 보강 | 원본·조사일 | 고객 | 납품물 | 추정 가격·기간·난이도 | 권리/위험 | 차별화·검증 |
|---|---|---|---|---|---|---|
| 기존 WEB-01/이미지 QA 보강 | https://github.com/sunmodza/picgrep · 2027-01-01 | 쇼핑몰·웹 제작사 | 권리 보유 이미지 최대 100개 분류/중복·문구 오류표·근거 PNG | 5~15만원 / 1~3일 / 중 | MIT 코드·모델팩별 권리; 얼굴 식별 제외, 자동 설치/외부 전송 금지 | 동일 데이터 정답 F1, OCR·레이아웃·원본 무변경·Windows |
| 기존 WEB-04 보강 | https://github.com/yasirnoori/unslop-dashboard · 2027-01-01 | 소형 SaaS·운영팀 | 자체 대시보드 화면 3개 수정안·전후 비교·값 보존 체크 | 4~15만원 / 1~3일 / 중 | MIT 고지·폰트/아이콘·스킬/모델 권리 별도 | 기존 UI 품질 기준과 대조, 숫자/동작 불변 및 접근성·모바일 |
| 기존 DEV-04 자동화 보강 | https://github.com/hatchet-dev/hatchet · 2027-01-01 | 소형 업무 자동화팀 | 재시도·실패·중복 방지 설계 및 합성 시험 보고서(엔진 설치/판매 아님) | 8~25만원 / 2~4일 / 중상 | MIT 고지·종속성·호스팅 비용 별도; DB/실서비스 변경 금지 | 중복·재개·취소 포함 20개 시나리오; Windows/권한 검증 |

모든 실행·설치·실기기·고객 자료·유료 호출·상업권 종속물 전수 검토 NOT_RUN. 시간·품질·비용 절감 UNMEASURED. 연구 표본/우선순위·가격은 제안/추정, 출시 HOLD. 기존 기록 보존, 다른 브랜치 및 제품/CI/배포/권한 수정 없음.


## DAILY-2027-01-02

조사 시작 2027-01-02 09:56 KST, 원본 확인은 회차 내(개별 초 단위 미기록). 공식 Today 15/20; 16~20 미표시, PARTIAL. 기본 URL 직접 열람 스냅샷을 채택, 검색 색인/외부 총 스타와 혼합 금지. 기준 일간 HEAD c6278bdca584e6721c76f02db58440b59235e397; 중앙 읽기전용 HEAD bffeacf720870ae57de681e67176f99313b5d73d, AGENTS/정본 §0J·§0E/STATUS/HANDOFF 및 기존 30개 master·69개 초기 원장·이후 기록 확인. HAE·DBVORA·REA_WEB·candle_scraper 기본 README 조회, SOVIA/KIC/PayPal/UGREEN/AXI 개별 조회 미확인; 실제 제품 작업 브랜치 코드 비교 NOT_RUN. HAE 필수 통합 구조 보존.

### 사실 — 공식 Today
출처 https://github.com/trending. 실제 표시 순서; 합계 +6864(표시값, 독립 24시간 차분 아님). README 앞부분 15/15, LICENSE 원문 일부 15/15(react-bits LICENSE.md, GPL 본문만 확인된 항목 포함), 최근 커밋 API 15/15, latest release 태그 14/15; react-bits 미확인. 종속권리/실행 NOT_RUN.

|순위|원본|총 스타|Today 표시|기능/사례|README|LICENSE|최근 commit|latest release|
|---:|---|---:|---:|---|---|---|---|---|
| 1 | https://github.com/physicsdolphin/nv-uefi-unlocker | 9372 | +1568 | GPU 펌웨어 변경 연구; 도입 제외 | 앞부분 확인 | GPL-2.0 본문 | ab026a5e2e06f22f589b29679d7cb2837c2c118e | v2.2.1 |
| 2 | https://github.com/mattpocock/skills | 364683 | +1052 | 개발 절차/명세·검수 | 앞부분 확인 | MIT | 558baad362af1352fb24c7998d758ba15ed8d581 | v1.3.2 |
| 3 | https://github.com/firecrawl/firecrawl | 228246 | +912 | 웹 자료 구조화; 허가된 문서 수집 | 앞부분 확인 | AGPL-3.0 | 0597caabf5f14b254dbda78fa0e089fc93a4ff12 | v2.11.0 |
| 4 | https://github.com/t8y2/motty | 6861 | +160 | 원격 관리 UI; 승인된 운영 상태 비교 | 앞부분 확인 | Apache-2.0 | 1644b5f93654cce3b242f66bb5debbe8ef9181a6 | v0.5.24 |
| 5 | https://github.com/AlexsJones/llmfit | 42436 | +37 | 하드웨어 기반 로컬 LLM 적합성 추정 | 앞부분 확인 | MIT | 5dbaede97bb8f4ac5991fd0047c5608f16c58edb | v1.1.28 |
| 6 | https://github.com/OpenBMB/MiniCPM-o | 28341 | +365 | 음성·시각 멀티모달; 로컬 보조 연구 | 앞부분 확인 | Apache-2.0 코드 | 7b03afe0852a3507a8177b5c75f831679dcb195b | 20250527 |
| 7 | https://github.com/KeygraphHQ/shannon | 56410 | +450 | 허가된 보안 평가 연구; 실제 공격 제외 | 앞부분 확인 | AGPL-3.0 | 79b79a9a003682293ec589b60adcb48bcec283e4 | v3.7.1 |
| 8 | https://github.com/soxoj/maigret | 43669 | +683 | 공개 사용자명 검색; 개인정보 위험으로 도입 제외 | 앞부분 확인 | MIT | ad94c1497f71512aab4bc9d7f8845a38a4a5eff1 | v0.6.8 |
| 9 | https://github.com/google/osv-scanner | 12584 | +160 | 의존성 취약점 조회; 납품 전 읽기전용 감사 | 앞부분 확인 | Apache-2.0 | b480ca7ea5bb4f5fcc155cdb7195fce44191ddb6 | v2.8.1 |
| 10 | https://github.com/LadybirdBrowser/ladybird | 73577 | +168 | 독립 브라우저 엔진; 호환성 연구 | 앞부분 확인 | BSD-2-Clause | c7831c7866f4b79f00de1a4f820e51cdaf4e3c4f | 2026.53.2 |
| 11 | https://github.com/unslothai/unsloth | 86555 | +244 | 로컬 추론·학습; 양자화 모델 비교 | 앞부분 확인 | Apache-2.0 코드 | b415070cec16c93cf491a82f4fbe72d81aeced9d | v0.1.945-beta |
| 12 | https://github.com/huggingface/speech-to-speech | 14700 | +225 | 로컬 음성 에이전트; 모듈 교체형 파이프라인 | 앞부분 확인 | Apache-2.0 코드 | b36689b4ca0001ddd77228e2247d77a47800eed3 | v1.1.0 |
| 13 | https://github.com/hatchet-dev/hatchet | 9103 | +313 | 작업 큐·복구; 기존 1/1 후보 | 앞부분 확인 | MIT | 68e5b9e4d087c11985bddfa13291988cc96a3962 | v0.123.4 |
| 14 | https://github.com/NVIDIA/SkillEvaluator | 5791 | +153 | 스킬 정적·호환성·실행 평가 | 앞부분 확인 | Apache-2.0 | 77cade3eddc9850db4a7e93a3e58265c10153c95 | v1.5.0 |
| 15 | https://github.com/DavidHDev/react-bits | 56601 | +374 | React 애니메이션·UI 구성 | 앞부분 확인 | MIT+Commons Clause (LICENSE.md) | 4c1952cc331503abf366deb89df63eaca81f74d3 | latest 미확인 |

### 외부 집계 — 공식과 분리
A https://trending.ddewhurst.com/ 1/2 00:00 UTC=09:00 KST, Today 증가 정렬 15개 +6864; 순서 nv-uefi-unlocker/skills/firecrawl/maigret/shannon/react-bits/MiniCPM-o/hatchet/unsloth/speech-to-speech/ladybird/motty/osv-scanner/SkillEvaluator/llmfit. 공식 원자료 사용으로 독립 출처 제외.
B https://trendrepo.dev/ 1/2 00:20 UTC=09:20 KST, 미국 태평양 자정 이후 부분일 Today, Above pace 정렬. #1 verge +1716/1749; #2 odysseus +1372/98639; #3 computer +797/10977; #6 brainmaxxing +1348/3769; #7 toysRust +770/1025; #9 unslop-dashboard +733/1107; #11 craft-anything +622/58536; #13 SkyCUA +667/1017; #25 Weave-Office +310/568; #26 bombadil +336/4945; #27 motty +360/6896. 외부 이름만 나온 verge/computer 원본 미확인, 추천 제외.
C https://zhuikan.com/b/daily 1/2 표시, UTC 02/14 스냅샷 차분(정확 사용 표본시각 미확인; 조회보다 늦은 시각 가정 금지). #1 blood +1836/35262; #2 odysseus +1605/98409; #3 hindsightai/hindsight 및 #4 vectorize-io/hindsight 각 +1598/79009(동일 수치, 중복 가능성, 합산 금지); #5 orca +1577/229737; #6 moss +1508/7889; #7 reverse-api-engineer +1086/18227. B/C 독립 수집 방식 표시 확인; 원천 수치 서로 합산 금지. B와 C의 odysseus 상승 방향 공통.

### 추가 발굴 — 8개 분야 및 원본 확인
GitHub 공개 검색 created:>=2026-12-03 stars:>=50, 각 최대 3개: AI developer automation 1, coding agent MCP 3, reverse engineering codegraph 0, n8n workflow 1, UI visual regression 0, security testing 3, local LLM 3, data automation 3. 검색 반환에 정확 생성일/스타수 누락; 검색 결과만으로 급성장 확정하지 않음. 웹 8개 키워드 별도 질의(개발 자동화, 코딩/MCP, 재구현/코드그래프, n8n, UI, 테스트/보안, 로컬 LLM, 데이터 자동화), 일부 분야 검색 응답 유효 후보 미확보; 외부 보드 및 직접 원본 검색 보완. 제한 키워드/표본/색인 지연으로 전수 아님. 기존 Craft Anything/brainmaxxing/unslop-dashboard는 새 릴리스 근거 미확보, 반복 신규 등록 안 함.

|원본|생성 KST|API 총 스타|외부 관측(위 출처)|LICENSE 일부|HEAD|latest|분석·조건·최소 시험|
|---|---|---:|---|---|---|---|---|
| https://github.com/antithesishq/bombadil | 2025-12-17 23:47 | 4955 | TrendRepo #26 총4945 / +336 / above +292 | MIT (LICENCE) | 7e3056c32f31b85a186230ad52d779778df79b29 | v0.9.0 (2026-12-18 KST) | 웹·터미널 UI 속성기반 시험; npm/Chrome, Linux/macOS 바이너리만 확인, Windows 미확인. 동일 20개 합성 상태 시나리오에서 오류 검출·재현 및 소요시간 비교. Windows 경로 확보 전 원리 비교/HOLD. https://antithesishq.github.io/bombadil/browser/2.1-installation.html |
| https://github.com/Jamailar/Weave-Office | 2026-11-01 09:25 | 577 | TrendRepo #25 총568 / +310 / above +306 | MIT | f6fc3fbf090c726e6f255c654db6725d16f689d4 | v0.1.3 (2026-12-30 KST) | DOCX/XLSX/PPTX/PDF 및 CLI 편집; Rust 1.95·Python, 복잡 문서/IME 미성숙 명시. 문서 12개 왕복 저장 시 값·수식·레이아웃 비교. Windows 경로/폰트/원본 보존 확인 전 HOLD. |
| https://github.com/hindsightai/hindsight | 2025-10-30 20:49 | 79026 | Rank Radar #3 총79009 / +1598; #4 vectorize-io 동일 수치, 중복 가능성으로 합산 제외(동일 ID 재조회 실패) | MIT | 14fb5c5b0eb5cb9adf256fa2766f7d4327af6dac | v1.4.1 (2026-12-22 KST) | 시간·개체·의미 기억, PostgreSQL/pgvector, Docker 권장 및 pip API/로컬 모델 경로. 수정·철회·충돌 포함 합성 30개 기억의 최신 사실·삭제 반영·토큰 비교. 현 PC 네이티브 실행·구조화 출력 미검증, HOLD. https://github.com/hindsightai/hindsight/blob/main/hindsight-api/README.md |
| https://github.com/Accio-org/SkyCUA | 2026-12-31 00:14 | 1059 | TrendRepo #13 총1017 / +667 / above +442 | Apache-2.0 코드 | 41490cd327296e3fdfae4b166487cea679f2cfa6 | latest 미확인; 12/31 모델/코드 공개 README | 빠른 행동·느린 계획 경로 분리 및 시각 특징 재사용. Linux CUDA/vLLM, Python 3.12; 27B/9B, 4GB GPU 직접 부적합(추정). 저자 27B OSWorld 57.62→65.62%, 307.1→75.9초; WebGames 정확도 63.64→54.55%. 독립 실측 아님. 모의 화면 20개에서 승인 누락·정답·지연 비교, 원리 연구만. |
| https://github.com/iagoesteevezz/toysRust | 2026-12-27 22:01 | 1052 | TrendRepo #7 총1025 / +770 / above +607 | MIT | 43165b2724c7b78c062f93229618772e5c957dab | v0.8.1 (2027-01-02 04:16 KST) | Rust Windows 유틸리티 통합; 저자 RAM 3.6MB vs 255MB (15개 활성), 독립 미검증. 자체 합성 설정·읽기전용 자원 측정, 전역 키/권한 변경·미검증 실행물 설치 금지. |
| https://github.com/odysseus-dev/odysseus | 2026-05-31 23:05 | 98683 | TrendRepo #2 총98639 / +1372 / above +1050; Rank Radar #2 총98409 / +1605 | AGPL-3.0 | a3b3e3dea461134b3be9350862916d4217c3330b | v1.0.9 (2027-01-02 09:36 KST) | 자가호스팅 AI 작업공간; Docker 필요, 현재 환경 직접 도입 HOLD. 채팅·파일 로컬 보존 UX 문서 비교만. AGPL 네트워크 제공 의무 검토. |

위 6개 README·LICENSE 일부·HEAD 확인, latest 5/6 태그 확인. 전체 요구사항/모델권리/실행 미검증. SkyCUA·toysRust 30일 이내 생성 API 확인. 순위 밖 우선순위 Bombadil → Weave Office → Hindsight(모두 직접 실행 조건부), 실제 도입/절감 UNMEASURED. 전체 우선순위 llmfit → OSV-Scanner → Bombadil. llmfit Windows x64 및 v1.1.28 CUDA 호환 하한 수정 문서(https://github.com/AlexsJones/llmfit/releases), 10개 모델 적합 예측 vs 승인된 기존 로컬 실측; 자동 업로드 금지. OSV Windows 및 로컬 DB 오프라인(https://google.github.io/osv-scanner/usage/offline-mode/), 20개 합성 lockfile 정답·오탐·DB 시각·무전송; offline 모드는 call analysis 비활성. SkillEvaluator 1.5.0 Python>=3.12, Tier1 정적·HarnessCheck, 기존 정책/독립감사 대체 금지. Speech-to-speech 기본 NVIDIA 24GB 안내, CPU 느린 응답(https://github.com/huggingface/speech-to-speech); 소형 모델 조합 별도 검증 전 도입 보류. React Bits LICENSE.md 원문: 앱/웹/제품 내 상용 사용 허용 조건, 구성요소 자체/포트/번들 판매 금지, 도구·소리·독립 export 상품 및 유사 hosted 도구 제한. n8n 2.50.24 1/1 유지보수, 3.8.6 1/1 pre-release 브라우저 보고서 길이 관련 누락 개선; stable 3.7.9 (https://github.com/n8n-io/n8n/releases); 해당 기능 본체 재검증 NOT_RUN. 기존 1/1 Hatchet/12/31 TinyASR 변화는 반복 신규 추천 제외.

### 분석 — 기존 제품 연계
|적용 프로젝트|기술 원본 URL|활용 기능|판단|검증 상태|
|---|---|---|---|---|
| AXI·MLA·EAI·SMAX | https://github.com/AlexsJones/llmfit | 하드웨어/양자화 적합성 사전판정; 기존 T11 장비별 모델 선정 보강 | 우선 비교; 다운로드·공유 금지 | README·LICENSE 일부·HEAD 확인; 제품 원본/Windows NOT_RUN |
| SOVIA·해총·HAE·DBVORA·PayPal·UGREEN·candle_scraper | https://github.com/google/osv-scanner | 고정 공개 취약점 DB로 의존성·버전 근거 감사, 실제 DB/결제/수집 변경 없음 | 우선 비교; 로컬 lockfile만, 고객 자료 외부전송 금지 | README·LICENSE 일부·HEAD 확인; 제품 원본/Windows NOT_RUN |
| 해총·HAE·IAE_dev·SOVIA | https://github.com/NVIDIA/SkillEvaluator | v1.5.0 스킬·플러그인 호환성/정적 검사, 기존 평가 기준 보강 | Tier1 비교; Python 3.12+ 별도 검토, CI/유료 호출 금지 | README·LICENSE 일부·HEAD 확인; 제품 원본/Windows NOT_RUN |
| REA_WEB·FFAX·SOVIA/QE·PayPal | https://github.com/antithesishq/bombadil | 상태전이 불변조건·UI 오류 재현; 합성 승인/중복 경로 | Windows 미확인, 원리 비교/HOLD | README·LICENSE 일부·HEAD 확인; 제품 원본/Windows NOT_RUN |
| HAE·LA·DBVORA·FFAX | https://github.com/Jamailar/Weave-Office | 문서·표·슬라이드 CLI 편집, 원본 무손실 계약 비교 | 복잡 문서/수식/Windows 미검증 HOLD | README·LICENSE 일부·HEAD 확인; 제품 원본/Windows NOT_RUN |
| AXI·MLA·EAI·해총 | https://github.com/hindsightai/hindsight | 시간·개체·의미 기억 및 철회/정정 비교; 기존 T12 보강 | Docker/DB/LLM 조건 HOLD | README·LICENSE 일부·HEAD 확인; 제품 원본/Windows NOT_RUN |
| HAE·LA·AXI·IAE_dev | https://github.com/Accio-org/SkyCUA | 빠른 판단과 느린 계획 분리, GUI 승인·중단 안전성 | 고사양/Linux HOLD; 원리 비교 | README·LICENSE 일부·HEAD 확인; 제품 원본/Windows NOT_RUN |
| HAE·UGREEN·IAE_dev | https://github.com/iagoesteevezz/toysRust | Windows 유틸리티의 단일 프로세스 자원 절약 구조 | 구조 연구; 전역 설정/실행 금지 | README·LICENSE 일부·HEAD 확인; 제품 원본/Windows NOT_RUN |
| AXI·MOTION·MLA·EAI | https://github.com/huggingface/speech-to-speech | VAD→ASR→LLM→TTS 단계 교체 및 지연 측정, 기존 T05/T08 보강 | 기본 NVIDIA 24GB 안내; CPU/소형 모델 별도 검토 HOLD | README·LICENSE 일부·HEAD 확인; 제품 원본/Windows NOT_RUN |
| HAE·LA·MLA·EAI | https://github.com/odysseus-dev/odysseus | 로컬 파일·채팅 UX, 모델 선택 경계 비교 | Docker·AGPL HOLD | README·LICENSE 일부·HEAD 확인; 제품 원본/Windows NOT_RUN |
| REA_WEB·FFAX·ORBIT | https://github.com/DavidHDev/react-bits | 자체 완성 UI 내 모션 구성과 접근성 검수 | Commons Clause: 컴포넌트/템플릿/도구 재판매 금지, 통합 제품만 조건부 | README·LICENSE 일부·HEAD 확인; 제품 원본/Windows NOT_RUN |
| HAE·LA·UGREEN | https://github.com/t8y2/motty | 승인된 운영 연결 상태 UI·권한 최소화 설계 참고 | 원격 접속·자격증명·설치 금지, 문서 연구 | README·LICENSE 일부·HEAD 확인; 제품 원본/Windows NOT_RUN |
| AXI·MLA·EAI | https://github.com/unslothai/unsloth | 양자화/로컬 학습 호환성 연구 | GTX1050Ti 지원 미확인, beta·가중치 권리 HOLD | README·LICENSE 일부·HEAD 확인; 제품 원본/Windows NOT_RUN |
| HAE·UGREEN·PayPal·DBVORA | https://github.com/n8n-io/n8n | 2.50.24 유지보수판과 3.8.6 프리릴리스 보고 누락 수정의 버전별 회귀 | n8n 기존 실행 엔진 대체 금지; 실제 실행/DB/결제 금지 | 릴리스 페이지 확인; README/LICENSE/HEAD 이번 NOT_RUN; 제품/Windows NOT_RUN |

KIC 신규 직접 연계 NO_CHANGE. [전체 연계 원장](../TECH_PROJECT_LINKAGE.md). 펌웨어 변경/개인정보 검색 기술 도입 제외. 제품 대체/승인 아님.

### 제안 — 독립 외주 TOP3
|기존 후보|원본·조사일|고객|납품물|가격·기간·난이도 추정|권리/위험|차별화·필수 검증|
|---|---|---|---|---|---|---|
| DEV-01 기존 코드·보안 감사 보강 | https://github.com/google/osv-scanner · 2027-01-02 | 소형 개발팀·SaaS | 오프라인 의존성 목록·취약 버전 근거·우선순위 보고서 | 5~15만원 / 1~2일 / 중 | Apache-2.0 고지/NOTICE·OSV 데이터 권리 및 최신성; 고객 소스 미전송 | 합성 npm/pip lockfile 20개, 정답·미탐·오탐·DB 일자·네트워크 무전송 검증; 실제 악용 가능성 단정 금지 |
| 기존 로컬 모델 적합성/AI 환경 진단 보강 | https://github.com/AlexsJones/llmfit · 2027-01-02 | 개인 개발자·소형 AX팀 | 장비 사양별 모델·양자화 추천표와 RAM/VRAM·호환성 위험 보고 | 5~15만원 / 1~2일 / 중 | MIT 고지·개별 모델 라이선스/런타임 별도; 자동 다운로드·벤치 공유 금지 | 동일 사양 10개 후보 예측 vs 기존 승인된 로컬 실측; 잘못된 적합 판정 및 실패 원인 표시 |
| WEB-01/DEV-06 기존 UI 회귀검수 보강 | https://github.com/antithesishq/bombadil · 2027-01-02 | 웹 제작사·SaaS | 자체/허가된 화면 상태전이 20개 검수 명세·재현 근거 보고서 | 6~18만원 / 2~3일 / 중상 | MIT 고지·브라우저/종속물 권리; Windows 지원 미확인; 판매 HOLD | 기존 고정 스크립트 vs 속성기반, 오류 검출·최소 재현·오탐·소요시간 비교; 원본 수정 없음 |

세 후보 기존 구매목적 보강; 신규 SKU 0, 가격/표본/우선순위는 제안. 실제 설치·실기기·고객 자료·유료 API·상업권 종속물 전수 검토 NOT_RUN. 속도·품질·비용 UNMEASURED. 기존 기록 보존, 코드/배포/권한/CI 변경 없음.

신규 고유 URL 13개(기존 URL 대소문자 무시 중복 제거), [조사 색인](../RESEARCH_HISTORY_INDEX.md).
