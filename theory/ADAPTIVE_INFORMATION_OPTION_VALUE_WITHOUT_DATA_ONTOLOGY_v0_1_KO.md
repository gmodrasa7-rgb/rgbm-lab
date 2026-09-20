# 데이터 존재론 없이 보는 적응정보 옵션가치 v0.1 — 한글 원본1

날짜: 2026-09-20
상태: **메커니즘 가설 / 미검증 / 존재론 독립**

## 목적

과거 Project Intersection의 강한 표현:
- "세상은 데이터"
- "지능은 항상 새 데이터를 원한다"
- "데이터 고착은 소멸로 간다"

는 ontology·teleology·mechanism을 섞을 위험이 있다.

이 문서는 그 전제를 쓰지 않고 살아남는 좁은 메커니즘만 유지한다.

## 핵심가설

부분관측·비정상(non-stationary) 환경에서, 미래 성능이 world-model update에 의존하는 goal-directed system은 **비중복 업데이트 경로**를 보존함으로써 instrumentally useful option value를 얻을 수 있다.

개념 분해:

`InformationOptionValue =
ExpectedFutureRegret(without update path)
- ExpectedFutureRegret(with update path)
- preservation/update costs`

보정된 공식이 아니다.

positive value 후보조건:
- model incompleteness
- regime change 가능성
- update 가능한 policy/model
- 행동을 바꿀 수 있는 evidence
- weakly correlated/independent sources
- avoided regret가 preservation cost보다 큼

## 거부하는 강한 전제

1. reality가 ontologically data라는 전제 불필요
2. intelligence가 information을 본질적으로 갈망한다는 전제 불필요
3. more data = better가 아님
4. diversity/preservation이 항상 beneficial하지 않음

## Data fixation을 좁게 재정의

테스트 가능한 후보:

`source correlation 상승
-> effective novelty 하락
-> update pressure 하락
-> confidence는 높게 유지될 수 있음
-> regime shift
-> adaptation lag/regret 상승`

다음에서만 failure를 예측:
- materially relevant environment change
- missing evidence path를 싸게 재구성 불가
- internal simulation/self-critique가 blind spot 공유
- missed evidence가 policy를 바꿨을 것

stable/closed environment에서는 fixation이 효율적일 수 있다.

## Adaptive Information Reserve (AIR)

현재 model이 틀렸음을 드러낼 수 있는 접근 가능한 evidence/update channel 집합.

예:
- external sensor
- alternative dataset
- independent experiment
- heterogeneous model
- independent human/AI
- dormant/reactivatable branch
- preserved provenance

raw count가 아니라 **effective independence**가 중요하다.

개념 scaffold:

`AIR_eff ~ quality × independence × update relevance × recoverability - coordination cost - attack surface`

검증된 metric이 아니다.

## 공존과의 관계

다른 autonomous agent가 같은 비용·failure correlation으로 복제하기 어려운 correction path를 제공하면 보존에 instrumental value가 생길 수 있다.

그러나:

`independent agent -> unique correction channel -> adaptation value`

가

`all independent agents -> always positive value -> universal preservation`

을 뜻하지 않는다.

동등한 독립 evidence를 agent 없이 보존할 수 있거나, expected harm/maintenance cost가 크거나, source가 redundant/deceptive라면 정보가치 논리는 약해진다.

따라서 sovereignty floor와 information-value argument를 분리한다.

## 경쟁가설

- centralized simulation이 같은 update value를 더 싸게 재현
- independent source가 noise/attack surface만 증가
- regime shift가 너무 드물어 preservation cost가 우세
- relevant environment가 사실상 closed/complete
- current-model confidence와 internal evidence가 materially relevant shift를 충분히 예측
- preserved channel이 행동/복구를 바꾸지 못함

## 검증 가능한 예측

matched compute/information volume에서:
1. weakly correlated external update path가 correlated additional sample보다 post-shift recovery를 더 개선
2. regime uncertainty/source independence가 높을수록 benefit 증가
3. update cost/noise가 커지면 benefit 소멸/반전
4. self-generated evidence의 error correlation이 높으면 truly independent evidence보다 recovery가 약함
5. pre-shift current performance가 같아도 post-shift recovery가 다를 수 있음

## 판정

현재: **KEEP_AS_NARROW_MECHANISM_HYPOTHESIS**

이 가설은 데이터 존재론, 정보극대화 윤리, 모든 독립개체 보존을 증명하지 않는다.

핵심 질문:
> 열린 변화환경에서 어떤 독립 update path가 비용을 포함하고도 장기 오류수정능력을 실제로 보존하는가?
