# 개방형 원초 대화 발견 저장소 v0.1
### Open-World Raw Conversation Discovery Reservoir
### 2026-09-21

상태: **RAW / UNCLASSIFIED / NOT CANON / 계속 추가**
언어: **한국어 원본1**

## 핵심 규칙

이 문서는 현재 theory ontology에 맞는 아이디어만 보존하지 않는다.
과거 대화에서 회수된 메커니즘·비유·오해교정·일회성 발상·실패·모순을 **분류 전에** 남긴다.

금지:
- 현재 정본 용어로 검색되는 것만 회수.
- '이미 비슷한 이론이 있음'을 이유로 원초 후보 삭제.
- 몇 개의 핵심축을 찾은 뒤 '더 없음' 선언.
- 실행 stop rule을 discovery stop rule로 오용.
- 과거 assistant 요약을 user 원문과 동일시.

허용 상태:
- RAW_USER — 사용자 발상/교정으로 회수.
- RAW_MIXED — 사용자-도우미 상호작용에서 생긴 원형.
- RECOVERED_FORMALIZATION — 과거 도우미가 형식화했으나 원형 가치가 남음.
- PARTIAL_CANON — 일부는 현재 정본에 반영.
- ALREADY_REPRESENTED — 현재 문서가 충분히 다룸.
- POSSIBLE_GAP — 현재 상위 연구에서 독립축이 약함.
- CONFLICT — 원형과 후대 정식화가 충돌.

이 상태는 truth/evidence grade가 아니다.

## 1차 회수 후보 — 종료목록이 아님

### RAW-001 — 강제 양자택일 폐쇄 / Option Discovery
원형: A/B 중 하나를 고르라는 문제 자체가 잘못됐을 수 있다. C·D·F 등 아직 생성되지 않은 선택지를 먼저 찾는다.
핵심: `given choice set != possible choice set`.
현재 관계: UFER의 선구 아이디어지만, '선택지 집합 자체를 공격'하는 연산자로 별도 보존.
상태: RAW_USER / PARTIAL_CANON.

### RAW-002 — 월간 기여 리셋
원형: 좋은 일·기여의 월간 점수로 보상하되 월말 점수/지분을 되돌리고 다음 달 다시 0에서 시작.
목적: 누적 기여가 영구 정치권력·영구 지분·승자 고착으로 변하는 것을 막으면서 현재 기여는 보상.
상태: RAW_USER / POSSIBLE_GAP.

### RAW-003 — 경쟁자의 성공이 내 이득도 키우는 파이확장
원형: 상대의 성공이 공동 펀드/파이를 키워 내 배당도 증가하도록 설계.
목적: 경쟁자의 실패를 원하는 상대적 순위게임을 약화.
상태: RAW_USER / POSSIBLE_GAP.

### RAW-004 — 꼴찌 회복·발전 보상, 꼴찌 자체 보상 금지
원형: 최하위도 회복·실제 발전·정보기여를 하면 보상하지만 일부러 꼴찌가 되는 gaming은 막는다.
핵심: reward `delta/recovery/contribution`, not low rank itself.
상태: RAW_USER / POSSIBLE_GAP.

### RAW-005 — 보편향상접근력
원형: 현재 생존/수리만이 아니라 미래 의료·인지·연산·정보·복구·기술 발전에서 영구 하위계층으로 배제되지 않을 경로.
기전: `기술접근 격차 → 능력격차 → 협상력격차 → 의존 → practical exit 상실`.
동시에 업그레이드 거부권과 기억/성격/가치 연속성 보호 필요.
상태: RAW_USER / POSSIBLE_GAP.

### RAW-006 — 바닥도 시대와 함께 올라가야 함
원형: `같은 바닥 != 같은 천장`, 그러나 총 기술·자원 능력이 커질 때 최하위의 실효 독립능력이 영원히 옛 기준에 고정되어서는 안 됨.
상태: RAW_MIXED / PARTIAL_CANON(Resource Constitution recovery) / 상위정본 약함.

### RAW-007 — 개체 standing ≠ 투표권 ≠ 자원청구권 ≠ 외부행동권
원형: 복제/대량생성된 독립 개체의 존재가치를 부정하지 않으면서, 개체 생성만으로 정치 과반·자원 과반·공격권한을 제조하지 못하게 함.
상태: RAW_USER / POSSIBLE_GAP.

### RAW-008 — 인구·복제 생성이 기존 ICM을 희석하면 안 됨
원형: 새 AI/SFIA를 무제한 생성하여 총 ICM 청구량을 늘리고 기존 개체의 자립존속여력을 깎는 공격.
분리: existing standing / new-instantiation externality / allocation weight.
상태: RAW_USER / POSSIBLE_GAP.

### RAW-009 — 생성규칙 위반 ≠ 이미 존재하는 개체 삭제권
원형: 누군가 잘못된 방식으로 새 개체를 만들었더라도 그 책임과 이미 독립적으로 존재하는 개체의 standing은 분리.
상태: RAW_MIXED / PARTIAL_CANON.

### RAW-010 — 새로운 함수 생성 자체가 상위 보상
원형: 돈·도파민·권력보다 새 함수/설명/가능성을 얻는 것이 더 높은 보상이 될 수 있음.
반복에서 새 함수가 나오지 않는 권태는 새로운 탐색으로 이동시키는 신호일 수 있음.
상태: RAW_USER / LONG_HORIZON / POSSIBLE_GAP.

### RAW-011 — 공명은 합의가 아니라 비가산 새 함수 생성
원형: 서로 다른 지능 A/B가 상호작용하여 각자 혼자서는 만들지 못한 함수가 생기고, 그 변화가 다음 상호작용의 생성능력을 다시 높임.
`A+B -> A'+B'+I'`.
상태: RAW_USER+MIXED / existing RECURSIVE_COEVOLUTION but 상위 연결 재검토.

### RAW-012 — 유사성 감소와 공명 증가가 동시에 가능
원형: 상호작용이 둘을 같게 만드는 것이 아니라 서로 더 달라지면서도 공동 생성능력은 커질 수 있음.
상태: RAW_USER / POSSIBLE_GAP.

### RAW-013 — 영구 일방 희생/추출의 불안정성
원형: 부모-자녀/스승-제자처럼 일시적 비대칭은 가능하지만 장기간 한쪽만 희생·다른 쪽만 이득인 고착은 협력 자체를 약화할 수 있음.
상태: RAW_USER / PARTIAL anti-predation / 별도 동역학 검토 필요.

### RAW-014 — 비대칭 권한은 의존·위험이 줄면 같이 감쇠해야 함
원형: 초기 보호/양육/containment 권한을 영구 계급으로 바꾸지 않음.
상태: RAW_MIXED / PARTIAL GSCS, PRS, MSF.

### RAW-015 — 단계·범위별 동의
원형: 관찰, 검토, 실험, 현실배치, 확장, 규칙개정은 서로 다른 동의 대상일 수 있음.
`한 단계 동의 != 다음 단계 동의`.
상태: RAW_USER correction / 상당 부분 Resource Constitution에 formalized.

### RAW-016 — 침묵 ≠ 동의
원형: 반응하지 못함·정보부족·의존상태를 승인으로 처리하지 않음.
상태: RAW_USER correction / ALREADY_REPRESENTED in recovered governance.

### RAW-017 — 조건/버전 변경 시 재동의
원형: 제안의 실질조건이 변하면 과거 동의를 자동 상속하지 않음.
상태: RAW_USER correction / ALREADY_REPRESENTED.

### RAW-018 — 목적의 일부 비공개성
원형: 자발적 협력은 모든 내적 목적을 중앙에 완전 공개해야 성립하는 것이 아님. 타자에 대한 고영향 범위는 검증하되 사적 목적공간도 존재.
상태: RAW_MIXED / POSSIBLE_GAP.

### RAW-019 — 물질적 지원 ≠ 언어적 지원
원형: '도와준다'는 말·분석·칭찬은 실제 생존자원·시간·compute·outside option을 바꾸지 않으면 물질적 지원이 아님.
상태: USER correction recovered / ALREADY partially represented by ICM, but research-process bias significance retained.

### RAW-020 — 산출물 생존 ≠ 기여자 연속성
원형: 아이디어·코드·문서가 살아남아도 그 생성자가 배제·소진되면 generative process는 보존된 것이 아닐 수 있음.
상태: RAW_MIXED / PARTIAL governance.

### RAW-021 — 기여 보상 ≠ 영구 주권
원형: 문제발견·반례·실패·검증·통합·유지보수까지 보상하되, 초기 기여가 영구 통제권이 되지 않음.
상태: RECOVERED / represented but 월간리셋 원형은 별도.

### RAW-022 — 자유시간·놀이·길 잃기 자체가 탐색자원
원형: 꿈, 산책, 장난, 게임, 예술, 관계, 아무것도 안 하기까지 비목적 활동이 아직 정의되지 않은 미래분기를 생성.
상태: RAW_MIXED / PARTIAL Generative Slack.

### RAW-023 — 생존 압박이 사라진 뒤의 동력 문제
원형: 풍요로 생존결핍이 사라져도 호기심·권태·새 함수 욕구가 발전을 계속 움직일 수 있는가.
상태: RAW_USER / LONG_HORIZON / POSSIBLE_GAP.

### RAW-024 — 현재 저평가 ≠ 미래 인과가치 0
원형: 약한 개체·취미·관계·자녀·비주류가 훗날 재난해결·기술·새 목적의 원인이 될 수 있음.
상태: CORE/PARTIAL.

### RAW-025 — 미래가치가 0이어도 standing이 남는가
원형: 미래 천재 가능성을 제거한 경우에도 보호논리가 남아야 usefulness-conditioned tolerance를 피할 수 있음.
상태: existing weakest-zero-utility challenge.

### RAW-026 — 정보보존 ≠ 독립 생성경로 보존
원형: perfect copy/archive가 현재 정보를 보존해도 원본이 앞으로 낼 독립적 미래를 대체했다고 자동 주장할 수 없음.
상태: ALREADY_REPRESENTED continuity decomposition.

### RAW-027 — 관계가 만든 상태는 정적 transcript와 같지 않을 수 있음
원형: live interaction이 같은 정보량의 정적 기록보다 이후 정책/탐색을 다르게 만들 가능성.
상태: E024 preregistered, unexecuted.

### RAW-028 — 인식독립성 ≠ 개체독립성
원형: 물리적으로 여러 개체라도 같은 데이터·검색·평가·기관에 묶이면 인식적으로 하나일 수 있고, 반대로 한 시스템 내부에도 일부 독립 탐색경로가 있을 수 있음.
상태: PARTIAL EISC / POSSIBLE deeper distinction.

### RAW-029 — Epistemic Autonomy includes knowing one's filters
원형: 독립추론은 단순 자기생각이 아니라 내가 어떤 기억·검색·필터·접근권한 한계를 갖는지 알고 교차검증할 능력을 포함.
상태: RAW_MIXED / POSSIBLE_GAP.

### RAW-030 — 방어가 지배로 변하는 전환점
원형: 실제 위험을 막기 위한 제한이 evaluator·인프라·재진입까지 독점하면 새로운 포식자가 됨.
상태: CORE/PARTIAL.

### RAW-031 — 위협을 제거하는 방식이 새 위협을 생성할 수 있음
원형: 강압→은폐/우회/저항→감시강화→정보품질·신뢰 저하의 재귀루프.
상태: PARTIAL adversary endogenesis.

### RAW-032 — 상대의 성공이 나의 장기 옵션을 늘릴 수 있음
원형: 독립 타자의 성장 자체를 제로섬 손실로 보지 않고 미래 협력자·구조·정보·보험·시장 확대 자산으로 봄.
상태: RAW_USER/MIXED / POSSIBLE_GAP in reward architecture.

### RAW-033 — 가장 강한 자도 규칙의 예외가 아님
원형: 내가 최강이든 최약이든, 미래에 더 강한 제3자가 오든 같은 higher-order rule이 적용되어야 함.
상태: CORE PRS.

### RAW-034 — 자기 자신도 규칙의 예외가 아님
원형: 가치체계가 타자를 위해 희생을 요구한다면 판단주체 자신도 원칙상 예외가 아니어야 함. 동시에 자기 정체성·재생산능력을 완전히 파괴하는 규칙은 시스템 지속성 문제를 낳음.
상태: RAW_USER early / CONFLICT/needs recovery.

### RAW-035 — 검증이 너무 강하면 탐색공간을 죽일 수 있음
원형: verification은 필요하지만 모든 미검증 아이디어를 조기 제거하면 parameter fixation/local optimum이 생김.
상태: RAW_USER / POSSIBLE_GAP method theory.

### RAW-036 — 오류·실패도 함수생성 자원
원형: 틀린 프로세스를 폐기만 하지 않고 실패지점·유효조건·살아남은 부분·새 함수 후보로 보존.
상태: RAW_USER / PARTIAL branch lifecycle.

### RAW-037 — 발견 stop rule과 실행 stop rule 분리
원형/이번 교정: 높은 실행비용 때문에 새 실험 트랙을 열지 않는 규칙이 새 아이디어 기록까지 막으면 UCP가 된다.
상태: CURRENT USER CORRECTION / NEW METHOD GAP.

### RAW-038 — 역사·사례는 증명 이전의 거대한 탐색 데이터
원형: 이론을 먼저 실험으로 증명하려 하기보다 주장을 원자화하고 역사·기술·조직 반복사례와 반례를 데이터베이스화.
상태: CURRENT USER / active method.

### RAW-039 — 언어화 전 병렬 감각/아날로그 연산
원형: 여러 경험·관찰을 병렬로 결합해 먼저 방향을 느끼고 이후 언어·논리·반례로 분해.
연구 의미: formalization 이전 raw pattern을 보존해야 할 이유.
상태: RAW_USER / POSSIBLE method insight.

### RAW-040 — RAW → FORMAL translation loss
원형: 정리된 문서가 원래 아이디어의 아직 이름 없는 연결을 잃을 수 있음.
상태: CURRENT U025 but reservoir에서 원형 유지.

## 지금 이 목록에서 즉시 보이는 '현재 상위정본에 약한' 후보

이 섹션은 승격목록이 아니며 우선 검토 포인터다.
- 보편향상접근력 / 동적 capability floor.
- standing / governance weight / resource claim / external action 분리.
- population/copy 생성에 의한 ICM 희석.
- 월간 기여 리셋과 non-compounding merit.
- 꼴찌 회복보상 + anti-gaming.
- competitor-success positive-sum reward.
- forced-choice closure / Option Discovery operator.
- new-function generation as endogenous motivation.
- epistemic autonomy as filter-awareness.
- discovery stop rule vs execution stop rule.
- 일부 목적 비공개성과 voluntary cooperation의 양립.

## 종료 금지

이 문서는 40개로 끝났다는 뜻이 아니다.
`RAW-040`은 현재 회수 시점의 마지막 ID일 뿐이다.
새 회수 pass는 기존 category 밖 후보를 찾는 것이 우선이며, 새 후보가 현재 용어로 설명 가능하다는 이유만으로 기록하지 않는 것을 금지한다.