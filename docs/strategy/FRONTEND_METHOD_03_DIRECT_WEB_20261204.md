# 프론트엔드 구현 방식 03 — Direct Web Reference Implementation (2026-12-04 KST)

상태: OWNER_APPROVED_METHOD_REGISTRATION / IMPLEMENTATION_PARTIAL / RELEASE HOLD

## 등록 목적 및 기존 방식 보존
2026-12-04 사용자 지시: AX Web Inspector에서 성공적으로 화면을 렌더링한 순수 HTML/CSS/JavaScript 직접 구현 방식을 기존 프론트엔드 방식에 **제3방식(03)** 으로 추가한다. 기존 1·2번 방식의 명칭, 번호, 구현체 및 우선순위는 변경하지 않는다. 확인한 중앙 문서에는 FFAX V3의 scene graph→React/CSS→동일 viewport/DPR Chromium 비교 경로가 있으나 기존 1·2번의 정확한 번호-명칭 매핑은 이번 조회에서 확인되지 않았으므로 임의로 재정의하지 않는다.

## 방식 03 — 직접 웹 UI 구현
- 입력: 사용자 확정 레퍼런스 이미지/레이아웃, 기능 요구사항, 기존 BE 계약, 권리 확인된 자산.
- 구현: 모델이 직접 순수 HTML, CSS Grid/Flexbox, JavaScript, SVG/CSS 그래픽을 작성한다. FFAX/scene graph 생성기 또는 별도 AI 디자인 모델 호출은 필수 아님. React/Electron 등 프레임워크 및 외부 UI 라이브러리 없이 시작 가능.
- 검사: 동일 viewport에서 실제 Chromium/Playwright 렌더링 → 화면 캡처 및 레퍼런스 비교 → 코드 수정 → 메뉴·입력·상태·반응형·접근성·오류 검증. 디자인 이미지를 배경으로 넣는 방식이나 생성 시안 자체를 실제 구현으로 인정하지 않는다.
- 연결: 기존 Python 또는 기타 백엔드와 제한된 로컬 host/IPC/API를 통해 실제 기능·결과를 연결한다. 브라우저 UI 입력을 신뢰하지 않고 서버측/호스트측 권한·범위·데이터 검증을 유지한다. 외부 네트워크, 파일, 임의 명령 접근은 필요한 최소 허용만 별도 검토. 제품별 패키징/런타임/권리·안전 관문 유지.
- 적합한 경우: 디자인 레퍼런스가 확정되어 있고, 소형 로컬 데스크톱 프로그램/대시보드에서 높은 시각 충실도와 경량 UI가 필요한 경우. 복잡한 앱에는 기존 방법이 더 적합할 수 있다. 전체 프로젝트 강제 이전·기존 기술 폐기·일괄 기본값 지정 아님.
- 비용: 신규 외부 UI 라이브러리/유료 API를 필수로 하지 않는 방향. 실행환경·메모리·시간·비용 우위는 실측 전 UNMEASURED. 호스트 기술 선택과 설치/권한/배포 변경은 별도 제품 설계 및 승인.

## 최초 실제 적용 사례
- repo: hibi89/Freelancer, branch: product/ax-web-inspector.
- 기능 SHA: 0af152a2817e942a0041605e1be407228f346814. 기록 HEAD: 618bddb65a1cbae2316d500e80a5978b130f24a4.
- [HTML/CSS/JS 소스](https://github.com/hibi89/Freelancer/blob/0af152a2817e942a0041605e1be407228f346814/src/ax_web_inspector/gui_web/index.html), [브라우저 테스트](https://github.com/hibi89/Freelancer/blob/0af152a2817e942a0041605e1be407228f346814/src/ax_web_inspector/gui_web/test_webui.py).
- 실제 코드 및 기존 기록에 따르면 오프라인 Chromium unittest 1/1 PASS, 1534/1280/900/650/390px 폭 검사, 외부 HTTP(S) 요청 0, JS 오류 0. 메뉴 전환, 패키지 선택, URL 전달, 승인 초기화, 미연결 실행 차단. 로컬 file navigation은 관리자 정책에 막혀 개발자 소유 HTML의 offline set_content 방식으로 시험. 정확한 테스트 기록은 제품 STATUS/HANDOFF 참조.
- 제한: Python host/IPC, 실제 검사·취소·진단 결과/이력·보고서 연결, Windows 패키징 및 독립 UI/UX 감사는 아직 NOT_RUN 또는 미구현. 시각 1:1 정량 일치 미측정. 기존 Tkinter/BE는 보존. 가짜 평균/이력/라이선스 활성/미측정 점수 표시 금지.
- 이 등록은 개발 방법론 추가이며 제품 공식 P1/P2 완성률·SWU/REQ 분모·출시 승인·기존 정책 및 다른 제품 상태를 변경하지 않는다. 공식 UNASSESSED 유지.
