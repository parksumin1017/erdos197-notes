# room1-gapres LOG

## 2026-11-29 23:55 KST — [room1] GAP-RES 결과 첫 정리: ODD-KILL on D(점근), 유한 N 모드, 작은 N 전수
- 한 일: 증명기·검사기 코드, 핵심 문서, 결과 데이터(state, 증명서 표본, 작은 N SAT, 유한 N 모드 부분 결과)를 rooms/room1-gapres/에 올렸다. STATUS.md를 작성했다.
- 바뀐 등급: R1·R2·R6을 PROVED-PROVER로, R5·R7을 CERTIFIED(표본)로, R8을 FINITE-UNSAT로, R4를 CONJECTURE로, Case 1 독립 주장을 RETRACTED로 기록했다.
- 남은 일: high wing 쐐기(x ≤ 0.15, y ≥ 0.325)의 유한 N 증명, N ∈ [141, 400) 메우기, D* 나머지 칸과 정확 덮개 검사.

## 2026-11-30 09:45 KST — [room1] Round 2: g=1 선분 CERTIFIED(N0=101,310), 띠 덮기 진행, H-LAT 재정리, 경로 정리
- 한 일: g 고정 모드를 추가해 g = 1 선분(q/L ∈ [0.32, 0.47))을 7칸 × 64 × 2 = 896건 전수 증명서 검증했다(896 OK). n0seg.py로 명시적 N₀ = 101,310을 얻었다. 점근 띠 채우기 asymfill(31칸 중 8/7칸, 실패 0), 균일 N₀ 계산기 n0calc.py, S 재계산 ssweep.py(1,528건)를 만들어 돌렸다. H-LAT·범위 표·구멍 창 판단을 문서화했다(docs/gapres_domain_round2.md). code/ 경로를 상대화했다.
- 바뀐 등급: R1-g1 신설(CERTIFIED). R2 성립 영역 재기술(PROVED-PROVER, 조건부). R11(PROVED-PROVER, 부분)과 R12(미완) 신설. R6은 중단 표시.
- 남은 일: 띠 나머지 23/24칸과 D_A 정확 덮개 검사, ssweep 완료 후 균일 N₀, 구멍 창 확장(3번 방 명세 대기), 공개 직전 증명서 전수 검증.

## 2026-12-01 KST — [room1] Round 3: ODD-KILL 점근 덮개를 T \ COR 전체로 확장, 남는 두 O(1) 족 확정
- 한 일: asymfill로 대각 띠·STALL·q<0.003N 열을 모두 덮었다(계열마다 31칸, 표본 증명서 539/539 OK). exactcover에 DOMAIN=asym, ADD_CELLS를 추가해 정확 검사했다. STALL 실패를 진단해(실패 잉여류는 r_g=1만, x<0.4999 쪽은 증명, 선 위 쌍은 SAT로 사멸) 중단 기준에 따라 기록했다. 선행 확인(Kasel 84/86/88/89, main 문서)을 §3에, 구멍 창 취소를 §4에, 범위 표를 §7에, Q5 답을 §8에 적었다.
- 바뀐 등급: R11 PROVED-PROVER(정의역 전체, 두 족 제외). R13(남는 집합 확정), R14(FINITE-UNSAT) 신설. R2 성립 영역을 두 극한점 근방 제외로 재기술.
- 남은 일: 홀수 STALL 선(24 잉여류, g∈{1,9})과 q=0 모서리 전용 차트, 균일 N₀(ssweep 대기), 공개 직전 전수 검증.
