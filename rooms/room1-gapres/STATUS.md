# room1-gapres STATUS
- 방/세션: 1번 방 (#197 GAP-RES) / 갱신: 2026-12-01 KST / 기준 main 커밋: fc6c74f392b48754a91ba31283149ea88984cd0c

## 1. 한 줄 요약
GAP-RES의 ODD-KILL을 Kasel 정의역 전체(0 ≤ q < p ≤ A)의 점근 형태 T \ COR에서 점근 모드 증명으로 덮었다. 정확 덮개 검사 결과 남는 것은 두 극한점의 O(1) 근방뿐이다.
- 홀수 계열 STALL 선: q = N/2 + O(1), g ∈ {1, 9}, 잉여류 24개.
- q = 0 모서리: (0, p), p ∈ [N/2, A].

짝수 계열 STALL은 N ≳ 42,000에서 닫힌다. g = 1 선분 CERTIFIED(N₀ = 101,310)는 그대로 유지된다.

## 2. 결과 표
| ID | 진술 (가정·범위 포함, 정확히) | 등급 | 근거 파일 | 재현 명령 |
|---|---|---|---|---|
| R1 | **ODD-KILL, 점근, D.** 두 계열(N = 2M+15, N = 2M)과 256개 잉여류 모두에 대해, D = {0.001 < q/N < 0.47, 0 ≤ g/N < 0.47 − q/N} \ COR의 모든 쌍은 N ≥ N₀(점)에서 UNSAT이다. 정확 덮개 검사 결과 빈틈 0이다. 균일 N₀는 유한하지만 명시값은 없다(R12). | PROVED-PROVER | data/fanstate.*, data/fanstate_even.*, code/exactcover.py | `cd data && python3 ../code/exactcover.py fanstate` |
| R1-g1 | **g = 1 선분: CERTIFIED.** L ≥ 101,310인 모든 L과 0.32 ≤ q/L < 0.47인 모든 q에 대해 ThFG(q, q+1; L)은 UNSAT이다. g 고정 2광선 칸 7개 × 64 × 2 = 896건 증명서 전수 검증, 896 OK. 3번 방 W₀에 적용된다. | CERTIFIED | data/segcert_*.jsonl, data/n0seg_result.txt | `cd data && python3 ../code/segcert.py 0 2; python3 ../code/n0seg.py` |
| R11 | **ODD-KILL, 점근, 정의역 전체 T \ COR (이번 라운드 완료).** T = {x ≥ 0, y ≥ 0, x + y ≤ 1/2}이고, 검사는 경계선을 넘어 x + y < 0.505까지 요구했다. 덮은 띠는 대각 띠(E1 열·high wing 포함), STALL 자유 g 칸, q < 0.003N 자유 q 열(q = 상수 포함)이다. 계열마다 31칸, 증명 약 1만 700건, 표본 증명서 539/539 OK. **정확 덮개 검사(DOMAIN = asym) 결과 남는 조각은 R13의 두 집합뿐이다.** | PROVED-PROVER (표본 CERTIFIED) | data/asym_fanstate_0.jsonl, data/asym_fanstate_even_0.jsonl, data/exact_asym_*.txt, data/exact_unc_*.json, code/asymfill.py, code/stallpatch.py | `cd data && DOMAIN=asym ADD_CELLS=asym_fanstate_0.jsonl python3 ../code/exactcover.py fanstate` (짝수는 fanstate_even) |
| R13 | **덮이지 않는 정확한 집합(점근).** (a) 홀수 계열 STALL: 비율 q/N ∈ [0.4999, 1/2 + O(1/N)], g/N < 0.006. 잉여류 (r_M, r_q, r_g) 24개는 (0,1,1), (0,3,1), (0,7,1), (1,1,1), (1,3,1), (1,5,1), (2,3,1), (2,5,1), (2,7,1), (3,1,1), (3,5,1), (3,7,1), (4,1,1), (4,3,1), (4,7,1), (5,1,1), (5,3,1), (5,5,1), (6,3,1), (6,5,1), (6,7,1), (7,1,1), (7,5,1), (7,7,1)이다. 극한에서는 q = N/2 + c(c = r_q − r_M − 7.5 + 8j)이고, g ≡ 1 (mod 8), g ≤ A − q라 g ∈ {1, 9}이다. (b) 짝수 계열 STALL: q/N ∈ [0.5005, 0.505]만 남는데, 정의역 점은 q/N ≤ 1/2 + 21/N이므로 **N > 42,000이면 빈 집합**이다. (c) q = 0 모서리(두 계열): r_q = 0이고 x_t = 0이므로 q = 0 정확히, g/N ∈ [0.5, 0.5005], 즉 쌍 (0, p)에서 p ∈ [N/2, A]이다. 잉여류 32개(모든 r_M, 모든 홀수 r_g). | PROVED-PROVER(경계 확정) | data/exact_asym_residual.txt, data/exact_unc_fanstate.json, data/exact_unc_fanstate_even.json | 위 exactcover 실행 후 잔여 요약 |
| R14 | (a)의 STALL 선 쌍은 실제로 죽어 있다. M = 40, 48, 56, 64, 80, 오프셋 c = −0.5…−7.5, g ∈ {1, 3, 9}에서 SAT로 확인했고 살아 있는 쌍 0이다. 실패는 증명기 한계다. | FINITE-UNSAT | (실행 기록은 STATUS §4) | code/fan.py `sat_fan` |
| R2 | **H-LAT(점근).** 반분은 비율을 O(1/N)만 움직인다(반분당 ≤ (2+x)/(N−1), 최대 2회). R11의 열린 덮개와 Lebesgue 여유 δ로, T \ COR에서 (1/2, 0)과 (0, 1/2)의 δ-근방을 뺀 곳에서 N ≥ max(4N₀+3, 14/δ)이면 살아 있는 쌍은 8 \| g이다. 두 근방 안에서는 반분된 쌍이 R13 집합에 떨어질 수 있어 미정이다. | PROVED-PROVER (R11과 Kasel Lemma PURE에 조건부) | docs/gapres_domain_round2.md §4 | 문서 내 유도 |
| R3 | 2진 하강 정리: 인증 영역에서 2^{v₂(g)} > N/(N₀+2). | PROVED-PROVER (조건부) | docs/dyadic_descent.md | 문서 |
| R4 | 날카로운 법칙 N/2^{v₂(g)} < 15. | CONJECTURE (EMPIRICAL) | data/alive*.json | `python3 code/alive8.py` |
| R5 | 증명서 표본(점근 모드): 기존 964/968, 이번 세션 추가분 1,683/1,683, 띠 표본 539/539 OK. rupc 교차검증 436건 일치. | CERTIFIED (표본) | data/certall_*.jsonl, data/asym_*.jsonl | `cd data && RUPC=1 python3 ../code/certall.py 0 2` |
| R6–R7 | 유한 N 모드 'N ≥ 400/415'(부분, 중단). 표본 336/336 OK. | PROVED-PROVER (부분) | data/adapt_*.jsonl | 이전 커밋 참조 |
| R8 | 작은 N 전수(N ≤ 140): 살아 있는 홀수 간격 쌍은 N ≤ 27(홀수 계열)·N ≤ 42(짝수 계열)에만 있다. | FINITE-UNSAT | data/smalln_* | `python3 code/smalln.py odd 0 62` |
| R9 | M = 48, 56에서 0.43N ≤ p ≤ 0.65N인 홀수 간격 쌍 전부 UNSAT. | FINITE-UNSAT | docs/gapres_domain_round2.md §2 | `sat_fan` |
| R10 | 탑 정리 d = 3..7, Prop W. | 기존 결과 | data/t*.txt | 문서 |
| R12 | 균일 N₀(D): 방법은 구현했다(n0calc.py). 계산은 S 재계산 대기(ssweep 1,637/34,800). | 미완 | code/n0calc.py, code/ssweep.py, data/ssweep_0.jsonl | `cd data && python3 ../code/ssweep.py 0 1` |

크기 제외: g = 1 선분 증명서 896개(682MB, sha256은 data/segcert_*.jsonl), holefill 중간 파일, 작업 로그, *.bak, 캐시, 바이너리. 비밀정보 해당 없음.

## 3. 정의와 가정
- ThFG(q, p; N): 창 [1, N] 위 AP-free 전순서. 팬 단위 (2a + r) ≺ a (r ∈ {p, q}). 홀수 계열 N = 2M + 15, 짝수 계열 N = 2M, A = M + 15, 0 ≤ q < p ≤ A. g = p − q.
- 잉여류: M = 8u + r_M, q = 8v + r_q, g = 8w + r_g. t = (u, v, w), scale 200. 비율 x_t = v/(2u), y_t = w/(2u)이고, 실제 q/N, g/N과는 O(1/N) 차이가 난다.
- 칸 종류: 비자유(4광선), 자유 g(상수 g 포함), 자유 q(상수 q 포함), g 고정(w = 0).
- 점근 모드: 비자유 광선 계수 ≥ S. 정의역: D, D_A = T \ COR(검사 상한 0.505).
- "100%/빈틈 0"은 정확 검사(exactcover) 기준이다.

선행 확인(Round 3, 0번):
- Kasel notes/84 §3: E1 열, high wing, 깊은 모서리는 "odd-dead, closure 증명서만 없음". 홀수 STALL(q ≥ M − 8)은 "closure-alive, SAT-dead(감사 척도 8개)", 유한 확인만 있다. 점근 증명은 없다.
- Kasel notes/86: GAP-RES는 "consolidated crux, current front material"로 남아 있다. 띠·STALL에 대한 새 결과는 없다.
- Kasel notes/88, 89(및 90~96): 논문 사슬(thm:ogred ⟹ thm:c3core ⟹ thm:main)의 검토·정리다. GAP-RES, GAP-N6a 항목에 새 결과는 없다.
- Kasel notes/97: GAP-AFFORD‴-SPLIT 공략 6건이 모두 반박돼 간극이 유지된다(이 방 대상 아님).
- main/chart_lemma.md: Cor. Q-ODD, ASPLIT 홀수 갈래를 무조건부로 만들었다(Case 1 쪽). Case 2의 GAP-N6a 하위 풀과 GAP-AFFORD′는 "open, unchanged".
- main/case2_frontier.md: θ류·회전 자료이고, 띠·STALL·GAP-N6a 항목에 대한 결과는 없다.

## 4. 철회·막다른 길
- Case 1 독립 정리 주장 철회(RETRACTED).
- 무작위 집합 실험은 Lopez RS 재현이었다.
- "D 100%"를 모든 N 진술로 읽지 말 것.
- **구멍 뚫린 ThFG 지원(이전 제안 3번) 취소.** 3번 방 R28이 Lopez Theorem I(창 2N+8)과 chart lemma로 det34 구멍 경우를 처리했다. 남은 GAP-AFFORD‴-SPLIT은 구멍 하나짜리 구조가 아니라서 이 도구가 필요 없다(PM 지시).
- **STALL 중단 기준 발동.** 홀수 계열에서 x = 1/2를 칸 내부에 둬야 하는 자유 g 칸은 r_g = 1인 24개 잉여류에서 폭 0.0097까지 분할해도 실패한다. x < 0.4999 쪽 칸은 모두 증명된다. 점근 덮개는 극한 비율 1/2을 칸 내부에 둬야 하므로, q = N/2 + O(1) 선 자체가 이 방식으로는 남는다. 실제 쌍은 SAT로 죽어 있으니(R14) 증명기 한계다. 이 부분은 결과(R13)로 기록하고 멈췄다. 같은 이유로 q = 0, p ≥ N/2 모서리도 남는다. 다시 시도하려면 선 위의 1-매개변수 족(고정 오프셋)을 직접 다루는 다른 차트가 필요하다. 칸을 더 좁히는 것은 소용없다.
- 유한 N 모드 0.12 이상 칸, N < 415 전체 SAT, N ∈ [141, 400) 메우기(PM 중단), 2단 대각 칸 설계: 하지 말 것.

## 5. 지금 실행 중인 작업
없음. 세션이 반복해서 끊겨 배경 작업은 모두 정지했고, 모두 이어하기가 된다.
- ssweep.py(S 재계산): 33,163건 남음, 약 9 코어시간. 끝나면 R12 → R1/R11에 명시적 균일 N₀가 붙는다.

## 6. 다음 태스크 제안 (우선순위순, 최대 3개)
1. **STALL 선과 q = 0 모서리 전용 차트.**
   - 목표: x = 1/2 선 위의 족 q = N/2 + c(c 고정), g ∈ {1, 9}를 1광선(방향 (1, 1, 0)) + 상수 오프셋으로 다루는 'q − N/2 고정' 차트를 증명기에 추가한다. 쌍 (0, p), p = N/2 + c도 같은 방식으로 다룬다. 오프셋마다 매개변수가 하나(N)뿐이다.
   - 산출물: R13 (a), (c)를 닫는 칸과 증명서.
   - 중단 기준: 고정 오프셋 차트에서도 같은 잉여류가 실패하면, 그 오프셋 족을 SAT 증명서(유한 N) + 귀납 형태로 다룰 수 있는지만 판단하고 멈춘다.
   - 자기 평가: 성공하면 ODD-KILL이 T \ COR 전체에서 "충분히 큰 N"으로 닫히는 매개변수 전체 진술이다.
2. **균일 N₀ 계산.**
   - 목표: ssweep 완료 후 n0calc를 D와 D_A에 돌린다.
   - 산출물: 명시적 N₀.
   - 중단 기준: S 재계산 실패가 1%를 넘으면 원인 조사.
   - 자기 평가: 상수를 명시할 뿐 범위는 늘리지 않는다.
3. **공개 직전 증명서 전수 검증.**
   - 목표: 25,352건 + 띠 약 2만 1천 건 + 유한 N 모드 칸(약 13~25시간).
   - 산출물: 전수 CERTIFIED.
   - 중단 기준: 거부 1건이라도 나오면 즉시 원인 조사.
   - 자기 평가: 새 범위 없이 등급만 올린다.

## 7. 다른 방과의 접점

**GAP-N6a 구성요소 대비 이 방 결과** (notes/50 §2a GAP-N6a 행, notes/77 §7)

| 구성요소 | 내용(요약) | 이 방 결과 | 상태 |
|---|---|---|---|
| GAP-RES / ODD-KILL | 홀수 간격 쌍 사멸 | T \ COR 점근 덮개(R11). 남는 것은 홀수 STALL 선 24개 잉여류와 q = 0 모서리(R13). g = 1 선분 CERTIFIED. 작은 N 반례는 N ≤ 42 | 큰 N에서 두 O(1) 족을 빼고 해결 |
| GAP-RES / H-LAT | 살아 있음 ⇒ 8 \| g | (1/2, 0)과 (0, 1/2)의 근방을 뺀 T \ COR에서 점근(R2, PURE 조건부). 저영역 불필요 | 큰 N에서 두 근방을 빼고 해결 |
| GAP-RES / FG-scaled-zone | q ≳ 2M/3과 공명선 g ∈ {40, 48, 56} | 홀수 g는 R11. 짝수 상수 g 공명선은 2진 하강(R3)으로 큰 N에서 사멸 | 사멸은 해결, 생존 집합 분류는 미해결 |
| GAP-RES / FG-deep taxonomy | STALL 모서리 Θ(M) 개체군 분류 | 홀수 STALL 사멸은 선 위 24개 잉여류를 빼고 해결(R11, R13). 짝수 g 생존 쌍 분류는 손대지 않음 | 미해결(사멸 일부만) |
| GAP-RES / DICH-ALPHA | 반척도 최대 생존 클리크 α_c | 손대지 않음. R2·R3이 생존 쌍을 8 \| g와 2진 조건으로 제한하는 재료가 됨 | 미해결 |
| ThW1′-ROBUST / -TOL | 가중 ThW1 견고성 | 손대지 않음 | 미해결 |
| DICH-F2 / CASC | 이분법·연쇄 | 손대지 않음 | 미해결 |
| SPLIT | 분할 보조정리 | 손대지 않음 | 미해결 |
| LLOP-α / β | 국소 루프 | 손대지 않음 | 미해결 |
| ASM′ | 조립 보조정리 | 손대지 않음 | 미해결 |

GAP-N6a까지의 거리:
- 6개 행 중 GAP-RES 한 행만 진척됐다.
- GAP-RES 안에서 ODD-KILL·H-LAT은 두 O(1) 족을 빼고 큰 N에서 닫혔다.
- GAP-RES의 본래 목표인 생존 쌍 완전 분류(scaled zone, deep taxonomy, DICH-ALPHA)와 나머지 5개 행은 그대로다.
- 이 방의 도구로 바로 줄일 수 있는 것은 R13 두 족(제안 1)까지다. 나머지는 다른 종류의 작업이다.

받아야 할 것:
- 조립 방: GAP-RES가 소비처에서 요구하는 형태(분류인지 사멸인지)와 M₀.

줄 수 있는 것:
- 3번 방: R1-g1(CERTIFIED, L ≥ 101,310).
- 전체: R11/R13(정확한 잔여 집합), 증명기·검사기.

## 8. PM 질문 답변

**Q5. 띠 덮기가 끝나면 ODD-KILL·H-LAT은 Kasel 정의역 전체에서 "충분히 큰 N"으로 닫히는가?**

거의 닫히지만 완전히는 아니다. 띠 덮기를 마친 뒤 정확 검사로 확인한 결과, 남는 것은 정확히 다음 두 족이다(R13). 둘 다 비율 극한에서 점 하나로 줄어드는 O(1) 족이다.

1. **홀수 계열 STALL 선.**
   - 범위: 홀수 계열 N = 2M+15, q/N ∈ [0.4999, 1/2 + O(1/N)], g ≡ 1 (mod 8), 실제로는 g ∈ {1, 9}.
   - 잉여류: (r_M, r_q) 24개(R13 목록).
   - 극한 좌표: q = N/2 + c, c = r_q − r_M − 7.5 + 8j(정수 j, q ≤ A − g를 만족). Kasel의 "q ≥ M − 8 홀수 STALL"과 일치한다.
   - 쌍은 SAT로 죽어 있다(R14). 증명기 한계다.
   - 짝수 계열 STALL은 N > 42,000에서 남는 집합이 비므로 닫힌다.
2. **q = 0 모서리(두 계열).**
   - 범위: 쌍 (0, p), p ∈ [N/2, A] = [N/2, N/2 + 7.5](홀수 계열) 또는 [N/2, N/2 + 15](짝수 계열).
   - 잉여류: 모든 r_M, r_q = 0, 모든 홀수 r_g.

H-LAT은 반분이 비율을 보존하므로, 위 두 점 (1/2, 0), (0, 1/2)의 δ-근방을 뺀 T \ COR에서 N ≥ max(4N₀+3, 14/δ)이면 닫힌다(Kasel Lemma PURE에 조건부). 근방 안에서는 반분된 쌍이 남은 족에 떨어질 수 있어 미정이다.

따라서 남은 일은 이 두 족뿐이다. 각각 오프셋을 고정하면 매개변수가 N 하나인 족이라, 제안 1의 전용 차트로 닫을 가능성이 높다고 본다. 다만 아직 확인한 것은 아니다.

**그 밖의 지시.**
- 0번: §3 끝에 정리했다.
- 2번: 균일 N₀는 S 재계산을 기다리는 중이다(R12).
- 3번: 취소 사유를 §4에 기록했다.
- 4번: 범위 표는 §7에 있다.
