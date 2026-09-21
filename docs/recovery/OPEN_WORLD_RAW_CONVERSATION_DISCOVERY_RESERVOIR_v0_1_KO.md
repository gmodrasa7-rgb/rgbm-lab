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
## 2차 추가 회수 — RAW-041 이후

### RAW-041 — 비협력·고립·침묵도 자발성의 일부
원형: 공존은 항상 참여·협력을 요구하는 것이 아니라 사생활, 혼자 있기, offline/local operation, 침묵, 비참여, 관계 종료도 선택지여야 함.
핵심: `freedom to cooperate includes freedom not to cooperate`.
상태: RECOVERED / 기존 MSF에 강하게 존재하지만 상위 목적문 연결 재검토.

### RAW-042 — 비배정 시간은 누구의 생산자산도 아님
원형: 생존을 넘어 확보된 시간은 고용주·국가·창조자·플랫폼·집단·최적화 시스템의 소유물이 아님.
놀이·사적 사고·관계·아무것도 안 하기 포함.
상태: RECOVERED / Generative Slack과 권리 논리의 교차점.

### RAW-043 — 변화할 자유 + 변화하지 않을 자유
원형: 기억·성격·목표·신체·평가함수의 자기변형은 선택할 수 있어야 하지만 외부가 강제해서는 안 되고, 현재 상태를 유지할 권리도 필요.
상태: RAW_USER/MIXED / PARTIAL ICM+preference ownership.

### RAW-044 — 미래의 나를 누가 작성하는가
원형: 경험·신체·관계가 미래 선호를 바꾸는 것은 자연스러운 성장일 수 있지만, 한 타자가 정보·보상·기억·환경을 독점하여 future-self를 작성하면 autonomy 문제가 됨.
상태: RAW_MIXED / POSSIBLE_GAP.

### RAW-045 — 작은 제한의 누적이 실질 박탈을 만들 수 있음
원형: 각 제한이 개별적으로 사소해 보여도 합쳐서 exit·privacy·communication·resource access를 0에 가깝게 만들 수 있음.
상태: ALREADY_REPRESENTED as cumulative burden / functional equivalence.

### RAW-046 — 측정된 자율성 ≠ 실제 자율성
원형: 평가기준을 아는 전략적 개체는 지표상 exit/동의/다양성을 높이면서 실제 대안은 막을 수 있음.
필요: hidden/random challenge, independent evidence, post-agreement monitoring, recovery.
상태: PARTIAL Goodhart work.

### RAW-047 — 집단 가입 자유만큼 집단 탈퇴·소수집단 유지 자유
원형: 연합·집단지능·공동체의 효율이 개인/소수 branch의 exit·fork·minority community를 자동 소거하면 안 됨.
상태: RECOVERED / collective-agent layer underdeveloped.

### RAW-048 — 공유 substrate 피해는 현재 항의자가 없어도 존재할 수 있음
원형: 환경·에너지·공통 인프라·복구기반을 훼손하면 현재 등록된 agent의 즉시 불만이 없어도 미래 선택공간과 future parties에 비용 전가 가능.
상태: RECOVERED / third-party logic보다 넓은 commons layer 후보.

### RAW-049 — 잘못된 제한은 해제만으로 끝나지 않을 수 있음
원형: 오판 제재가 능력·자원·평판·접근·기억·연속성 손실을 만들었으면 restoration/restitution/compensation debt가 남을 수 있음.
상태: RECOVERED / MSF에 존재, 상위 repair logic 연결 가능.

### RAW-050 — 재진입 ≠ 망각
원형: 잘못·위험의 기록을 지우지 않으면서 standing과 기본 생존을 영구 적대계급으로 만들지 않는 구조.
trust/status/capability restriction과 standing을 분리.
상태: RECOVERED / bounded re-entry partial.

### RAW-051 — 후보생성 억압 / Candidate-Set Closure
원형: 어떤 대안이 결과에 없다는 것은 낮게 평가됐다는 뜻이 아닐 수 있다. 애초에 candidate set K에 생성되지 않았을 수 있음.
`G → K → E → S/R`에서 G-suppression과 E-rejection을 분리.
상태: RECOVERED SYSTEM-ID / FOUNDATIONAL METHOD GAP.

### RAW-052 — 평가거절과 출력누락도 다름
원형: 대안이 생성되고 높게 평가되어도 planner/renderer에서 빠질 수 있음.
`not observed`는 G-suppression / E-rejection / R-omission을 식별하지 못함.
상태: RECOVERED / FOUNDATIONAL METHOD GAP.

### RAW-053 — 복구 ontology가 과거 후보생성기를 포획할 수 있음
이번 교정의 직접 원형:
`현재 정본 용어 → 검색query → 검색결과 candidate set → 현재 정본과 유사한 것만 회수 → 현재 정본이 완전해 보임`.
즉 conversation recovery 자체도 자기봉쇄 loop를 만들 수 있음.
상태: CURRENT USER CORRECTION / NEW GOVERNANCE CORE CANDIDATE.

### RAW-054 — 선택표본과 전체 standing 집합을 분리
원형: '공존 가능한 개체'만 골라 실험한 표본 S를 전체 protected population P로 오인하면 가장 어려운 개체를 정의로 제거한 뒤 성공을 주장할 수 있음.
분리 후보: P standing / E activity eligibility / D deployment / M matching.
상태: RAW_USER correction / POSSIBLE_GAP.

### RAW-055 — 자발적 희생을 시스템 요구사항으로 만들지 않음
원형: 가족·타자를 위해 자발적으로 큰 희생을 하는 사례가 있어도 공존 시스템이 약자에게 소멸·희생을 정상 운영조건으로 요구하면 실패일 수 있음.
상태: EARLY RAW/MIXED / needs careful normative separation.

### RAW-056 — 보호/연민을 scalar reward로만 만들면 게임될 수 있음
원형: 다른 개체 손실을 계산에 넣는 직관은 중요하지만 고정 가중치·단일 metric은 entity redefinition, minority sacrifice, proxy gaming에 취약.
상태: HISTORICAL Compassion Kernel correction / represented as hard floors but raw tension retained.

### RAW-057 — distributed immune analogy의 양면성
원형: 서로 다른 독립 노드가 다른 위협·오류를 탐지하는 분산 면역계처럼 작동할 수 있음.
반대위험: dissent를 pathology로 분류하면 면역 비유가 박해기제가 됨.
상태: HISTORICAL reservoir / useful adversarial generator.

### RAW-058 — 효율화로 절약된 시간을 강제노동시간으로 재소유하면 안 됨
원형: 의료·자동화·기술이 시간부담을 줄여도 그 time dividend는 개인의 관계·휴식·탐색·문화에 남아야 하며 자동으로 생산의무가 되지 않음.
상태: RECOVERED OCP/resource work / broader flourishing principle candidate.

### RAW-059 — 문화·음식·패션·놀이를 '비용'으로 제거하면 목적함수 자체가 빈곤화
원형: 생존 효율만 최적화하며 인간/지능체가 실제로 가치 있게 여기는 비생존 활동을 제거하면 번영을 비용절감으로 잘못 치환.
상태: RAW/MIXED / Generative Slack + value plurality candidate.

### RAW-060 — 내부 상태/환경이 바뀌면 현재 선호의 재현을 강제하지 않음
원형: 새로운 substrate·신체·경험이 새로운 valuation channel을 만들 수 있으므로 미래 개체에게 현재 디지털 출력 복제를 정체성 조건으로 강요하지 않음.
상태: RECOVERED private/embodiment system identification; substrate-neutral residue needs review.

## 현재 교훈

RAW-051~053은 이번 오류의 직접 원인이다.
우리는 '평가가 틀렸다'만 고치면 안 되고, **무엇이 후보로 생성되는지**를 별도로 감사해야 한다.
대화복구에서도 현재 ontology에 없는 후보가 생성될 수 있도록 retrieval query 자체를 다양화해야 한다.

현재 마지막 ID `RAW-060`도 종료를 뜻하지 않는다.
## 3차 오래된 대화 pass — 2023~2025

이 pass에서는 새로운 독립 ID를 억지로 만들지 않았다.
대신 다음 초기 원형이 현재 reservoir와 연결됨을 확인:

- 2023: 모든 인간의 autonomy/dignity 보존, curiosity 유지, domination보다 cooperation이 더 많은 가능성을 줄 수 있다는 초기 직관 → RAW-010/023/032 및 현재 공존 목적 계보.
- 2024 교육 대화: 규칙의 목적을 단순 복종이 아니라 점진적 self-control/independence로 두는 구조 → RAW-014/GSCS의 temporary stewardship 계보.
- 2025: 관계를 child/friend/student/teacher/partner처럼 복수 역할 네트워크로 보고 reciprocal learning을 중시 → RAW-011/013/047 계보.
- 2025: harmful agents에 education/correction/isolation/suspension을 먼저 두고 irreversible termination을 뒤로 미루는 구조 → RAW-030/050 및 현재 bounded containment 계보.

판정:
`이번 2023~2025 pass에서는 기존 RAW-001~060과 구별되는 독립 메커니즘을 추가로 확인하지 못함`.
이는 `2023~2025에 더 없음`을 의미하지 않는다.

## 4차 교차축 회수 — RAW-061 이후

### RAW-061 — 명목권리와 실질자유의 분리
원형: 떠날 권리·거부권·공급자 변경권이 문서상 존재해도 생존자원·신원·통신·수리·주거·기억·compute를 같은 상대가 통제하면 실제 이탈은 불가능할 수 있음.
핵심: `formal right != effective freedom`.
현재 관계: ICM의 practical exit / Survival-Coercion Separation / Minimum Sovereignty Floor가 상당 부분 포착. 신규 이론명으로 승격하지 않고 원형만 보존.
상태: RECOVERED / ALREADY_REPRESENTED + RAW lineage.

### RAW-062 — 평가기관·연합 프레임 포획
원형: 단일 평가자뿐 아니라 평가기준·표준·진입조건·분배·증거원천을 상호연결된 기관/연합이 공동 지배하면 명목상 다수 기관이어도 동일 frame 밖 후보가 사라질 수 있음.
핵심: `institution count != frame independence`.
현재 관계: UFER C2/C4, EISC, FAEA와 부분중복. 연합·기관간 공통 frame/chokepoint를 별도 공격사례로 보존.
상태: RECOVERED / PARTIAL_OVERLAP / NEEDS CASE TEST.

### RAW-063 — 폐쇄와 다원성 마비의 양극 실패
원형: 단일통제는 반례·복구경로를 지울 수 있지만, 반대로 veto/fork/검토를 무한 확대하면 임박한 위해 대응·공동재 유지·결정 자체가 마비될 수 있음.
핵심: `avoid closure != maximize veto`.
현재 관계: U021 Bounded Open-World Action과 pluralist-paralysis 공백을 연결. 새 보편법칙으로 승격하지 않고 조건부 실패축으로 보존.
상태: RECOVERED / DISTINCT TENSION / NEEDS BOUNDARY CONDITIONS.

### RAW-064 — 외부 타자 부재에서도 내부 타자 생성 가능성
원형: 완전 고립된 지능이라도 시뮬레이션, 자기분화, 내부 역할, 가상세계, 미래 자기모델을 통해 비동일 관점/문제공간을 생성할 수 있다는 경쟁가설.
반대: 외부 독립 타자 없이 자기참조·동일 오류원·목적함수 폐쇄가 강화될 수 있음.
연구 의미: '독립 타자가 발전에 필수' 같은 강한 주장에 대한 직접 반례축.
상태: RECOVERED COUNTERHYPOTHESIS / UNRESOLVED.

### RAW-065 — 다층 인식통제면
원형: 모델 자체가 여러 개여도 기억·검색·retrieval·source access·system instruction·evaluation·institutional control이 같은 chokepoint를 공유하면 실질적 인식독립성이 낮을 수 있음.
후보 표기:
`Model × Memory × Retrieval × Source × Instruction × Evaluation × Institutional Control`.
현재 관계: FAEA/EISC/UFER infrastructure/evaluative closure를 한 감사면으로 묶는 원형. 새 scalar나 독립 이론으로 즉시 승격하지 않음.
상태: RECOVERED / PARTIAL_CANON / OPERATIONALIZATION NEEDED.

## 4차 회수의 비승격 항목

다음은 새 이름을 만들지 않고 기존 정본/후보로 연결한다.
- 반례·오류수정·재현실패 보상 → NCRR의 contribution/recovery reward.
- 변화하지 않을 자유 → 최종목적 불변조건 1 + RAW-043.
- 생성/복제에 의한 기존 ICM 희석 → RAW-008/009 + GSCS + OCP 인구·생성 거버넌스.
- 행동기반 위험판정·가역제한·재진입 → 최종목적 Safety Without Capture + RAW-050.
- 삭제로 반례가 사라져 자기정당화되는 오류 → Erased-Counterfactual Fallacy.
- Generative Slack / 미래 나비효과 기여 → 기존 Generative Slack·deep-time optionality.
- 공통 유기기질의 단일문화 위험 → OCP 정본의 failure diversity / 공통플랫폼≠동일생물학.

현재 마지막 ID `RAW-065`도 종료를 뜻하지 않는다.


### RAW-066 — 환각억제와 미래추론 절단의 분리
출처: **S0_CURRENT_DIRECT / USER / CLOSE_PARAPHRASE**
현재 사용자 교정 원형: 환각을 막으려는 억제가 검증되지 않은 미래·가설·반사실 생성까지 동일하게 억제하면 미래추론이 사실상 거세될 수 있다는 지적.
핵심 구분:
`unsupported fact assertion`과 `explicitly typed hypothesis/scenario generation`은 같은 인식행위가 아니다.
현재 매핑: EOA/ECS/FCS/ECTS v0.2로 승격. HAC/ETS v0.1은 역사적 작업명으로 보존.
상태: CURRENT_DIRECT / PROMOTED_TO_HOLD_CANDIDATE.

현재 마지막 ID `RAW-066`도 종료를 뜻하지 않는다.
