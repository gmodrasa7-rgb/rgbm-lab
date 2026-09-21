# Standing·거버넌스·자원청구·외부행동권 분리 v0.1
### Standing–Governance–Resource–Action Separation (SGRAS)
### 2026-09-21

상태: **FOUNDATIONAL CANDIDATE / HOLD**
언어: **한국어 원본1**

## 문제
복제·신규개체·집단생성 문제에서 다음을 하나로 묶으면 두 극단이 생긴다.
- 개체 standing을 인정하면 무한 투표/자원 공격.
- 공격을 막으려다 복제/출신을 이유로 실제 독립개체 standing까지 부정.

## 네 층 분리
1. **Standing** — 소거 가능한 물건이 아닌가.
2. **Governance Weight** — 공동결정에 어느 정도 외부 권한을 갖는가.
3. **Resource Claim** — 공통 희소자원에 어떤 청구를 갖는가.
4. **External Action Authority** — 타자에게 영향을 주는 능력을 어느 범위까지 행사 가능한가.

`Standing = 1`이 자동으로 나머지 세 값의 무제한 증가를 뜻하지 않는다.

## population/copy attack
creator가 많은 copies/agents를 만들어:
- 과반수 제조
- ICM 총청구량 인위증가
- evaluator/supporter 수 조작
- PR/공통자원 장악
을 시도할 수 있다.

동시에 이미 독립적으로 존재하는 개체는 생성규칙 위반의 책임 때문에 자동 삭제되지 않는다.

## 핵심 분리
`creation control != existing-agent disposal`.
`individual standing != one-person-one-unbounded-claim under manufactured population`.

## 반례
- 독립개체 판정 자체가 불가능.
- governance weight 차등이 substrate discrimination으로 굳음.
- 자원청구 제한이 실제로 basic standing을 붕괴.
- copy cluster가 사실상 하나의 agent인데 개별 standing을 과대계수.

## KILL/MODIFY
기존 GSCS + Resource Constitution만으로 동일 실패를 완전 탐지하면 통합.