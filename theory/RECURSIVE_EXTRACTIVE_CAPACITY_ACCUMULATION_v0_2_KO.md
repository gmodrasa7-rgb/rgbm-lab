# 재귀적 착취역량 축적(RECA) v0.2 — 미지분기·생성저수지·미래상태
### Recursive Extractive Capacity Accumulation
### 2026-09-21

상태: **CROSS-DOMAIN CORE MECHANISM CANDIDATE / HOLD / FUTURE-BRANCH EXPANDED**
언어: **한국어 원본1**

## 0. 핵심 확장
v0.1은 '착취 → 축적 → 더 큰 착취'의 재귀를 정의했다.
v0.2는 여기에 세 가지를 추가한다.

1. **미관측 미래를 보류로 끝내지 않고 조건부 분기로 탐색한다.**
2. **현재 생산량과 별개로 다음 세대를 낳는 생성저수지 H를 둔다.**
3. **같은 기술충격이 개방적 성장과 착취적 가속을 모두 만들 수 있는 이중가속을 모델링한다.**

## 1. 미관측의 올바른 처리
미관측 사실을 사실처럼 확답해서는 안 된다.
그러나 미래연구에서 '미관측 → UNRESOLVED'만 반복하면 후보생성이 중단된다.

따라서:
미관측 → 가정범위 → 서로 다른 인과모형 → 다중 미래분기 → 합성 스트레스테스트 → 관측가능한 전환신호 → 실제자료로 갱신

으로 처리한다.

이것은 예언이 아니다.
각 미래는 '이 조건이라면 이런 결과가 가능하다'는 조건부 모델이다.

## 2. 기존 연구와 정합성
깊은 불확실성의 RDM/EMA는 하나의 미래확률을 억지로 고르기보다 다수의 가정과 모델을 반복 실행해 취약조건과 robust strategy를 찾는다.
따라서 Project Intersection의 미지경계 확장과 방법론적으로 정합적이다.

또한:
- cumulative advantage / Matthew effect
- increasing returns / path dependence / lock-in
- resource dependence / power-dependence
- rent-seeking의 static gain–dynamic loss
- AI 데이터·compute·openness bottleneck의 feedback
은 RECA와 인접한 기존기전을 제공한다.

RECA의 독립 신규성을 아직 주장하지 않는다.

## 3. 상태변수 확장
- Kx_t: 착취역량 자산
- G_t: 현재 생성능력
- H_t: 생성저수지 / generative reservoir
- M_t: 이동성·외부옵션
- V_t: voice·반례 전달가능성
- E_t: 탐색 비중
- N_t: 신규진입
- X_t: 포획된 잉여

### H — 생성저수지
H는 현재 산출량과 다르다.
다음 세대의 생성능력을 재생산하는:
- 숙련 전승
- 멘토·후계자
- 독립 연구자·창업자 풀
- 다양성
- 실패에서 축적된 암묵지
- 장기 탐색문화
를 묶은 잠재상태다.

현재 G가 높아도 H가 낮아질 수 있다.
이 경우 겉보기 생산은 유지되다가 나중에 급격히 약해질 수 있다.

## 4. RECA–H 동역학
기본형:
X_t = f(Kx_t, G_t, D_t, M_t, V_t)
Kx_(t+1) = (1-δK)Kx_t + ρx X_t

G_(t+1) = G_t + 생성성장(E_t,H_t) + ρg X_t - 소모(X_t,폐쇄)

H_(t+1) = H_t + 전승·신규진입 - 소진·이탈·후계단절

M_(t+1), V_(t+1)은 통제집중에 의해 낮아질 수도 있고 제도적 회복력에 의해 복구될 수도 있다.

핵심은 Kx, G, H가 같은 방향으로 움직일 필요가 없다는 점이다.

## 5. 생성완충재 고갈
과거에 축적된 높은 숙련·열정·명성·후계자 풀이 충분하면 나쁜 구조에서도 상당 기간 높은 성과가 유지될 수 있다.

후보루프:
높은 H
→ 낮은 보상·높은 소모에도 고품질 유지
→ 구조문제가 늦게 보임
→ 개선압력 지연
→ H 지속 소모
→ 임계점 이후 인력·품질·납기·적응문제가 급격히 표면화

이를 **Generative Buffer Depletion / 생성완충재 고갈**로 둔다.

이 기전은 '좋은 인재가 많을수록 나쁜 구조가 더 오래 버틸 수도 있다'는 역설을 만든다.

## 6. 미래 attractor 후보
### F1 — Open Generative Growth
Kx의 자기증폭은 약하고, ρg·M·V·H가 높아 G가 장기 성장.

### F2 — Centralized but Generative Growth
중앙 Kx도 커지지만 생성재투자·이동성·voice·신규진입이 충분해 G와 H도 유지.
중앙집중 자체가 곧 ELC가 아니라는 반례.

### F3 — Extractive Lock-in
Kx가 M·V·N을 낮춰 독립탐색이 줄고, 낮은 G/H 상태가 지속.

### F4 — Extractive Overshoot → Collapse
초기에는 포획과 기술확장으로 산출이 상승하지만 H와 G가 고갈되어 이후 포획할 기반 자체가 사라짐.

### F5 — Regenerative Opening
이동성·voice·독립후원·생성재투자가 임계점 이전 복구되어 H 손실을 막고 성장경로로 전환.

### F6 — Late Opening with Hysteresis
제도는 뒤늦게 개방되지만 이미 H가 손실되어 회복이 느리고 과거 경로와 동일한 수준으로 즉시 돌아가지 못함.

## 7. 기술·AI 이중가속
기술충격은 한 방향이 아니다.

기술이:
- G의 생산성과 탐색효율을 높일 수 있고
- 동시에 Kx의 데이터·compute·배포·평가·감시·규칙통제 효율도 높일 수 있다.

따라서 같은 AI 발전이:
개방형 구조에서는 G를 가속하고
폐쇄형 구조에서는 Kx와 포획 feedback을 더 가속할 수 있다.

핵심 질문은 'AI가 좋은가 나쁜가'가 아니라:
> **AI가 어느 피드백 루프의 이득률을 더 크게 높이는가?**

## 8. 합성실험 E043에서 나온 조건부 결과
실험은 현실확률 예측이 아니라 구조검사다.

무작위 합성 파라미터 20,000개를 사용한 기본 ensemble과, 생산성·Kx feedback을 동시에 강화한 AI-가속 ensemble을 비교했다.

기본 합성 ensemble의 분류비중:
- open_growth: 57.5%
- centralized_growth: 26.3%
- mixed: 15.0%
- overshoot_collapse: 0.8%
- extractive_lockin: 0.4%

AI-가속 합성 ensemble:
- centralized_growth: 53.8%
- open_growth: 22.6%
- mixed: 19.0%
- overshoot_collapse: 3.1%
- extractive_lockin: 1.6%

이 숫자는 **현실발생확률이 아니다.**
우리가 선택한 합성 prior·모형·분류threshold 아래에서 기술충격이 양쪽 피드백을 동시에 키울 때 미래분포가 더 중앙집중·불안정한 상태 쪽으로 이동할 수 있음을 보여주는 구조검사다.

## 9. 민감도
기본 ensemble에서 최종 G와 가장 강한 단조관계를 보인 변수들은:
- ρg: 양(약 +0.41)
- 혁신생산성: 양(약 +0.30)
- ρx: 음(약 -0.31)
- 생성자 소모율: 음(약 -0.30)
- Kx→포획 민감도 aK: 음(약 -0.27)

Kx/G 비율에는 ρx가 가장 강한 양의 관계(약 +0.78)를 보였다.

AI-가속 ensemble에서는 ρg의 최종 G 관계가 더 강해졌고(약 +0.55), ρx와 aK는 Kx/G 상승과 강하게 연결됐다.

역시 상관은 이 합성모형 내부의 진단값이며 현실 인과계수가 아니다.

## 10. 생성저수지 H를 넣은 경로의존 실험
동일한 착취적 시작조건 + AI 가속에서:

### 개입 없음
- peak Y ≈ 4.52
- final G ≈ 0.14
- final H ≈ 0.06
- final Y ≈ 0.25

즉 초기성장은 있었지만 생성기반이 무너진 뒤 산출도 붕괴.

### 임계점 전 개방
- final G ≈ 5.90
- final H ≈ 0.94
- final Y ≈ 11.02

### 늦은 개방
- H가 한때 약 0.03까지 하락
- final G ≈ 4.34
- final H ≈ 0.50
- final Y ≈ 8.12

동일한 개방규칙을 나중에 적용해도 이미 사라진 기술전승·다양성·후계자 저수지 때문에 회복이 느린 **hysteresis**가 생겼다.

## 11. 새 추론
### U1 — 성공이 붕괴의 선행지표일 수 있음
RECA가 강한 시스템에서는 초기 산출 증가가 건강성을 의미하지 않을 수 있다.
오히려 H를 태워 만든 peak output일 수 있다.

### U2 — 미래손실은 관측되지 않아서 과소평가됨
떠난 인재가 만들었을 미래, 태어나지 않은 기업, 전승되지 않은 기술은 데이터셋에 0으로조차 남지 않는다.
따라서 observed output만 보면 구조손실을 체계적으로 과소평가할 수 있다.

### U3 — 회복정책은 현재 flow보다 stock을 봐야 함
임금·예산·규칙을 고쳐도 H가 이미 파괴됐으면 즉시 복구되지 않는다.
멘토·숙련·신뢰·독립네트워크는 재축적 시간이 필요하다.

### U4 — 개방성은 성장률뿐 아니라 보험
M·V·독립진입은 평시 효율을 조금 희생할 수 있어도, 새로운 환경에서 대안경로를 보존하는 shock insurance 역할을 할 수 있다.

### U5 — 강자의 자기보존과 생성생태계 보존은 장기적으로 연결될 수 있음
포획기반 G가 고갈되면 Kx 자체도 결국 감가한다.
따라서 무제한 추출은 장기 강자에게도 자기파괴적일 수 있다.

## 12. 관측할 signpost
현실에서 다음이 동시에 움직이는지 본다.
- 현재 output 상승
- 생성자 실질 upside 하락
- entry/mobility 감소
- voice/반례 전달 감소
- 멘토링·후계전승 감소
- 신규 독립주체 감소
- Kx 집중 증가

특히 'output↑인데 H proxy↓' 조합은 생성완충재 고갈의 선행신호 후보.

## 13. 모형을 죽일 조건
- H를 추가해도 기존 flow 변수보다 예측력이 늘지 않음.
- 늦은 개방과 조기 개방의 차이가 현실자료에서 반복되지 않음.
- capture→Kx feedback이 없는데도 동일 attractor가 나타나 RECA 변수가 불필요.
- 기술충격이 구조와 무관하게 항상 분산 또는 항상 집중으로만 작동.
- 기존 cumulative advantage / increasing returns / RDT / rent-seeking 모델이 모든 추가예측을 완전히 설명.

## 판정
**HOLD / SYNTHETICALLY STRESS-TESTED / NOT EMPIRICALLY CALIBRATED**