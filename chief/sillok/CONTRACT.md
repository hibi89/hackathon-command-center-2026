# 기록 규격과 AXI 인계 · v1

[처음 사용하기](README.md) · [사건 규칙](annals.py) · [명령과 저장](sillok.py) · [합성 검증](test_sillok.py)

## 1. 사건과 시간

같은 판단을 `case`로 묶고, 개별 사실은 고유한 `id`로 구분한다. 모든 사건에는 `kind`, `at`(날짜 또는 시간대가 있는 시각), `actor`(역할 ID), `proof`(공개 판본과 경로 또는 로컬 증거 번호)가 필요하다. 실제 시각을 모르면 날짜만 쓴다. 저장 순서는 `seq`다. 변경된 사실은 새 ID로 남긴다. 원문을 다시 쓰지 않는다.

- 문자열은 한 줄로 최대 1,500자다. 식별자는 영문 소문자로 시작하고 숫자, 점, 밑줄, 하이픈을 포함해 최대 80자다. 실명 대신 역할을 쓴다.
- 비용 세 항목은 관측한 0과 모르는 값 `null`을 구분한다. 상위 통계는 합계와 미관측 수를 같이 보여 준다. 같은 작업의 비용을 다른 트랙에서 다시 세지 않는다.
- `proof`는 근거를 찾는 단서다. 증거의 진실성이나 사람의 신원은 이 프로그램이 인증하지 않는다. 의심스러운 문자열 일부를 거부하지만 자동 익명화를 보장하지 않는다.
- 기록마다 형식 번호, 일련번호, 직전 기록 지문, 사건 본문을 정렬된 UTF-8 JSON으로 직렬화해 SHA-256 지문을 만든다. 로컬 SQLite는 쓰기 트랜잭션으로 중복을 확인하고 저장한다. v1은 매번 전체를 대조하므로 장기 대용량 성능은 미측정이다.

| 종류 | 추가 필드와 의미 |
|---|---|
| decision | [입력 예시](example-decision.json)의 모든 필드. `track`은 personal, business, workplace, shared. `visibility`는 local, synthetic, public. `family`는 같은 문제의 여러 판본에 공통 |
| start / finish | 시작은 summary, 종료는 start_id와 exit. returned, error, interrupted를 구별. 중단 후 실제 상태를 확인한 경우에만 interrupted로 수동 종결 |
| action | [행동 예시](example-action.json)처럼 summary와 artifacts. 문서 근거가 없으면 빈 객체. 연결한 파일의 지문은 줄바꿈을 LF로 통일한 바이트 기준 |
| outcome | status는 pass, fail, stopped, unknown 중 하나. observation에 실제 확인과 한계를 쓴다. calls, minutes, cost_krw는 0 이상 정수 또는 null |
| review | verdict는 confirm, reject, uncertain. finding과 별도 proof 필요. 원 결정자·담당자·결과 기록자·창립자는 해당 독립 검토를 맡지 않는다 |
| grant | 창립자의 정제본, 용도와 근거. 아래 절차만 사용 |
| challenge / withdraw | reason에 반례나 철회 근거를 쓴다. 과거 판정은 보존하고 재사용을 정지한다. 새 판단은 같은 family와 visibility에 새 case를 쓰고 replaces에 이전 case를 넣는다 |
| noticed | 로컬 점검기가 자동 생성하는 변경 지문. 근거가 연결된 실행 실적으로 집계하지 않는다 |

### 참여형 기록과 총괄 검수

`team-log`는 로컬 관찰 전용이다. `work`에는 저장소와 커밋 판본, 관측 시점, 본인이 표시한 역할·주제·유형·근거 분류가 있다. `cursor`에는 출처별 최종 확인 판본이 있다. 둘 다 지시·실적·학습·승인으로 승격하지 않는다. 기존 시점의 실록은 그대로 읽는다.

결정자·책임자·결과 보고자 중 해총이 있는 사건은 [RUM 전용 절차](TEAM.md)를 따른다. 본부에서 새 검수 판정을 직접 입력하지 않는다. 예전 판정은 보존하되 사건과 일치하는 RUM 근거가 없으면 새 활용에서 제외한다. 외부 변경을 가져온 뒤에는 장부 지문이 달라지므로 기존 내보내기를 다시 확인한다.

## 2. 판단에서 지시까지

해총이 대안과 근거를 대조하고 `gates`의 세 항목을 직접 판정한다. 위임이 없으면 창립자 결정, 충돌이 있으면 조정, 근거가 부족하면 근거 보완 순으로 돌린다. 모두 해소된 경우에만 `issue`를 허용한다. 잘못 입력한 발행 요청은 거부되므로 미결 사유를 담은 `hold`로 기록한다. `advice`는 의견만 남긴다. 보류를 풀 때는 기존 결정을 철회하고 새 사건으로 잇는다. 이 세 항목은 실제 권한을 만들어 내지 않는다.

다른 프로그램에서 이미 허용된 로컬 작업을 연결할 때는 저장소 루트를 기준으로 다음처럼 쓴다. 로컬 장부를 먼저 초기화한다.

```python
from chief.sillok.sillok import record, tracked_action

def handle(home, decision, compare_copy):
    saved = record(home, decision)
    if "directive" not in saved:
        return saved
    with tracked_action(home, case=decision["case"], actor=decision["owner"],
                        action_id="copy-check-001", proof="fixture-v1",
                        summary="사전에 고른 합성 사본 비교"):
        return compare_copy()
```

작업 ID는 실제 시도마다 새로 부여한다. 앱이 미리 정한 함수를 호출한다. 기록에 들어 있는 문장을 명령으로 실행하지 않는다. 작업 시작을 기록하지 못하면 함수에 진입하지 않는다. 종료는 반환 또는 오류만 남긴다. 성공 여부와 근거는 별도 `outcome`으로 기록한다. 강제 종료, 디스크 오류, 응답 유실 시 타임라인과 실제 결과부터 대조한다. 외부 작업과 로컬 저장을 하나로 묶을 수 없으므로 실제 효과가 정확히 한 번만 생긴다고 보장하지 않는다.

## 3. 공개판 마감

1. 최신 `hae-chief`와 [본부 규칙](../../AGENTS.md)을 확인한다. 공용 자료는 사건별 공개 요약만 별도로 작성한다. 사적 자료는 공개 불가다. 실제 로컬 DB·백업·정제본은 절대 커밋하지 않는다.
2. `python -X utf8 chief/sillok/sillok.py public`이 출력한 `tip`과 `unlinked`를 확인한다. 파일을 바꾸었다면 담당한 행동의 `artifacts`에 해당 경로와 지문만 넣는다. 삭제는 `deleted`로 표시한다.
3. 공개 사건만 한 줄에 하나씩 별도 파일로 작성한다. `stage-public`은 명시적으로 공개 범위를 확인한 사건으로 로컬 후보만 만든다. 사적 DB는 읽지 않는다.
4. 후보의 이전 행이 원본과 같고 새 내용이 공개 가능한지 검토한다. 승인된 범위에서만 후보로 `chief/sillok/public.jsonl`을 갱신한다. `python -X utf8 chief/queue_check.py`와 자체 시험 후 원문과 한 커밋으로 반영하고 다시 읽는다. 원격 불가 시 미반영과 재개 위치를 알린다.
5. 본부 실록은 다른 시점의 결과를 미리 쓰지 않는다. 커밋 자체가 결과 근거인 경우 해당 SHA를 확인한 뒤 후속 사건으로 연결한다. 파일 이름 대조만으로 해총의 판단이나 실제 승인을 추정하지 않는다.

```powershell
python -X utf8 chief/sillok/sillok.py stage-public $publicEvents --tip $publicTip --public-reviewed
```

## 4. 배우게 할 자료는 어떻게 고르나

**보존 → 독립 검토 → 창립자가 읽고 고른 정제본 → 지정 용도 한 곳**으로 제한한다. 공개 실록은 학습 입력으로 직접 쓰지 않는다. 현재 기록을 가져오는 것만으로 학습 허용 건수가 늘지 않는다.

1. `local` 사건은 내보내지 않는다. 사적 사례에서 연구 질문을 얻었다면 원문이나 개인 정보를 옮기지 않고, 권리가 확인된 별개의 합성 사례를 만들고 새로 검증한다. 개인이 정한 선호도 같은 절차로 범위와 예외를 기록한다. 추정한 성향을 개인의 승인으로 간주하지 않는다.
2. 실제 결과와 독립 확인 뒤 창립자가 허용한 입력·조건·바람직한 대응만 별도로 작성한다. 검토자가 결정과 구현에 관여했다면 독립 판정은 미실시다. 역할 문자열만 바꿔 우회하지 않는다. 진짜 권한과 증거는 사람이 대조한다.
3. 아래는 **형식 설명용**이다. 검토되지 않은 예제 승인을 자동으로 만들지 않는다. 창립자의 동의가 없으면 `grant`를 호출하지 않는다. `checked_tip`은 `verify`에서 직접 확인한 현재 64자리 지문이다.

```json
{
  "kind": "grant", "id": "approved-example", "case": "reviewed-example",
  "actor": "owner", "at": "2026-12-29", "proof": "owner-record-reference",
  "checked_tip": "<현재 지문>", "use": "memory",
  "prompt": "같은 품번의 주문이 개정됐다. 기존 승인으로 진행할까?",
  "conditions": "합성 주문에서 승인 대상 판본이 다를 때",
  "target": "변경분을 보류하고 새 판본에 맞는 승인 근거를 확인한다."
}
```

```powershell
python -X utf8 chief/sillok/sillok.py grant $reviewedFile --owner-confirmed
python -X utf8 chief/sillok/sillok.py find 판본
python -X utf8 chief/sillok/sillok.py export memory
python -X utf8 chief/sillok/sillok.py check-export memory $snapshotName
```

| 용도 | 내보내는 자료 | 금지할 사용 |
|---|---|---|
| memory | 성공·확인된 사례. 입력과 조건의 문자열 검색으로 최대 5건 조회 | 과거 승인을 재사용하거나 조회만으로 실행 |
| train | 성공·확인된 사례의 정제한 입력, 조건, 대응 | 지시 원문을 그대로 모방하거나 자기 답변을 자동 정답 처리 |
| eval | 성공·실패가 확인된 사례와 창립자가 정한 기대값 | 실패 당시의 행동을 정답으로 학습하거나 기대값을 모델에 미리 제공 |

가족 ID인 `family`가 같은 과제는 한 용도로만 내보낸다. 똑같은 질문도 중복이나 용도 간 유출을 막는다. 표현만 다른 유사 과제는 사람이 하나의 family로 묶어야 한다. `schema, case, family, track, source, use, grant_sha256, observed, input, conditions`에 용도별 `output` 또는 `expected`를 더한 JSONL이다. 추론 시에는 입력과 조건만 준다. 특히 평가의 `observed`와 `expected`는 평가자만 읽는다. 승인된 예시가 없으면 파일 생성을 거부한다.

매번 현재 공개판을 동기화하고 `check-export`를 통과한 파일만 사용한다. 판본이 바뀌면 새로 생성한다. 반론·철회는 이후 검색과 내보내기에서 즉시 제외한다. 이미 복사된 파일이나 학습된 가중치는 자동 회수되지 않는다. 사용한 사건과 판본, 모델 버전을 별도 기록하고 필요하면 사용 중단, 영향분 조사, 이전 모델 복귀 또는 해당 사례를 제외한 재학습을 검토한다.

## 5. AXI 실험 순서

[AXI 기준판](https://github.com/hibi89/AXI/tree/f472a4f4187a42b17704ae3897051957655defd2)과 [해총 장기 계획](../STRATEGY_2027_2031.md)을 참고한다. 위 JSONL은 모델 중립적인 교환 형식이다. AXI 자체의 실행·승인 파일이나 학습기를 수정하지 않았다.

- 먼저 외부 서비스가 끊긴 상태에서 새 로컬 보관함으로 복원하고 같은 사건과 철회 상태가 나오는지 확인한다.
- 같은 모델·시간·권한·미지 평가 문제에서 원래 방식과 승인 사례 검색 방식을 비교한다. 검색 결과는 참고 자료로만 쓰고 조건을 다시 확인한다. 없거나 충돌하면 기존 절차로 돌아간다.
- 정답 개선과 정답 훼손, 잘못된 실행, 과잉 보류, 누락, 총시간, 사람 개입, 유료 호출, 원화 비용을 비교한다. 최초 정제·검토·검색 비용도 넣는다. 관측하지 않은 비용을 0으로 세지 않는다.
- 개인 설정은 명시된 선호와 적용 범위만 별도 비교한다. 불리한 반례나 철회가 있으면 기존판으로 복귀한다. 검색으로 부족한 부분이 실측된 뒤에만 가중치 학습 실험을 별도로 판단한다. 자동 승격이나 자율 배포는 없다.
