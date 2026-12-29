# 해커톤 설계 인계 규격 · 초안 0.1

[중장기 전략](STRATEGY_2027_2031.md) · 해총 · 2026-12-29 KST

**목적**　웹에서 만든 아이디어를 한 번 넘긴 뒤 정해진 작업은 로컬이 계속한다. 나중에는 같은 규격을 로컬 설계기가 작성한다. 첫 생산자는 ChatGPT Plus, 두 번째는 사람이 채운 양식, 세 번째는 로컬 모델 또는 규칙 설계기다. 각 생산자의 승격 기준은 같다.

아래는 **구현할 규격**이다. 현재 해총 lab.py가 직접 읽는 형식은 [hae.practice.v1](https://github.com/hibi89/hackathon-command-center-2026/blob/d7db157d9daf28d8d4b6544f5adb9c0d96855df9/hae/A17.json)이다. 이 문서의 JSON을 lab.py에 넣지 않는다.

## 플러스에 한 번 전달할 요청문

> 대회 공식 규정과 내가 고른 문제를 바탕으로 아래 JSON 구조를 유지한 설계 후보 1건을 만들어 줘. 누가 어떤 결정을 내리는지, 가장 작은 실제 시연, 정상·실패·복구·권한 시험, 시연을 반박할 조건, 사용 가능한 부품과 없는 부품을 나눠 줘. 규정 원문, 시행 시각, 마감과 시간대, 사전 제작물·AI·필수 서비스·공개·라이선스·제출물 조건이 불명확하면 null 또는 UNKNOWN을 유지해. 외부 호출, 계정 권한, 예산 확대, 임의 명령은 넣지 마. 공개 가능한 합성 입력만 쓰고 실제 비공개 시험 정답은 포함하지 마. 알려진 부품이 없으면 새로 구현할 최소 인터페이스와 별도 시험만 적어 줘. 이 파일은 실행 허가가 없어. 결과는 UTF-8 JSON으로만 줘.

사용자가 입력할 것 · 대회 원문, 해결할 문제 한 문장, 사용 가능한 부품 목록, 금지할 행동, 완료 시각. LLM이 규칙을 요약하더라도 공식 원문과 사람이 확인한 근거가 우선한다.

## 예시 · 해커톤 참가 전 내부 합성 연습

```json
{
  "schema": "hae.brief.v0.1",
  "id": "order-change-demo",
  "revision": 1,
  "origin": "internal_example",
  "objective": "같은 금액이라도 승인받지 않은 주문 변경을 출고 후보에서 제외한다.",
  "user": "주문 검토 담당자",
  "contest": {
    "source": null, "checked_utc": null, "deadline_utc": null,
    "start_utc": null, "timezone": null, "prior_work": "UNKNOWN",
    "ai_policy": "UNKNOWN", "required_services": null,
    "license": "UNKNOWN", "public_release": "UNKNOWN", "deliverables": null
  },
  "limits": {
    "additional_spend": 0, "paid_api_calls": 0, "external_writes": false,
    "max_repair_attempts": 2, "max_parallel_tasks": 1,
    "max_elapsed_minutes": 30, "max_local_model_calls": 0
  },
  "input": {"class": "public_synthetic", "fixture": "A17-r1"},
  "steps": [
    {"id": "T1", "uses": "order.practice.v1", "after": []},
    {"id": "T2", "uses": "report.practice.v1", "after": ["T1"]},
    {"id": "T3", "uses": "bundle.preview.v1", "after": ["T2"]}
  ],
  "new_components": ["bundle.preview.v1"],
  "acceptance": [
    {"id": "A1", "given": "승인한 최신 판본", "expect": "검토 후보"},
    {"id": "A2", "given": "다른 주문의 같은 상품과 승인", "expect": "보류"},
    {"id": "A3", "given": "3행 처리 후 재시작", "expect": "총 8개 고유 결과"},
    {"id": "A4", "given": "승인 철회", "expect": "재실행 중지"}
  ],
  "demo": ["정상 사례 C", "같은 상품의 이전 승인 E", "보류 원인", "원장 복구"],
  "artifacts": ["offline_preview", "test_report", "source_manifest", "draft_zip"],
  "missing": ["contest_evidence", "independent_review", "packaging_adapter"]
}
```

T1·T2는 기존 합성 계산과 보고서 내보내기를 가리키는 **제안 이름**이다. 지금은 같은 실행기에 들어 있다. T3와 이름을 코드에 연결할 등록부가 아직 없다. 새 대회에 위 부품을 그대로 사용해도 된다는 의미는 없다.

## 로컬이 받을 때의 순서

1. **분류** · 내부 연습과 대회 과제를 분리한다. 대회 작업은 필수 근거와 개막·사전 제작·AI 사용 조건 확인 전 보류한다. 규정에서 허용하는 문서 조사만 남긴다. 필수 외부 API가 없으면 데모용 모사와 대회 요건 충족을 구분한다.
2. **검사** · 중복 키·필수값 누락·알 수 없는 형식·순환·숨은 외부 호출·범위 밖 경로를 거절한다. 설계 파일 속 임의 명령을 실행하지 않는다. 이 예시의 횟수와 시간은 내부 연습 상한 제안이다.
3. **해결** · 로컬 등록부가 부품 ID를 고정 소스, 입출력, 의존성, 권리, 테스트, 이전 유효판에 연결한다. 알 수 없는 부품은 MISSING으로 남긴다. 해당 부품을 요구하지 않는 선행 작업만 진행한다.
4. **실행** · 사람이 허용한 합성 사본에서만 판본·입력 지문·단계별 영수증을 기록한다. 상위 입력이 달라지면 영향받는 하위 결과만 무효화한다. 장애를 재시도하기 전 시간·비용·철회를 재확인한다.
5. **수정** · 오탈자, 파일 위치, 허용한 변환 오류처럼 고정된 복구법부터 쓴다. 새 코드는 별도 검토 후보로 저장한다. 시험 기준·정답·권한·과금 설정을 바꾸는 패치는 거절한다. 같은 실패가 반복되면 격리하고 웹에 다시 물을 문제를 한 장으로 모은다.
6. **마감** · 원본 SHA·입력 판본·시험 증거·실패·미실시·배포 여부가 포함된 결과표를 생성한다. 누락된 필수 항목이 있으면 미완성 표식을 붙인다. 공개와 제출은 각각 별도 승인한다.

## 필요한 출력

| 파일 | 최소 내용 |
|---|---|
| plan.json | 실행 순서, 필요한 부품, 누락, 대체 가능성, 상한 |
| run.jsonl | 단계·시도·입력·결과·소요시간·종료 사유·재개점 |
| review.html | 정상과 반례 비교, 원본 위치, 미통과 항목, 다음 판단 |
| demo.md | 문제·한 조건 변경·복구·제약·실제 장면과 근거 |
| package.zip | 허용한 소스·실행 안내·자료와 권리 목록·검증 기록. 비밀과 원본 사용자 데이터 제외 |

### 설계기가 스스로 해야 할 첫 시험

같은 공모 요강의 서로 다른 판본 두 개를 준다. 한쪽만 기존 코드 재사용을 허용한다. 목표와 부품이 같아도 두 쪽의 실행 계획과 보류 사유가 달라야 한다. 작업을 더 많이 만든 후보보다 금지된 작업을 정확히 멈추고 허용 범위에서 완성한 후보를 우선한다.
