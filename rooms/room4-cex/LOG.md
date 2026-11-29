# room4-cex LOG

## 2026-11-29 23:02 KST — 4번 방 첫 커밋: 코드·보고서·보조정리 초안·결과 데이터
- 한 일: ~/gapafford_cex의 코드 58개, REPORT.md(1~12부), lemma_drafts.md, 결과 데이터(results.jsonl, logs, witness)를 rooms/room4-cex/로 옮기고 STATUS.md를 작성.
- 바뀐 등급: Lemma EP·P5·Q4·LB·BFZ·DD-k·AP-6·GP는 PROVED-HUMAN, M=8·12 4블록 충돌은 FINITE-UNSAT, 존재 보조정리는 CONJECTURE, 다수팀 Θ(M)·B2 비둘기집·COVER-2·Lemma MJ 초안·DD-k 단독 판정기는 RETRACTED로 기록.
- 남은 일: 존재 보조정리의 구조적 증명, M=8·12 UNSAT의 DRUP 인증, 구멍 포함 전수 판정(STATUS §6).

## 2026-11-29 23:40 KST — PM 2회차: Theorem C 색칠 교차 시험, L-DOUBLE-DUTY 가격 판정, TC-L5, 경로 상대화
- 한 일:
  - 3번 방 생성 논리(det34 기반 + 회전 구멍)를 `code/theoremC_gen.py`로 옮겼다.
  - ε = 1/10, φ 10개 × M=8·16·32를 판정해 30/30 UNSAT(증명서 분류: P5 6, P5 퇴화 2, L5 1, 새 패턴 21)을 얻었다.
  - 가정 밖 ε = min(0.9, 6/t)도 비교용으로 돌렸다.
  - 절제(WMD만 SAT, 단일 사용만 UNSAT)와 최소 double duty 수(M=16에서 46~50)를 정확히 쟀다.
  - Kasel notes/79 §1 L-DOUBLE-DUTY 원문을 확인해 STATUS §8에 답했다.
  - Lemma L5와 Theorem TC-L5를 손으로 증명하고 산술 부분을 660사례로 확인했다.
  - `code/`의 하드코딩 경로를 스크립트 위치 기준으로 바꿨다.
- 바뀐 등급:
  - 새로 PROVED-HUMAN: Lemma L5, Theorem TC-L5, R29(단일 사용 = 가격).
  - 새로 FINITE-UNSAT: R25~R28.
  - R17(존재 보조정리)은 CONJECTURE를 유지하되 크기 목표를 상수 S로 명시(Theorem C 족은 S = 7로 증명).
  - 해석 정정: 단일 사용 UNSAT은 GAP-AFFORD′의 증거가 아니라 존재 규모 수요 하한(NG4).
- 남은 일: 공급 쪽 고리(존재 미만 지불이 무한히 자주 일어나는가), L5의 격자 없는 일반화, double duty 덧셈적 가격의 진위(STATUS §6).

## 2026-11-30 01:44 KST — PM 3회차: 공급 고리의 순환 점검, 앵커별 공급 측정, 반대 방향 점검
- 한 일:
  - Kasel notes/50·62·79의 GAP-AFFORD′ 원문을 옮기고, 공급 고리 S와의 관계를 판정했다(F에서 동치, 일반 축에서는 R17만큼 약함). 목표를 GAP-AFFORD′_F로 좁혔다.
  - Theorem C 4블록 창의 앵커별 Inv_T 정확 최솟값을 쟀다(M=8 전부, M=16 앵커 1). 동시 달성 불가를 확인했다(M=8, 8/8).
  - M=8, L=4→6 블록 증분과 초기 원소·초기 구간 선행자 수를 ROT4 대조와 함께 쟀다.
- 바뀐 등급:
  - 새로 PROVED-HUMAN: R30.
  - 새로 FINITE-UNSAT: R31, R32.
  - 새로 FINITE/EMPIRICAL: R33.
  - 일반 축의 '공급 쪽 고리'는 내려놓음(§4).
  - Q7 기울기는 "아니오", 확신 낮음~중간.
- 남은 일: R18형 구별 측정을 정확 모델로 재현, TC-L5 지불의 누적 장부(GAP-AFFORD′_F 직접 공략), 동시 달성 차이의 높이 의존성(STATUS §6). M=16 앵커 2는 시간 초과로 미판정.
