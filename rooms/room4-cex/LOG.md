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

## 2026-11-30 09:51 KST — PM 4회차: 2번 방 검토 반영, 격자 모서리를 Lopez Theorem I 차트로 분류, R18 방식 준격자 시험
- 한 일:
  - 2번 방 REVIEW_room4 세 항목을 반영했다(TC-L5 상수, EP 괄호, L-DOUBLE-DUTY 외부 의존 명시).
  - Kasel notes/50·82와 main chart_lemma.md를 먼저 확인했다. GAP-AFFORD″-ALT는 이미 RETIRED이고 Cor. 3이 남은 관문을 없앴음을 기록했다.
  - Lemma OCT(먼 앵커면 한 옥타브로 충분)를 증명하고 정확 SAT로 전환점 T−2N=8을 확인했다. 이로써 PM 예상 생존 패턴을 반박했다.
  - Theorem LAT4와 준격자 분류를 Addendum 5에 정리했다.
  - Kasel S5·S5-ALT 증인 구조를 점검했다.
  - R18 방식 정확 시험 206회(대조 3종, 준격자 2종)를 돌렸다.
- 바뀐 등급:
  - 새로 PROVED-HUMAN: R34, R36, R37.
  - 새로 FINITE: R35, R38.
  - R24 진술에 외부 의존을 명시하고 상수를 정정했다.
  - "예" 후보 없음.
- 남은 일: rotlin/rotlog UNSAT 코어의 메커니즘 추출, 4분 칸 족의 칸 수·회전 속도 의존성, GAP-AFFORD‴-SPLIT 거주자 탐색(PM 판단)(STATUS §6).

## 2026-11-30 10:37 KST — PM 5회차: GAP-AFFORD‴-SPLIT 축 정리, 축 준수 족 rot8irr, 정확 MUS로 메커니즘 추출
- 한 일:
  - Kasel notes/82 §5·83·88·89·97을 읽고 SPLIT 축·닫힌 경로·e187(TIMEOUT 미결)을 STATUS §3에 정리했다.
  - 축 점검기(split_axes.py)를 만들었다. rotlin/rotlog가 축 (b)를 위반함을 확인했다.
  - 축 (a)~(d)를 만족하는 황금비 회전 준격자 rot8irr를 만들었다.
  - R18 방식 정확 시험과 고정 법 창 시험을 하고 ROT4 대조 72개를 돌렸다.
  - 정확 MUS 7개를 추출해 메커니즘(다수팀 잔여류 차트의 구멍 뚫린 W₀, 반사점 3~7개, 증명서 크기 선형)을 확인했다.
- 바뀐 등급:
  - 새로 FINITE: R39~R41.
  - 새로 CONJECTURE: R42(W-H).
  - 4회차 R38의 준격자 부분은 축 밖으로 재분류했다.
- 남은 일: W-H의 유한 지형(반사점·구멍 위치), rot8irr 모든 높이 판정 가능성, X-CAP 결합(PM 판단)(STATUS §6).

## 2026-11-30 16:12 KST — PM 6회차: h=12 판정, W-H 유한 지형과 후보 진술, rot8irr 결함 → rot8b, W-H 조건부 rot8b 무효
- 한 일:
  - h=12 UNSAT 부재는 Π ⊆ [1,64]에서 차트 반사점이 ≤ 4로 줄어든 도구의 인공물이다. LIMIT 500 창, Π ≤ 128, 고정 앵커 시험으로 확인했다.
  - 차트 수준 W-H 지형을 쟀다(이동·반사점 수·구멍 위치·무작위 구멍·실제 구멍 이전). 후보 진술 W-H(8,20,0.03,0.13,0.36)를 ThFG 형태(팬 오프셋 N−z−1, N−z)로 작성했다.
  - rot8irr의 이중 감소 결함(t=14 예외 1개 구간)을 찾아 rot8b로 교체하고 축과 Cor. 3 밖임을 점검했다.
  - 블록마다 깨끗한 클래스 ≥ 2를 증명하고, 비둘기집과 앵커 가용성으로 W-H ⇒ rot8b 무효를 증명했다.
  - r5_mus.build의 끝점 0 AP 누락 버그를 고쳤다(5회차 결과 무관).
  - README에 재현 절을 추가하고 저장소 사본에서 대표 명령을 실행했다.
- 바뀐 등급:
  - 새로 FINITE: R43~R45.
  - R46 CONJECTURE(R42 대체).
  - 새로 PROVED-HUMAN(W-H 조건부): R47.
  - rot8irr는 ω-족으로 rot8b로 교체(R44).
- 남은 일: W-H를 1번 방 증명기로 넘기고 N=1024 근방을 보강, 구멍 간격 g와 위쪽 여유 정밀 측정, 칸 준격자 족 일반화(STATUS §6).

## 2026-11-30 17:30 KST — PM 7회차(사용량 제한으로 중단, 8회차에 함께 커밋): 모서리 표기, W-H vs §6, θ 클래스 0, N=768·1024
- 한 일: pm KNOWN_RESULTS §A′·§C′ 확인(rot8b는 모서리 안). W-H와 main §6의 관계를 정확 MUS로 비교했다(같은 계열, 다른 체제). θ 클래스 0에 W-H형 창이 없음을 기하·정확 SAT로 확인하고 중단했다(목표값 기록). 게으른 전이성 판정기를 만들어 N=768 7/7·N=1024 2/2 UNSAT을 얻었다.
- 바뀐 등급: 새로 FINITE R48~R51.
- 남은 일: N=1024 나머지 6사례(중단으로 미실행).

## 2026-12-01 11:59 KST — PM 8회차: AGY-4 재현, 크로네커 L < 1/2, 위상 어긋남 L_c, sturm34 틀
- 한 일:
  - agy-afford-general·감사·KNOWN_RESULTS §F를 읽고 B3·K3·K3-Rat5·1b를 독립 재현했다.
  - 고정 위상 크로네커 672 삼중쌍 스윕(L 0.20~0.49), 위상 어긋남 δ 스윕(L_c(M=128) ∈ (0.40, 0.45], SAT 띠 축소), 위상 뒤집기 색칠 시험을 했다.
  - sturm34·회전 위상 족을 Lemma A+B 틀로 정리했다(Addendum 7).
- 바뀐 등급: 새로 FINITE R52~R55, CONJECTURE 틀 R56. R47에 2번 방 경계 보완을 반영했다. 생존 후보 없음.
- 남은 일: 이음매 판 Lemma A 지형, SAT 띠 점근, D=16 삼중쌍 판정(STATUS §6).

## 2026-12-06 11:50 KST — PM 9회차: Theorem W 기초 데이터·최소 코어·팽창 사상 시험·F₉ 강제 사슬
- 한 일: Zeckendorf 판정법 확인, Σ(Π,M,c) 4Π×3c×6M + 큰 M 판정, k=8..12 최소 코어, 팽창 사상 후보 시험(0개 통과), F₉ 코어 정확 MUS의 40걸음 단위 전파 증명 작성.
- 바뀐 등급: 새로 FINITE R57~R61. R54·R56·D=16 보류.
- 남은 일: 모든 k에서 순전파만으로 닫히는지, 결함 0 코어 존재, c 경계(STATUS §6). M=610 판정 진행 중.
