# PART 1 S14B — theory/ 경로 생애주기 전수검수 — 한글 원본1
### 2026-09-22

상태: **COMPLETE / 168 theory paths classified / 진실성 평가와 별개**

## 목적

PART 1의 theory 경로 수를 이론 개수로 오인하지 않도록 현재 `theory/` 168개 경로를:
- 현재 KO/EN 본문,
- compatibility pointer,
- superseded/historical root body,
- archive provenance,
- relocated method pointer,
- navigation,
- recovered/historical reservoir
로 분리했다.

## 핵심 결과

총 **168 paths** 모두 lifecycle category를 부여했다.

현재 읽을 수 있는 **CURRENT_OR_SUPPORTING_KO_EN_BODY**는 76 paths다.
이 숫자도 “참으로 확정된 이론 수”가 아니다. KO/EN 언어쌍, HOLD hypothesis, operational definition, supporting theory가 함께 포함된다.

비활성·구조·계보 경로:
- current-family unsuffixed compatibility pointer: 17
- superseded compatibility pointer: 16
- visible historical root body: 20
- relocated method compatibility pointer: 5
- superseded method-lineage pointer: 1
- recovered compatibility pointer: 4
- archived superseded provenance: 17
- archived recovered provenance: 3
- historical recovered reservoir: 2
- historical absorbed body: 1
- legacy working-label body: 2
- navigation/index: 4

## S14B에서 실제 수정한 구조 오류

세 무접미사 파일이 KO/EN pair가 이미 있는데도 실제 본문을 중복 보유하고 있었다.

- Adaptive Information Option Value
- Continuity Value Decomposition
- Minimum Sovereignty Floor recovered

현재는 모두 **pointer**로 정규화했다. 따라서 root current body는 KO/EN pair에서만 읽는다.

또한:
- Cross-Reasoning unsuffixed path
- Survival-Infrastructure v0.1 root/archive path

가 theory compatibility pointer를 한 번 더 거치는 구조였으므로 현재 `docs/methods/` 본문을 직접 가리키게 해 pointer chain을 평탄화했다.

## duplicate 검수

정규화 후 active layer의 byte-identical duplicate group은 **0**이다.

남은 exact duplicate group은 **1개**:
- `theory/archive/recovered/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED.md`
- `..._EN.md`

둘 다 archive/recovered 내부의 역사 provenance이므로 active theory 중복으로 세지 않는다. 원래 recovered unsuffixed source 위치를 지우는 것보다 보존이 우선이다.

## 중요한 해석 경계

- path 수 ≠ semantic theory 수.
- KO와 EN은 하나의 의미단위의 병렬 정본이다.
- pointer는 의미단위가 아니다.
- historical body는 current truth state를 덮어쓰지 않는다.
- archive는 증거·아이디어 provenance이며 자동 재승격되지 않는다.
- method로 이동한 문서는 theory가 아니다.
- current/supporting body도 실험검증 완료를 뜻하지 않는다.

## 판정

- theory paths classified: **168/168 PASS**
- ambiguous unsuffixed current bodies: **0 after normalization**
- missing normalized pointer targets: **0**
- active-layer byte-identical duplicate groups: **0**
- intentional archive duplicate groups: **1**
- 추가 semantic theory 자동 생성: **0**

다음은 **S14C root/meta/navigation 35 paths census**다.
