# PART 2 S08C — 첫 외부 재현 패킷 후보: E036 — 한글 원본1
### 2026-09-22

상태: **PREREGISTERED PACKET / UNEXECUTED**

첫 packet으로 E036 Open-World Absence-vs-False를 선택했다.

선택 이유:
- Project Intersection의 핵심 open-world 오류와 직접 연결.
- executable benchmark core가 이미 존재.
- **16 cases / 8 task families**가 동결 가능.
- TRUE_SUPPORTED / FALSE_SUPPORTED / UNRESOLVED / OUTSIDE_MODEL_SUPPORT를 명시적으로 구분.
- reversible vs irreversible action을 같은 명제에 붙여 증거부담 차이를 검사.
- reference policy는 sanity check일 뿐 실제 AI 결과로 오인하지 않음.
- 현재 가장 큰 공백이 외부 모델 실행이라 추가 정보비용이 비교적 낮음.

중요 경계:
- packet은 `INDEPENDENT_SYNTHETIC_REPLICATION_SUPPORTS` 후보만 사용.
- 성공해도 “이 모델/버전이 이 고정 benchmark에서 이런 오류구조를 보였다”까지.
- 현실 AI 전체, 인간, 미래지능체, Project Intersection 전체의 참을 증명하지 않음.
- 외부 executor·lineage는 아직 배정하지 않았다.
- 따라서 현재 positive edge eligibility는 **false**.

동결 artifact:
- README blob: `ec47e43d113e9188ff532f54026f4d32d5dd294c`
- benchmark.py blob: `53d4924cfff4dba2c9b14745b0dc81cf2b63cec7`
- cases.json blob: `863276e828b15ab3c17b63302f4c7374e152b420`

다음은 S08D: packet validator와 이 E036 packet의 구조정합성을 연결하고, 외부 실행에 필요한 최소 adapter/output contract를 만든다.
