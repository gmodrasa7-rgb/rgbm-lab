# Project Intersection 연구 하네스 보완안 v1

상태: REVIEW CANDIDATE / 실험 결과 아님 / 정본 승격 전

이 디렉터리는 E008/E009 기존 사전등록·결과를 수정하지 않는 독립 보조 모듈이다.
- spibb.py: 추정 tabular MDP와 batch 카운트를 받는 Pi_b-SPIBB 정책 반복 프로토타입.
- decpomdp.schema.json: 유한 지평 tabular Dec-POMDP 입력 구조.
- validate_decpomdp.py: JSON Schema 및 상태·행동·전이·보상·관측 완전성 검사.
- icm_core.py: 연합 상한을 하한 배분으로 덮는 보수적 endpoint-robust 코어 LP.
- e008_decpomdp_toy_fixture.json: 스키마 smoke test용 장난감 입력. E008 사례나 결과가 아니다.

## E009 / SPIBB
Laroche et al. (ICML 2019)의 Pi_b 제약은 표본이 적은 (s,a)의 기준선 확률을 보존한다. 이 코드는 tabular 모델 기반 정책 반복 프로토타입이다. n_min을 임의로 선택하면 논문 보장이 성립하지 않는다. theoretical_count_threshold는 논문 임계값 식을 계산하지만 데이터·모델·보상 범위 등 원 논문 가정은 별도 감사해야 한다.
기존 E009에는 이 모듈이 요구하는 batch MDP 전이자료와 기준선 정책이 없으므로 기존 결과를 재계산하거나 대체하지 않는다.

## E008 / Dec-POMDP
명세는 상태, 에이전트별 행동/관측, 초기분포, 전이확률, 개체별 보상, 공동관측 확률을 요구한다. validator는 확률합계 1과 모든 상태-공동행동 조합의 전이/보상/관측 커버리지를 검사한다. 이는 입력 무결성 검사이지 최적 정책 계산이나 E008 성과 결과가 아니다.
일반 유한 지평 분산형 Dec-POMDP 최적화는 2개 이상 에이전트에서도 NEXP-complete일 수 있으므로 대형 문제의 다항 시간 최적화를 약속하지 않는다.

## ICM / 구간값 코어
솔버는 각 비대연합 S에 대해 sum(x_lower[i]) >= upper(v(S)), sum(x_lower)=v_lower(N), sum(x_upper)=v_upper(N), x_lower<=x_upper를 만족하는지 LP로 검사한다.
이는 보수적 충분조건이다. infeasible은 이 정의 아래의 인증 실패이지 모든 구간 코어 정의 또는 ICM 전체가 공집합이라는 증명이 아니다. Hong et al. (2026)의 만족도 기반 max-min/bisection과 동일하다고 주장하지 않는다. 일반 코어 비공집합 판정은 표현에 따라 NP-complete일 수 있다.

## 실행
Python 3.11: python -m pip install -r requirements-research.txt
테스트: python -m pytest tests/test_research_harness.py -q
CI PASS는 코드/입력 구조 검사일 뿐 과학적 타당성·독립재현·실제 효과를 증명하지 않는다.

## 승격 조건
1. E008/E009 원본·사전등록·결과 blob SHA 불변 확인.
2. 독립 검토자의 SPIBB 수식-구현 대조.
3. E008 수치화는 별도 사전등록으로 수행.
4. ICM 만족도 함수·권력 가중치의 원 논문 수식 대조.
5. 독립 재현 전 REVIEW CANDIDATE 유지.
