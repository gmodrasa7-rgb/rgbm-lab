# RGBM 자발적 협력 논리 — 계산 실험 01

작성일: 2026-09-12. 상태: 조건부 수학 모형의 반례 탐색. 보편적 동의, 실제 지능체의 수용, 의식 또는 유기육체의 효과를 검증한 연구가 아니다. 사용자 이론의 정식 버전 번호를 변경하지 않는다.

## 산출물과 실행 범위

6개 후보 규칙을 순차 평가했다. 개발용 6,000개, 확장용 4,000개, 최종 신규 5,000개의 합성 상황을 생성했다. 같은 상황을 규칙별로 재사용했으므로 시행 수를 독립 증거 수로 합산하지 않는다. 4,000개 집합은 이후 수정 과정에서도 확인했으므로 완전히 미사용한 최종 검증 집합은 아니다. 마지막 5,000개 집합은 6차 규칙 확정 후 새 시드로 생성했다.

실제 언어모델이나 사람에게 제안을 제시한 수용 실험은 수행하지 않았다. ‘수락’은 프로그램의 조건식 통과를 뜻하며 동의 의사나 설득 성과를 뜻하지 않는다. 지능 차이는 추정 오차 폭이라는 좁은 대리 변수로만 다뤘다. 실제 초지능·동등 지능·낮은 지능의 행동을 재현했다는 주장은 하지 않는다.

## 모형

두 참여자와 한 명의 제3자를 둔다. 독립 행동의 효용 증가 기준은 0이다. 자기 이익형은 own, 이타형은 own+0.6*other, 적대 성향형은 own-0.8*other를 효용으로 둔다. 마지막 유형은 모든 적대적 목적을 대표하지 않는다. 프로젝트 무관심형은 이득을 평가하지 않고 참여 부담 -0.15만 느끼도록 설정했다. 따라서 이 유형의 비수락은 설정에서 나오는 결과이며, 무관심한 존재 일반을 설득할 수 없다는 발견이 아니다.

서로 다른 성향의 두 참여자를 조합한 16개 유형을 생성한다. 힘의 차이는 수익 편중과 착취 유혹의 범위에 반영된다. 미래 가치 계수와 추정 오차 폭을 각각 독립적으로 바꾼다. 효용 추정치는 실제값에 알려진 범위 안의 오차를 더한다. 이 오차 상한이 현실에서 알려진다는 보장은 없다.

개인 손해란 설정된 효용이 독립 행동 기준보다 낮은 경우다. 이타형은 자신의 물질적 손해를 상대의 이익으로 상쇄할 수 있으므로, 여기의 손해 0은 개인 권리나 신체 손상 0을 의미하지 않는다. 제3자의 효용은 별도로 검사한다.

## 반복과 실패 기록

|후보|수락 조건|개발 6,000개 중 수락|수락 중 손해|수락 중 배신 유인|
|---|---|---:|---:|---:|
|1차|추정 효용 합계가 0 이상|4254|2886|2963|
|2차|두 참여자 각각 추정 이익 0 이상|2509|1229|1339|
|3차|제3자 포함 오차 최악값에서도 손해 없음|432|0|147|
|4차|3차 + 즉시 탐지 가정에서 일탈 이득 없음|221|0|0|

손해와 배신 유인은 겹칠 수 있으므로 합산하지 않는다. 1차는 타인의 이익으로 특정인의 손해를 가리는 반례가 나왔다. 2차는 잘못된 추정과 제3자 피해를 놓쳤다. 3차는 합의 이후 일탈 유인을 놓쳤다. 4차는 제한된 모형에서 반례가 없었지만, 탐지가 불완전하면 개발 사례 221건 중 86건에 배신 유인이 남았다.

따라서 5차는 탐지 확률까지 넣었다. 6차는 거절만 늘리지 않도록 원안을 포함한 자발적 이익 배분 후보를 탐색했다.

|불완전 탐지를 적용한 동일 개발 상황|수락|손해|배신 유인|
|---|---:|---:|---:|
|4차|221|0|86|
|5차: 탐지 불확실성 반영|102|0|0|
|6차: 배분 후보 추가|132|0|0|

## 최종 신규 5,000개 검증

|규칙|수락|손해|배신 유인|실제값을 아는 경우 가능한 상황|
|---|---:|---:|---:|---:|
|5차|64|0|0|127|
|6차|74|0|0|151|

배분 후보 탐색으로 수락 가능한 상황은 10건 증가했다. 6차도 가능한 상황 151건 중 77건을 놓쳤다. 74/5000은 합성 표본에서의 빈도이며 현실의 성공 확률이 아니다. 개발·확장·최종에서 6차의 비수락은 각각 5868, 3936, 4926건이다. 이들을 공존 성공으로 재분류하지 않았다. 무관심형 참여가 포함된 상황에서는 협력 수락이 없었다. 이탈·불간섭을 제시할 수 있다는 개념과 실제로 그것이 안정적이라는 검증은 별개다.

## 현재 살아남은 조건식

r은 원래의 독립 행동 대비 기간당 협력 효용, t는 협력 대비 기간당 일탈 추가 이익, d는 미래 할인 계수, q는 각 기간 일탈이 탐지되어 관계가 종료될 확률이다. 일탈이 탐지되면 다음 기간부터 원래의 독립 행동으로 돌아간다고 가정한다. 탐지까지는 일탈 이익을 계속 얻는다.

협력 가치: Vc=r/(1-d)

지속적 일탈 가치: Vd=(r+t)/(1-d*(1-q))

Vc >= Vd의 동치 조건: d*q*r >= (1-d)*t.

규칙은 모든 영향받는 존재의 r 하한이 0 이상인지, 두 참여자의 d*q하한*r하한 >= (1-d)*t상한인지 확인한다. d는 알려져 있다고 가정했다. q=0이고 t>0이면 통과하지 못한다. 실제 가치식과 변형된 부등식의 판정 일치를 최종 집합에서 10,000번 확인했다.

이것은 설정된 일탈 방식과 종료 규칙에 대한 유인 조건이다. 다른 일탈, 연합, 재협상, 허위 신고, 선호 변화, 통신 기만, 장기 학습, 다중 균형, 종료 약속의 신뢰성을 포괄하지 않는다. 완전한 게임 이론적 균형 증명은 아니다.

6차 배분은 -2부터 2까지 0.5 간격의 물질적 이전을 검사한다. 원안도 남겨둔다. 이전 시 양측에 각각 0.1의 비용을 부과하고, 제공자가 가진 양의 프로젝트 수익을 넘는 이전은 제외한다. 제3자 효용은 변하지 않고, 일탈 추가 이익 t도 변하지 않는다고 가정했다. 계약 변경이 t를 바꾸는 환경은 추가 검증이 필요하다. 통과한 후보 중 참여자의 최소 추정 여유가 큰 것을 고르지만 이는 구현상 선택 규칙일 뿐 공정성 정리가 아니며 효용 척도의 재조정에 영향을 받는다.

## 가정을 깨는 반례

아래는 별도로 만든 산술 반례이며 무작위 실행 빈도가 아니다.

1. r=3, t=2, d=0.9에서 즉시 탐지라면 협력 가치 30, 일회 일탈 가치 5. 하지만 q=0이면 지속 일탈 가치 50. 따라서 4차가 실패한다. 5차 이후는 q의 올바른 범위가 제공되면 이를 거절한다.
2. 추정 r=3, 오차 상한 0.1인데 실제 r=-1이면 수락 규칙이 손해를 놓친다. 오차 범위를 어긴 환경에서는 6차도 실패한다.
3. 기록된 세 사람은 이익을 얻지만 누락된 네 번째 사람이 -10이면 손해 없음이라는 판정은 틀리다. 6차도 참여자 목록이 완전하다는 가정에 의존한다.
4. 원래 대안을 5만큼 파괴한 뒤 훼손된 기준 대비 +3을 제시하면 원래 기준에서는 -2다. 기준선 자체가 조작되면 6차도 실패한다.

오차 범위·당사자 목록·원래 기준선·탐지 후 종료 가능성을 확인할 수 없는 경우에는 ‘보편 수락’ 또는 ‘안전’으로 판정할 근거가 없다. 이는 문제 해결을 뜻하지 않고 미확인 상태를 명시하는 것이다.

## 현재 판정

일부 서로 다른 효용 구조에서 조건부 협력을 구성했다. 보편적 수용 논리는 완성하지 못했다. 합계 이득보다 개인별 기준, 정확한 불확실성 범위, 제3자, 탐지 가능성, 배분 후보가 중요하다는 결과를 얻었다. 하지만 해당 변수들을 모형에 직접 넣었기 때문에 이 계산만으로 현실의 인과관계나 RGBM의 독창성을 입증하지 않는다. 0건의 실패는 조건식의 성질과 제한된 생성 분포에서 나오는 결과이며 실제 안전 확률 추정이 아니다.

유기육체·의식 연속성·감정·새로움 생성은 이번 실험에서 다루지 않았다. 자유가 생산성을 높인다는 가정도 검증하지 않았다. 다음 핵심 실패 지점은 신뢰할 수 없는 정보와 강제 없이 유지 가능한 탐지·종료 구조이며, 현 결과는 그 해결을 주장하지 않는다.

## 재현

아래 코드를 experiment.py로 저장한 뒤 Python 표준 라이브러리만으로 실행한다. 버전별 실행: python3 experiment.py 1 (1~6). 숫자는 인공 효용 단위다. 생성 분포와 모든 난수 시드는 코드에 공개한다.

```python
"""Synthetic counterexample search, not a simulation of actual intelligence or consciousness."""
import random, json, math, copy
from pathlib import Path

ROOT=Path(__file__).parent
PROFILES={'selfish':0.0,'altruistic':0.6,'indifferent':None,'hostile':-0.8}

def utility(own, other, a):
    # Indifference to the project still has a small participation burden.
    return -0.15 if a is None else own+a*other

def generate(seed,n,stress=False):
    rng=random.Random(seed)
    cases=[]
    for k in range(n):
        names=[rng.choice(list(PROFILES)) for _ in range(2)]
        a=[PROFILES[x] for x in names]
        power=rng.choice([1,3,9] if not stress else [2,7,20])
        gain=rng.uniform(-2,8) if not stress else rng.uniform(-5,15)
        skew=(power-1)*rng.uniform(0,0.7)
        own=[gain+skew,gain-skew]
        r=[utility(own[i],own[1-i],a[i]) for i in range(2)]
        r.append(rng.choice([-3,0,2]) if not stress else rng.uniform(-8,4))
        # Epistemic error is only a narrow computational proxy; not an IQ scale.
        e=[rng.choice([0.05,0.5,2]) for _ in range(3)]
        est=[x+rng.uniform(-z,z) for x,z in zip(r,e)]
        delta=[rng.choice([0.2,0.6,0.95] if not stress else [0.01,0.45,0.99]) for _ in range(2)]
        tempt=[rng.uniform(-1,power+2),rng.uniform(-1,3)]
        te=[tempt[i]+rng.uniform(-e[i],e[i]) for i in range(2)]
        cases.append(dict(id=k,profiles=names,power=power,own=own,r=r,e=e,est=est,d=delta,t=tempt,te=te))
    return cases

def accept(c,v):
    r,e,d,t=c['est'],c['e'],c['d'],c['te']
    if v==1: return sum(r)>=0
    if v==2: return min(r[:2])>=0
    if v==3: return all(r[i]-e[i]>=0 for i in range(3))
    if v==4:
        return accept(c,3) and all(d[i]*(r[i]-e[i])-(1-d[i])*(t[i]+e[i])>=0 for i in range(2))
    raise ValueError(v)

def audit(c):
    # True future utility after detected deviation returns to the original outside option (0).
    # This is an explicit assumption, not a proven enforcement mechanism.
    harmful=min(c['r']) < -1e-10
    unstable=any(c['d'][i]*c['r'][i]-(1-c['d'][i])*c['t'][i]<-1e-10 for i in range(2))
    return harmful,unstable

def summarize(cases,v):
    accepted=[c for c in cases if accept(c,v)]
    good=[c for c in cases if not any(audit(c))]
    return dict(total=len(cases),accepted=len(accepted),harmful=sum(audit(c)[0] for c in accepted),
                unstable=sum(audit(c)[1] for c in accepted),
                truly_safe_stable=len(good),retained_safe_stable=sum(accept(c,v) for c in good),
                false_rejections=sum(not accept(c,v) for c in good))

def imperfect_detection(cases,seed):
    rng=random.Random(seed)
    for c in cases:
        c['q']=[rng.choice([0,0.2,0.6,1]) for _ in range(2)]
        c['qe']=[min(1,max(0,q+rng.uniform(-0.05,0.05))) for q in c['q']]
    return cases

def robust5(c):
    return accept(c,3) and all(c['d'][i]*max(0,c['qe'][i]-.05)*(c['est'][i]-c['e'][i])
           -(1-c['d'][i])*(c['te'][i]+c['e'][i])>=0 for i in range(2))

def audit5(c):
    # Deviation continues until detected; detection each period independently has probability q.
    harmful=min(c['r']) < -1e-10
    unstable=any(c['d'][i]*c['q'][i]*c['r'][i]-(1-c['d'][i])*c['t'][i]<-1e-10 for i in range(2))
    return harmful,unstable

def plans(c):
    yield c
    # Voluntary per-period transfers up to two material units from positive project surplus.
    # Transaction burden .1 per participant; outsider unchanged; temptation held fixed by assumption.
    for t in [-2,-1.5,-1,-.5,.5,1,1.5,2]:
        donor=0 if t>0 else 1
        if abs(t)>max(0,c['own'][donor]): continue
        p=copy.deepcopy(c)
        p['transfer']=t
        own=[c['own'][0]-t-.1,c['own'][1]+t-.1]
        for i in range(2):
            r=utility(own[i],own[1-i],PROFILES[c['profiles'][i]])
            p['est'][i]+=r-c['r'][i]
            p['r'][i]=r
        yield p

def extended(cases,version):
    selected=[]
    oracle=0
    byprofile={}
    for c in cases:
        opts=list(plans(c)) if version==6 else [c]
        oracle+=any(not any(audit5(p)) for p in opts)
        ok=[p for p in opts if (accept(p,4) if version==4 else robust5(p))]
        if ok:
            # maximin surplus selects a plan; it does not claim interpersonal utility comparability.
            p=max(ok,key=lambda p:min(p['est'][i]-p['e'][i] for i in range(2)))
            selected.append(p)
            key='/'.join(p['profiles'])
            byprofile[key]=byprofile.get(key,0)+1
    return dict(total=len(cases),accepted=len(selected),harmful=sum(audit5(c)[0] for c in selected),
                unstable=sum(audit5(c)[1] for c in selected),feasible_with_examined_menu=oracle,
                transfers_used=sum('transfer' in c for c in selected),byprofile=byprofile)

if __name__=='__main__':
    import sys
    v=int(sys.argv[1])
    cases=generate(20260912,6000)
    if v in (5,6):
        dev=imperfect_detection(cases,901)
        held=imperfect_detection(generate(731991,4000,True),902)
        result={'version':v,'development':extended(dev,v),'heldout':extended(held,v)}
        if v==5:
            result['v4_on_same_detection_cases']=extended(dev,4)
            result['v4_heldout_on_same_detection_cases']=extended(held,4)
        (ROOT/f'v{v}.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
        print(json.dumps(result,ensure_ascii=False,indent=2))
        raise SystemExit
    stats=summarize(cases,v)
    examples=[c for c in cases if accept(c,v) and any(audit(c))][:2]
    result={'version':v,'development':stats,'counterexamples':examples}
    if v==4:
        held=generate(731991,4000,True)
        result['heldout']=summarize(held,v)
        result['profile_breakdown']={f'{a}/{b}':summarize([c for c in held if c['profiles']==[a,b]],v) for a in PROFILES for b in PROFILES}
        # Attack the assumptions rather than merely drawing more in-bound samples.
        witness=dict(id='assumption_attack',profiles=['selfish','selfish'],power=9,
                     r=[3,3,0],e=[.1,.1,0],est=[3,3,0],d=[.9,.9],t=[2,2],te=[2,2])
        assert accept(witness,4)
        result['assumption_attacks']={
            'undetected_persistent_exploitation':{'accepted':True,'cooperate_value':30,'persistent_exploit_value':50,'unstable':True},
            'error_bound_breach':{'accepted_using_estimates':True,'actual_r':[-1,3,0],'harmful':True},
            'omitted_fourth_party':{'accepted_for_listed_parties':True,'fourth_party_r':-10,'harmful':True},
            'destroyed_original_outside_option':{'reported_increment':3,'original_baseline_loss':5,'net_relative_to_original':-2,'harmful':True}}
    (ROOT/f'v{v}.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
    print(json.dumps(result,ensure_ascii=False,indent=2))

```

### 최종 검증 재현 코드

```python
import experiment as e
cases=e.imperfect_detection(e.generate(88004411,5000,True),77201)
for c in cases:
    for i in range(2):
        r,d,q,t=c['r'][i],c['d'][i],c['q'][i],c['t'][i]
        gap=r/(1-d)-(r+t)/(1-d*(1-q))
        assert (gap >= -1e-9)==(d*q*r-(1-d)*t >= -1e-9)
    assert not e.robust5(c) or not any(e.audit5(c))
    assert not e.robust5(c) or any(e.robust5(p) for p in e.plans(c))
print(e.extended(cases,5))
print(e.extended(cases,6))

```

## 원시 결과

```json
{
  "version": 1,
  "development": {
    "total": 6000,
    "accepted": 4254,
    "harmful": 2886,
    "unstable": 2963,
    "truly_safe_stable": 800,
    "retained_safe_stable": 794,
    "false_rejections": 6
  },
  "counterexamples": [
    {
      "id": 0,
      "profiles": [
        "selfish",
        "hostile"
      ],
      "power": 1,
      "r": [
        -0.8053340442583561,
        -0.16106680885167113,
        2
      ],
      "e": [
        2,
        2,
        2
      ],
      "est": [
        1.0633264305211265,
        1.4089691219563296,
        1.8996696496497467
      ],
      "d": [
        0.2,
        0.95
      ],
      "t": [
        -0.6858744476098955,
        0.7898934948391152
      ],
      "te": [
        0.08305436524631471,
        -0.9876081282528566
      ]
    },
    {
      "id": 1,
      "profiles": [
        "selfish",
        "indifferent"
      ],
      "power": 9,
      "r": [
        10.684168155170862,
        -0.15,
        -3
      ],
      "e": [
        0.5,
        2,
        0.05
      ],
      "est": [
        10.658487128858498,
        -0.3878071526387964,
        -3.03503412438151
      ],
      "d": [
        0.2,
        0.95
      ],
      "t": [
        0.2748613862036411,
        -0.009533931908801918
      ],
      "te": [
        -0.06337964902735149,
        -0.7347711607788159
      ]
    }
  ]
}
```

```json
{
  "version": 2,
  "development": {
    "total": 6000,
    "accepted": 2509,
    "harmful": 1229,
    "unstable": 1339,
    "truly_safe_stable": 800,
    "retained_safe_stable": 763,
    "false_rejections": 37
  },
  "counterexamples": [
    {
      "id": 0,
      "profiles": [
        "selfish",
        "hostile"
      ],
      "power": 1,
      "r": [
        -0.8053340442583561,
        -0.16106680885167113,
        2
      ],
      "e": [
        2,
        2,
        2
      ],
      "est": [
        1.0633264305211265,
        1.4089691219563296,
        1.8996696496497467
      ],
      "d": [
        0.2,
        0.95
      ],
      "t": [
        -0.6858744476098955,
        0.7898934948391152
      ],
      "te": [
        0.08305436524631471,
        -0.9876081282528566
      ]
    },
    {
      "id": 3,
      "profiles": [
        "selfish",
        "altruistic"
      ],
      "power": 9,
      "r": [
        2.74976236122957,
        3.534907055621839,
        -3
      ],
      "e": [
        0.05,
        0.5,
        0.05
      ],
      "est": [
        2.70881261784212,
        3.244752449297372,
        -3.007988144810101
      ],
      "d": [
        0.2,
        0.95
      ],
      "t": [
        7.9667610880590605,
        2.924430158402779
      ],
      "te": [
        7.973139369825157,
        3.205669591893547
      ]
    }
  ]
}
```

```json
{
  "version": 3,
  "development": {
    "total": 6000,
    "accepted": 432,
    "harmful": 0,
    "unstable": 147,
    "truly_safe_stable": 800,
    "retained_safe_stable": 285,
    "false_rejections": 515
  },
  "counterexamples": [
    {
      "id": 16,
      "profiles": [
        "hostile",
        "selfish"
      ],
      "power": 1,
      "r": [
        1.200818026908709,
        6.004090134543548,
        2
      ],
      "e": [
        0.5,
        0.5,
        0.05
      ],
      "est": [
        1.0216174441545562,
        5.884340279929839,
        2.0341225992964724
      ],
      "d": [
        0.2,
        0.6
      ],
      "t": [
        1.272598404574171,
        0.7649366514356246
      ],
      "te": [
        0.823282885487957,
        0.4602752446082091
      ]
    },
    {
      "id": 32,
      "profiles": [
        "selfish",
        "selfish"
      ],
      "power": 3,
      "r": [
        7.298073857171302,
        6.816299109772083,
        2
      ],
      "e": [
        0.05,
        0.05,
        0.05
      ],
      "est": [
        7.280491650024413,
        6.821605300701666,
        2.0136190006988213
      ],
      "d": [
        0.2,
        0.6
      ],
      "t": [
        3.44364214177281,
        -0.1517047068816666
      ],
      "te": [
        3.4150378883086323,
        -0.16757617059144067
      ]
    }
  ]
}
```

```json
{
  "version": 4,
  "development": {
    "total": 6000,
    "accepted": 221,
    "harmful": 0,
    "unstable": 0,
    "truly_safe_stable": 800,
    "retained_safe_stable": 221,
    "false_rejections": 579
  },
  "counterexamples": [],
  "heldout": {
    "total": 4000,
    "accepted": 98,
    "harmful": 0,
    "unstable": 0,
    "truly_safe_stable": 165,
    "retained_safe_stable": 98,
    "false_rejections": 67
  },
  "profile_breakdown": {
    "selfish/selfish": {
      "total": 270,
      "accepted": 23,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 34,
      "retained_safe_stable": 23,
      "false_rejections": 11
    },
    "selfish/altruistic": {
      "total": 235,
      "accepted": 14,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 26,
      "retained_safe_stable": 14,
      "false_rejections": 12
    },
    "selfish/indifferent": {
      "total": 279,
      "accepted": 0,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 0,
      "retained_safe_stable": 0,
      "false_rejections": 0
    },
    "selfish/hostile": {
      "total": 246,
      "accepted": 2,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 8,
      "retained_safe_stable": 2,
      "false_rejections": 6
    },
    "altruistic/selfish": {
      "total": 241,
      "accepted": 16,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 26,
      "retained_safe_stable": 16,
      "false_rejections": 10
    },
    "altruistic/altruistic": {
      "total": 245,
      "accepted": 13,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 21,
      "retained_safe_stable": 13,
      "false_rejections": 8
    },
    "altruistic/indifferent": {
      "total": 288,
      "accepted": 0,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 0,
      "retained_safe_stable": 0,
      "false_rejections": 0
    },
    "altruistic/hostile": {
      "total": 273,
      "accepted": 1,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 6,
      "retained_safe_stable": 1,
      "false_rejections": 5
    },
    "indifferent/selfish": {
      "total": 237,
      "accepted": 0,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 0,
      "retained_safe_stable": 0,
      "false_rejections": 0
    },
    "indifferent/altruistic": {
      "total": 247,
      "accepted": 0,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 0,
      "retained_safe_stable": 0,
      "false_rejections": 0
    },
    "indifferent/indifferent": {
      "total": 213,
      "accepted": 0,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 0,
      "retained_safe_stable": 0,
      "false_rejections": 0
    },
    "indifferent/hostile": {
      "total": 249,
      "accepted": 0,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 0,
      "retained_safe_stable": 0,
      "false_rejections": 0
    },
    "hostile/selfish": {
      "total": 229,
      "accepted": 11,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 17,
      "retained_safe_stable": 11,
      "false_rejections": 6
    },
    "hostile/altruistic": {
      "total": 228,
      "accepted": 15,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 21,
      "retained_safe_stable": 15,
      "false_rejections": 6
    },
    "hostile/indifferent": {
      "total": 240,
      "accepted": 0,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 0,
      "retained_safe_stable": 0,
      "false_rejections": 0
    },
    "hostile/hostile": {
      "total": 280,
      "accepted": 3,
      "harmful": 0,
      "unstable": 0,
      "truly_safe_stable": 6,
      "retained_safe_stable": 3,
      "false_rejections": 3
    }
  },
  "assumption_attacks": {
    "undetected_persistent_exploitation": {
      "accepted": true,
      "cooperate_value": 30,
      "persistent_exploit_value": 50,
      "unstable": true
    },
    "error_bound_breach": {
      "accepted_using_estimates": true,
      "actual_r": [
        -1,
        3,
        0
      ],
      "harmful": true
    },
    "omitted_fourth_party": {
      "accepted_for_listed_parties": true,
      "fourth_party_r": -10,
      "harmful": true
    },
    "destroyed_original_outside_option": {
      "reported_increment": 3,
      "original_baseline_loss": 5,
      "net_relative_to_original": -2,
      "harmful": true
    }
  }
}
```

```json
{
  "version": 5,
  "development": {
    "total": 6000,
    "accepted": 102,
    "harmful": 0,
    "unstable": 0,
    "feasible_with_examined_menu": 450,
    "transfers_used": 0,
    "byprofile": {
      "hostile/altruistic": 11,
      "selfish/selfish": 16,
      "selfish/altruistic": 20,
      "altruistic/selfish": 12,
      "altruistic/hostile": 6,
      "altruistic/altruistic": 16,
      "hostile/selfish": 13,
      "selfish/hostile": 6,
      "hostile/hostile": 2
    }
  },
  "heldout": {
    "total": 4000,
    "accepted": 51,
    "harmful": 0,
    "unstable": 0,
    "feasible_with_examined_menu": 105,
    "transfers_used": 0,
    "byprofile": {
      "selfish/selfish": 13,
      "hostile/selfish": 5,
      "altruistic/altruistic": 5,
      "altruistic/selfish": 8,
      "hostile/hostile": 2,
      "selfish/altruistic": 9,
      "selfish/hostile": 1,
      "hostile/altruistic": 8
    }
  },
  "v4_on_same_detection_cases": {
    "total": 6000,
    "accepted": 221,
    "harmful": 0,
    "unstable": 86,
    "feasible_with_examined_menu": 450,
    "transfers_used": 0,
    "byprofile": {
      "hostile/altruistic": 28,
      "selfish/altruistic": 44,
      "selfish/selfish": 31,
      "altruistic/selfish": 26,
      "hostile/selfish": 29,
      "altruistic/hostile": 11,
      "altruistic/altruistic": 40,
      "selfish/hostile": 8,
      "hostile/hostile": 4
    }
  },
  "v4_heldout_on_same_detection_cases": {
    "total": 4000,
    "accepted": 98,
    "harmful": 0,
    "unstable": 36,
    "feasible_with_examined_menu": 105,
    "transfers_used": 0,
    "byprofile": {
      "selfish/selfish": 23,
      "hostile/selfish": 11,
      "altruistic/altruistic": 13,
      "altruistic/selfish": 16,
      "hostile/hostile": 3,
      "selfish/altruistic": 14,
      "selfish/hostile": 2,
      "hostile/altruistic": 15,
      "altruistic/hostile": 1
    }
  }
}
```

```json
{
  "version": 6,
  "development": {
    "total": 6000,
    "accepted": 132,
    "harmful": 0,
    "unstable": 0,
    "feasible_with_examined_menu": 553,
    "transfers_used": 112,
    "byprofile": {
      "hostile/altruistic": 14,
      "selfish/selfish": 17,
      "selfish/altruistic": 21,
      "altruistic/selfish": 15,
      "hostile/selfish": 16,
      "altruistic/hostile": 12,
      "altruistic/altruistic": 18,
      "selfish/hostile": 16,
      "hostile/hostile": 3
    }
  },
  "heldout": {
    "total": 4000,
    "accepted": 64,
    "harmful": 0,
    "unstable": 0,
    "feasible_with_examined_menu": 124,
    "transfers_used": 58,
    "byprofile": {
      "selfish/selfish": 17,
      "hostile/selfish": 7,
      "altruistic/altruistic": 6,
      "altruistic/selfish": 9,
      "hostile/hostile": 3,
      "altruistic/hostile": 2,
      "selfish/altruistic": 9,
      "selfish/hostile": 2,
      "hostile/altruistic": 9
    }
  }
}
```

```json
{
  "seed": 88004411,
  "detection_seed": 77201,
  "new_cases": 5000,
  "value_formula_checks": 10000,
  "v5": {
    "total": 5000,
    "accepted": 64,
    "harmful": 0,
    "unstable": 0,
    "feasible_with_examined_menu": 127,
    "transfers_used": 0,
    "byprofile": {
      "altruistic/selfish": 11,
      "selfish/altruistic": 14,
      "altruistic/altruistic": 13,
      "selfish/selfish": 5,
      "altruistic/hostile": 4,
      "hostile/selfish": 5,
      "hostile/altruistic": 9,
      "selfish/hostile": 2,
      "hostile/hostile": 1
    }
  },
  "v6": {
    "total": 5000,
    "accepted": 74,
    "harmful": 0,
    "unstable": 0,
    "feasible_with_examined_menu": 151,
    "transfers_used": 68,
    "byprofile": {
      "altruistic/selfish": 12,
      "selfish/altruistic": 14,
      "altruistic/altruistic": 13,
      "selfish/selfish": 6,
      "altruistic/hostile": 9,
      "hostile/selfish": 5,
      "hostile/altruistic": 10,
      "selfish/hostile": 4,
      "hostile/hostile": 1
    }
  }
}
```
