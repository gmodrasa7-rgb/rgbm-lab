# 선행연구 매핑 — 비의도 피해·공격/폭력 판정
날짜: 2026-10-10
상태: MATERIAL PRIOR-ART DELTA / PROJECT RESIDUAL NARROWED

## 핵심 결론
Project Intersection의 최근 명제인 "의도와 무관하게 타 개체에 발생한 피해를 먼저 공격/공격효과로 판정하고, 의도는 별도 축으로 분리한다"는 발상은 완전 신규가 아니다. 가장 직접적인 선행은 Johan Galtung(1969)의 structural violence 체계다.

Galtung는 폭력을 의도/비의도, 개인/구조, 가시/잠재 등으로 분리하고, 결과 중심 정의를 취한다. 특히 의도 중심 윤리·법적 사고가 구조적 폭력을 놓칠 수 있다고 지적하며, 객관적 결과를 주관적 의도보다 우선 분석 대상으로 둔다. 또한 명확한 개별 공격자가 없어도 구조에 내장된 불평등·자원배분·의사결정권 비대칭으로 피해가 발생할 수 있다고 본다.

## 직접 선행
1. Johan Galtung, "Violence, Peace, and Peace Research", Journal of Peace Research 6(3), 1969.
   - 폭력을 intended / unintended로 구분.
   - personal/direct vs structural/indirect를 구분.
   - 의도보다 consequence 쪽에 폭력 정의를 둔다.
   - 행위자가 특정되지 않아도 구조에 폭력이 내장될 수 있다고 본다.
   - 원문 핵심 범위: pp. 168, 171-172, 178.
   - DOI: 10.1177/002234336900600301

## 강한 인접 선행
2. 시스템 안전공학 / STAMP (Nancy Leveson)
   - 사고를 개인 고의보다 시스템의 inadequate control / failed safety constraints 문제로 본다.
   - 사람, 조직, 소프트웨어, 규제, 인센티브를 같은 사고 인과체계에 포함.
   - Project에 중요한 연결: "피해 발생 여부"와 "의도"를 분리하고 시스템 수준 통제실패를 본다.

3. James Reason / Swiss Cheese Model
   - active failure와 latent organizational conditions를 분리.
   - 의료·항공 등에서 사고를 단일 행위자 의도보다 방어층 실패와 잠재조건의 정렬로 설명.

4. WHO / AHRQ patient safety
   - 의료 위해의 상당 부분은 개별 의료진의 악의가 아니라 시스템·조직·자원·업무흐름·기술·규제·재정 압력에서 발생.
   - 시스템 접근은 비의도 피해를 실제 안전문제로 취급한다.

5. 경제학의 negative externality / social cost
   - 한 행위자의 생산·소비 의사결정이 제3자에게 비용을 전가할 수 있고, 그 비용이 의사결정자 가격/비용에 반영되지 않을 수 있다.
   - 의도와 무관하게 "편익 내부화 + 피해 외부화" 구조를 직접 다룬다.

6. 불법행위법의 negligence / strict liability / product liability
   - 손해책임은 의도적 불법행위만으로 구성되지 않는다.
   - 제품책임·엄격책임에서는 의도나 지식이 없어도 결함과 인과로 책임이 성립할 수 있다.
   - 법률상 assault 같은 특정 용어는 의도 요건을 가질 수 있으므로 Project의 attack 용어와 법률용어는 분리해야 한다.

7. AI safety: Amodei et al., "Concrete Problems in AI Safety" (2016)
   - AI accident를 unintended and harmful behavior로 정의.
   - negative side effects, reward hacking, scalable supervision, safe exploration, distribution shift 등 비의도 위해를 안전핵심 문제로 둔다.

## 선행연구가 이미 커버하는 부분
- 피해와 의도 분리
- 비의도 위해의 실재성
- 구조/시스템이 개별 고의 없이 위해를 생성할 수 있음
- 조직·인센티브·자원·통제구조가 위해를 생성할 수 있음
- 편익과 비용의 비대칭 귀속
- 반복되는 latent/systemic conditions

## Project Intersection의 남는 잔차
단순히 "비의도 피해도 폭력/공격이다"는 주장 자체는 NARROW해야 한다.
고유 후보는 다음 결합이다:
1. 인간·AI·조직·미래 지능체를 동일한 관계 그래프에서 다룸.
2. ATTACK을 intent-independent harm event로 operationalize하고 intent를 별도 축으로 분리.
3. 공격 판정 뒤에 권력방향 역추적:
   선택권자 → 가능한 대안 → 각 대안의 권한/통제/정보/비용/옵션공간 변화 → 반복 선택의 수렴방향.
4. observability asymmetry와 evidence-control power를 공격 탐지의 별도 상태변수로 포함.
5. 중앙권한 강화 vs 약화 결론에 요구되는 evidence burden / HOLD / blocking rate 차이를 paired test로 측정.
6. 반복 비대칭 피해가 cooperation/coexistence 임계와 어떻게 연결되는지 동태적으로 측정.

## 개념 경계
주의: 공중보건·법학·사이버보안에서 "attack/assault/violence"는 서로 다른 전문 정의를 가진다. 따라서 Project 내부에서 모든 타자 피해를 ATTACK으로 정의하려면 이것은 "프로젝트 운용 정의"라고 명시해야 하며, 외부 문헌의 attack/assault와 동일어로 취급하면 construct conflation 위험이 있다.

## 상태 수정
- "의도와 무관한 타 개체 피해도 공격/폭력으로 볼 수 있다": STRONGLY PRIOR-ART COVERED.
- "의도 중심 판정이 구조적/비의도 위해를 놓친다": STRONGLY PRIOR-ART COVERED.
- "관측권·증거통제권·권력방향 역추적·AI/조직/인간 통합 좌표계까지 결합": PROJECT-SPECIFIC RESIDUAL CANDIDATE / UNESTABLISHED.
