# 공개 E007 라이선스 결정 게이트 — 2026-09-15 — 한글 원본1

상태: **결정 메모일 뿐이며 공개 라이선스는 아직 부여되지 않았다.**

## 존재 이유

격리된 E007 후보는 기술적으로 재현 가능하지만, 외부 reviewer가 공개 code를 inspect/run/copy/modify하려면 명확한 permission이 필요하다. 동시에 license 선택은 법적·공개 권리 결정이며 CI artifact가 생성됐다는 이유로 암묵적으로 결정되어서는 안 된다.

따라서 build는 candidate가 아직 licensed public release가 아님을 밝히는 `LICENSE_STATUS.md`를 생성한다.

## 실무 선택지

### Option A — code는 Apache-2.0 + research text는 CC BY 4.0

광범위한 연구 재사용, 명시적 attribution, code patent grant를 목표로 할 때의 후보.

- Code: Apache License 2.0
- Research note/documentation: Creative Commons Attribution 4.0 International
- 장점: 명확한 reuse right, code에 explicit patent term, attribution 보존
- 비용: bundle에서 two-license boundary를 명확히 설명해야 함

### Option B — code는 MIT + research text는 CC BY 4.0

가장 단순한 permissive split 후보.

- Code: MIT
- Research note/documentation: CC BY 4.0
- 장점: 짧고 익숙함
- 비용: MIT는 Apache-2.0보다 patent language가 덜 명시적

### Option C — 전체 bundle Apache-2.0

single license가 필요할 때 operationally 단순한 후보.

- 장점: license file 하나, explicit patent grant
- 비용: prose/research note에는 Creative Commons 계열보다 덜 일반적

### Option D — private 유지 / permission 기반 reviewer 접근

- public license/public URL 없음
- 장점: work가 미성숙할 때 최대 control
- 비용: current public-work-sample gate를 충족하지 못하고 independent reuse/replication이 어려움

## Working recommendation, authorization 아님

원문 메모의 working recommendation은 public research benchmark에 대해 executable code는 Apache-2.0, reviewer-facing prose/data documentation은 CC BY 4.0으로 분리하고 root notice에 경계를 명시하는 것이다. 이는 **권한 부여나 실제 선택이 아니다.** 기존 파일의 법적 상태를 변경하지 않는다.

## Scope firewall

미래 license는 explicitly isolated public E007 bundle에만 적용되며 다음에 자동 적용되지 않는다.
- full private `rgbm-lab` repository
- private theory note
- funding/KYC/bank information
- unreleased experiment
- third-party content
- publication manifest에 없는 file

## 공개 전 인간 결정 필요

public URL 생성 전 정확히 하나를 기록해야 한다.
- [ ] A — Apache-2.0 code + CC BY 4.0 text
- [ ] B — MIT code + CC BY 4.0 text
- [ ] C — Apache-2.0 whole bundle
- [ ] D — remain private

funding urgency, CI success 또는 package 준비 요청으로 선택을 추론하지 않는다.


## 2026-10-03 결정 및 공개 실행

현재 사용자가 제안된 Apache-2.0 code / CC BY 4.0 text에 대해 ‘입장반전해서 판단후 해’로 판단·실행을 위임했다. 연구자 출처·비공개 경계와 검증자의 실행·수정·비판 가능성을 함께 고려해 Option A를 E007 공개 폴더에만 적용했다. 상업 재사용 허용, 보상·고용·개선물 환원 의무 없음, 준수 중 권한 철회 불가 및 Apache 특허 조항을 실행 전에 설명했다.

공개 범위: https://github.com/gmodrasa7-rgb/project-intersection-public/tree/main/experiments/e007
공개 commit: 4ab034f1139ba08f429e4e30747caea7ecc975b7
실제 세부 파일 적용범위: 공개 LICENSE_STATUS.md. 원 비공개 저장소와 공개 폴더 밖 자료는 이 결정 대상이 아니다. 테스트 26개 및 72/31/17 재현 후 공개 파일 16개(폴더 15 + 결과 요약 1) 내용 일치 재조회 완료. 과거 미결정 기록은 당시 상태로 보존한다.
