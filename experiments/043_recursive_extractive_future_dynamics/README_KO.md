# E043 — RECA 미래분기·생성저수지 스트레스 시뮬레이션

상태: **EXECUTED SYNTHETIC MODEL / 현실 확률예측 아님**

## 목적
미관측 미래를 하나의 예측으로 닫지 않고, RECA/ELC의 조건부 미래 attractor를 탐색한다.

## 모델
상태:
- K: 착취·통제역량
- G: 현재 생성능력
- H: 생성저수지(숙련전승·후계·다양성·암묵지)
- M: 이동성/외부옵션
- V: voice/반례 전달성

포획은 K가 높고 M/V가 낮을수록 증가하도록 구성.
포획잉여 일부는 K 또는 G로 재투자.
K는 M/V를 억제할 수 있고, G/H는 포획·폐쇄·소진으로 감소할 수 있다.

## 두 실험
### A. 20,000×2 ensemble
넓은 합성 parameter range를 균등샘플링.
기본 ensemble과 생산성·K feedback을 함께 강화한 AI-가속 ensemble 비교.

### B. 생성저수지 H 경로의존
같은 착취적 시작조건에서:
- 개입 없음
- 임계점 전 개방
- 생성저수지 고갈 후 늦은 개방
을 비교.

## 증거경계
파라미터 범위와 regime threshold는 합성이다.
비율은 현실 확률이 아니다.
목적은 가능한 동역학·반례·전환신호를 발견하는 것이다.

결과: RESULT_KO.md / RESULT_EN.md
코드: e043_reca_future_dynamics.py