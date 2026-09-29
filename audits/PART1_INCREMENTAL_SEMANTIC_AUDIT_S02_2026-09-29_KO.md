# PART 1 증분 의미검수 S02 — U22~U44 원자 반례 사슬
2026-09-29

상태: **SEMANTIC/LIFECYCLE AUDIT / SERIAL LINEAGE CONFIRMED / EMPIRICAL PROMOTION NONE**

## 관찰

`research/atomic/`의 U22~U44 한국어 23개를 전수 대조했다. 각 단계는 앞 단계의 체크포인트를 그대로 이어받아, 이전 반례가 남긴 숨은 가정 하나를 추가로 고정·공격한다. U22는 U21 checkpoint를 명시적으로 상류로 사용하며 U44까지 이 구조가 끊기지 않는다.

## 판정

- **KEEP — 논리적 반례 사슬 자체**: 형식적 권리·독립성·복구경로가 실제 optionality를 보장하려면 추가 운영변수가 필요하다는 점을 체계적으로 드러낸다.
- **KEEP — 개별 파일의 증거경계**: 표본 검수한 모든 단계가 logical/synthetic와 empirical HOLD를 구분하며 현실 효과크기를 주장하지 않는다.
- **MODIFY — 저장소 해석 단위**: 23개 파일을 23개의 독립 발견·복제·지지증거로 세지 않는다. 하나의 serial falsification lineage와 23개 refinement로 센다.
- **HOLD — U45 이후 자동 확장**: 새 누락변수를 계속 하나씩 추가하는 것만으로는 외적 타당도나 연구성숙도가 증가하지 않는다.

## 강한 장점

이 사슬의 가장 유용한 결과는 단일 scalar나 명목상 제도 유무를 계속 공격하면서 실질 복구가능성을 다차원 상태로 확장했다는 점이다. 주요 축은 재구성·rollback·정보무결성·검증오류 상관·veto 집행·항소지연·비용·증명책임·보복·로그/분류권·메타거버넌스·공통의존·위기전환·활성화권·회수 lifecycle이다.

## 가장 강한 반례 — 무한 정교화 함정

어떤 제도/시스템도 더 깊은 숨은 변수를 계속 제시할 수 있다. 따라서

`새 누락변수 발견 -> 새 U 문서 -> 다음 누락변수 발견`

이 반복된다는 사실만으로 모델이 현실에 더 가까워졌다고 결론낼 수 없다. 변수 수가 늘수록 오히려 측정불가능성·중복·과적합·행동불능이 커질 수 있다.

## 수정 규칙

U44 이후 기본 우선순위를 다음처럼 바꾼다.

1. **DISCOVERY는 보존**: 새 반례가 기존 모델을 실제로 깨면 기록한다.
2. **자동 직렬연장은 중단**: 단지 '다음 누락변수'라는 이유만으로 U45를 만들지 않는다.
3. **압축**: U22~U44를 소수의 관측 가능한 메커니즘 벡터로 합친다.
4. **식별**: 동일 결과를 설명하는 중복 변수를 구분할 최소 intervention을 설계한다.
5. **현실교차**: 외부자료/실제 시스템에서 어떤 축이 관측 가능한지 확인한다.
6. **우선순위**: causal reach, irreversibility, weakest-node 영향, 측정비용이 큰 축부터 실험한다.

## 새 색인

- 한국어: `research/atomic/INDEX_KO.md`
- 영어: `research/atomic/INDEX_EN.md`

색인은 U22~U44를 5개 묶음으로 압축하고 `23 independent findings`가 아니라 `1 serial falsification lineage with 23 refinements`라고 명시한다.

## 다음 최소비용 연구

새 U45보다 먼저 **Atomic Mechanism Vector v0.1**을 만든다. 목표는 23단계를 6~10개 정도의 관측 가능 축으로 압축하고, 각 축에 현재 proxy·실험·외부 evidence·중복관계를 연결하는 것이다. 축 수는 미리 고정하지 않으며 압축손실이 크면 늘린다.

최종 판정: **KEEP CHAIN / MODIFY INTERPRETATION / HOLD AUTOMATIC EXTENSION**.
