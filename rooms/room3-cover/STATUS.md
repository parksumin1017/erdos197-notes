# room3-cover STATUS
- 방/세션: 3번 방 (GAP-AFFORD′ #3 ω 구조) / 갱신: 2026-11-30 21:00 KST / 기준 main 커밋: fc6c74f392b48754a91ba31283149ea88984cd0c

## 1. 한 줄 요약
Round 17 에서 두 경로 모두 정식 환원·장애 정리를 확보했다: (1) `rand34` 는 결정적 구멍 앵커 쌍(q=50) + 마르코프 혼합(오차 6.4×10⁻⁴) + 2차 Borel–Cantelli 로 교대 베르누이 하한 모형 `dom_mM_hole` 의 창 UNSAT 확률 발산에 엄밀 환원되고(R36, 실측 `[M,4M]` M=48 에서 30/30 UNSAT, 실제 `rand34` 20/20 UNSAT), 반대로 알려진 모든 명시적 가젯 족(선형 크기·강체 O(log M)·성장비 이진 사슬)은 기대값이 0 으로 수렴하며 무작위 창 MUS 는 창의 59–86% 를 쓰는 전역 현상임이 확인됐다(R37, §6-1 중단 기준 도달); (2) `sturm34` 는 ∀-쌍 매개변수 공간에서 유리 보폭 특이점(γ = 1/3, 1/4, 1/5 등 7개 패턴이 명시적 무한 해를 가짐, 실제 `sturm34` 쌍 X₀=200 까지 SAT)이 유한 덮기를 원리적으로 막고(R38a), ∃-쌍(q=1) + 이차 무리수 균등분포는 특이점을 없애지만 M→∞ 에서 긴 구간 없는 매개변수 가젯이 필요하다(R38b).

## 2. 결과 표
재현 명령은 모두 `rooms/room3-cover/` 에서 실행(스크립트는 `data/` 에 행을 덧붙임). `ext/` 가 필요한 명령은 아래 "외부 데이터" 참고.

| ID | 진술 (가정·범위 포함, 정확히) | 등급 | 근거 파일 | 재현 명령 |
|---|---|---|---|---|
| R1 LP-BLIND | 장부 LP(순서 블록 = AP 등식 + 3-순환 부등식, 일회용 값 장부)에서 x≡1/2 가 모든 순서 행을 만족하므로 FUND 최적값 = Hall 비 min_J \|∪Supply_J\|/Σ_J D_j (각 값이 창 안 짝 ≥2개일 때). 이중해는 항상 세기 증명서. | PROVED-HUMAN | NOTES.md §3(e4), data/e4_funddual.jsonl | `python3 code/e4_funddual.py 8 rand 0.34 1 60` |
| R2 HULL-HALF | 유한 팀 집합이 AP-free 순서 π 를 가지면 π^R 도 AP-free 이므로 x≡1/2 ∈ 정수 껍질. 뒤집기에 닫힌 어떤 완화(SA_k, RLT, Lasserre, HSPLIT 결합 포함)도 이 점을 못 자름. | PROVED-HUMAN | NOTES.md §6, data/e6_lift.jsonl | `python3 code/e6_lift.py 8 4 rand 0.34 1 demand hull` |
| R3 L0/L1/L2/L4 | 유한 LP/유량 한계: (L0) 유한 절단은 항상 순서 가능, (L1) 공급 쪽 = Hall 세기, (L2) H-역할 유량 = 이분 꼭짓점 덮개(정수, 이중해 = D-FLOOR 매칭), (L4) 정확 요구량으로도 최강 진술은 인접 변위 집합 겹침(모순 아님). | PROVED-HUMAN | NOTES.md §10, §8.2 | (증명) `python3 code/e11_hflow.py 8 5 rand 0.34 1` |
| R4 L3 | 순서 기반 요구량의 LP/IP ≈ 0.52–0.59 (2+1 삼중쌍 수준), SA형 리프팅이 갭의 9–26% 만 좁힘 (M0=8,12). | EMPIRICAL | NOTES.md §6, §9.2, data/e6_lift.jsonl, data/e12_partial.jsonl | `python3 code/e12_partial.py 8 4 rand 0.34 1 0 120` |
| R5 lat3 법칙 | mod-3 격자(블록 위상 t mod 3) K=4: D₁ = 4M−5 (M=12,16,24,32,48 전부), M≡0 (mod 3) 에서 D₀ = 2M−4 (M=12,24,48). 각 값은 CP-SAT OPTIMAL(값−1 불가능), 미인증. | FINITE-UNSAT | NOTES.md §9.1, §11.5, data/e10_posdemand.jsonl, data/e17_delta_fit.json | `HINT=1 python3 code/e10_posdemand.py 48 4 lat3 0.3 1 2700 1` |
| R6 δ→2/3 | lat3 에서 δ_j = 2/3 − Θ(1/M) 로 아래에서 수렴하며 2/3 를 넘지 않음 (R5 의 법칙이 모든 M 에서 성립한다는 주장). | CONJECTURE | NOTES.md §11.5, data/e18_lat3_structure.jsonl | `python3 code/e17_delta_fit.py` |
| R7 notes/83 정정 | 블록 교대 mod-3 색칠(alt3z: O_t 의 소수 = 3ℤ, 소유 A ⟺ t 홀수)에서 u_k = 2+34·2^k 는 팀 A 의 무한 궤도(반사점 2). lem:orbit 으로 죽음 — "증명된 도구로는 안 죽는다"는 notes/83 §2b 서술은 틀림. | PROVED-HUMAN | NOTES.md §11.1, data/e13_orbit.jsonl | `python3 code/e13_orbit.py alt3z A 400` |
| R8 Theorem A | 큰 t 마다 각 팀의 O_t 내부가 고정 법 q 의 공집합 아닌 나머지 클래스 합집합이면 두 팀이 동시에 permutable 일 수 없음. (위치 칸 의존 색칠은 제외; ROT4 가 반례로 필요성 보임.) | PROVED-HUMAN | NOTES.md §12 | (증명) |
| R9 RUN4 | 교대 gap-3, X 다수 블록 O_s 에 X 값 4연속이 있고 이후 X 소수 블록 구멍이 모두 < 2^s−2 이면 F = X∩O_s 로 무한 궤도 ⇒ X 비permutable. | PROVED-HUMAN | NOTES.md §12, data/e19_run4_orbit.jsonl | `python3 -I code/e19_run4_orbit.py altw 8 14 1` |
| R10 CASE34-SWITCH(20) | 창 [0,20), 중심 10 에 3\|4 또는 4\|3 인접 전환을 가진 {3,4}-간격 S₀, 같은 종류 R, {3,4}-간격 Q′⊆[20,40] 에 대해 항상 f∈I∖(S₀∪R), f′∈I∖S₀ 가 2f+f′∈Q′ 를 만족. (L=16 의 4\|3 은 반례 존재.) | PROVED-HUMAN | NOTES.md §13.5; 기계 확인 data/e20_case34.jsonl, data/e21_case34_brute.jsonl, data/e23_check_handproof.json | `python3 code/e21_case34_brute.py 20 43; python3 code/e23_check_handproof.py` |
| R11 ALT-ORBIT | 교대 gap-3(t≥t₁) 이고 두 팀이 permutable 이면 각 팀 X 에 대해 (a) X 다수 블록의 X 4연속이 임의로 큰 s 에서 나타나고 (b) 그런 s 마다 임의 t₀ 이후 hole_X(t) ≥ 2^s−2 인 X 소수 블록이 있음. 밀도 하한 불필요. | PROVED-HUMAN | NOTES.md §12 (+§13.5 로 완전 사람 증명) | (증명) |
| R12 궤도 구속 | 반사점 ≤ m, u₀ > m 인 궤도의 모든 점은 λ = log₂ mod 1 이 [λ(u₀)−Δ, λ(u₀)] 안(Δ = 2m/((u₀−m)ln2)), 블록을 건너뛰지 않음. | PROVED-HUMAN | NOTES.md §13.1, data/e22_sweep.jsonl | `python3 code/e22_sweep.py fixed 0 64 18 1` |
| R13 Theorem C | (R12 정정 진술) ε_t∈(0,1/10], 각 홀짝 부류에서 Σε_t=∞, 그리고 정규성 (R)(임의로 큰 t₁ 에서 한 바퀴 동안 ε_t ≥ K·2^{−t₁}; 상수 ε, ε=κ/t 모두 만족) 이면, 기반 {3,4}-간격(밀도 2/7) 소수에서 회전 로그 호를 비운 교대 색칠은 어떤 유한 반사점 집합에도 두 팀 모두 무한 궤도 없음. **ε=1/10 고정·1/12 고정에서 증명됨.** 부가: 긴 빈틈 질량 μ^{(K)}(t) ≍ ε_t (K≥5; 1−3ρ_t 는 ≥1/7 로 0 이 아님); 밀도 ≥1/4 는 ε_t ≤ 0.093 에서만. | PROVED-HUMAN | NOTES.md §13.2 (R12 정정 상자) | `python3 code/e22_sweep.py sweep 6 64 18 1` |
| R14 Prop N | 교대 gap-3, 두 팀 permutable 이면 모든 양의 길이 로그 호와 모든 K 에 대해 그 호 안에 길이 ≥K 인 X 없는 구간을 가진 X 소수 블록이 무한히 많음. | PROVED-HUMAN | NOTES.md §13.3 | (증명) |
| R15 Theorem D | 위 설정, O_s 가 4연속 블록, K = ⌊(2^s−7)/12⌋−1, η_t = 2^{s+3−t}. 어떤 t₀ 이후 "길이 ≥K 인 X 없는 구간의 로그 호 ±η_t" 합집합이 원 전체가 아니면 X 는 F=X∩O_s 무한 궤도를 가짐. 따라서 X permutable ⇒ Σ_t μ_X^{(K)}(t) = ∞. | PROVED-HUMAN | NOTES.md §14.1, data/e24_summable.jsonl | `python3 code/e24_summable.py summ 0.5 64 18 2` |
| R16 Prop P | 유한 초기 구간 Π 이 강제하는 관계(AP 끝점이 Π)는 정확히 "x 는 Desc_Π(x) 전부 뒤" 이며, ω-확장 가능 ⟺ Π 반사점 무한 궤도 없음. Theorem C 색칠은 모든 유한 Π 에 대해 통과. | PROVED-HUMAN | NOTES.md §15.1, data/e25_bridge_payment.jsonl | `python3 code/e25_bridge_payment.py sweep 6 64 20 1 20` |
| R17 지불–빈틈 교환 | 빈틈 질량 ≤ ε 이면 최악 x 의 강제 선행자 수 ≳ 2^{s+1/(2ε)}/(24G). | CONJECTURE | NOTES.md §15.1 (개요) | – |
| R18 다리+순서 모순 (순수 순서) | 결정적 {3,4} 기반(det34) Theorem C 색칠, **ε_t = 1/10 고정 및 1/12 고정(가정 안)**, Π = X∩[1,16] 또는 [1,64]: 창 (2⁹,2¹²], (2⁹,2¹¹], (2¹⁰,2¹²], (2¹¹,2¹³], (2¹²,2¹⁴], (2¹²,2¹⁵], (2¹³,2¹⁵], (2¹⁴,2¹⁶] 의 A·B 모두에서 건전한 전파(다리 시드 + AP 가운데 규칙 + 추이성)가 모순 (ε=1/10 32건, ε=1/12 24건, 실패 0; 블록 소수 밀도 ≥0.2524 / ≥0.2587). 각 모순 = "창의 어떤 값이 Π 의 어떤 원소보다 앞" (장부 없는 순수 순서 진술). **순수성(감사 e41·e42)**: 쓰는 규칙은 다리 시드·AP 가운데 규칙·추이성 셋뿐이고 위치 전제는 "Π 가 먼저" 하나(Q2 의 경우 나눔이지 공리 아님). 4번 방의 단일 사용("아래 블록 전부가 변위된 y 보다 앞")·WMD·변위/전진 장부·개수 세기는 쓰지 않음. 저장된 유도 13개 전 단계 독립 재검사 실패 0; ε=1/10 코어 6개는 엔진 없이 CP-SAT 위치 모형(서로 다른 위치 + Π 먼저 + 단조 3-AP 금지)만으로 INFEASIBLE, "Π 먼저"를 빼면 6개 모두 FEASIBLE. **가정 밖 자료(ε=6/t → t=9–16 에서 ε=0.375–0.67, 밀도 0.10–0.18)는 Round 10 의 원래 R18 이며 Theorem C 증거가 아님**; 무작위 {3,4,5} 기반도 R13 밖(밀도 <1/4). 대조: ROT4, F=64 S5 해는 통과. | FINITE-UNSAT | NOTES.md §15.2, §16.0–16.1, §16.7, data/e36_eps01.jsonl, data/e41_audit.jsonl, data/e42_audit_control.jsonl, data/e26_forced_order.jsonl | `python3 code/e36_eps01.py det34 1 12 15 A 16 const:0.1` |
| R19 회전 구멍 색칠 사멸 | det34 기반 Theorem C 색칠(임의 ε_t ≤ 1/10, 임의 위상)은 두 팀 모두 permutable 아님. **현재 방법(유한 높이 검증 + 주기 전이)으로는 막힘**: 모든 증명서가 강체(R22). R23 으로 Lemma W(R21) 에 환원됨. **Round 13: 회전 구멍(Theorem C) 부분은 R26 으로 1번 방 R1 에 조건부 해결; 임의 위치 구멍은 미해결.** | CONJECTURE | NOTES.md §16.4 | – |
| R21 Lemma W / W₀ | W₀: Π′={0,1} 를 먼저 둔 V=(N,4N−10] ∖ {n ≤ 2N+6 : λ(n)∈H} (H 폭 ≤1/8) 의 단조 3-AP 없는 순서는 없음(모든 N≥N₀). 일반형: 서로 다른 {p,q}, T ≥ 4N−c, 폭 ≤1/5. 증거: W₀ 정확히 960건(h=6–11, 시작 40곳; 280건은 독립 검사기로도) + 일반형 6,080건, 실패 0. 반사점 1개·옥타브 1개·"Π 먼저" 없음이면 모순 없음. | 구멍 없는 경우: PROVED (외부 Lean, Lopez Theorem I — R29) / 구멍 있는 경우: CONJECTURE (FINITE-UNSAT 증거) | docs/lemmaW.md §2–3, NOTES.md §17, data/e47_W0.jsonl, data/e39_lemmaW.jsonl, data/e40_lemmaW_edge.jsonl | `python3 code/e47_W0.py` |
| R22 강체성 / 구멍 위치 무관 | (a) 추출한 모든 최소 코어(6개)의 동차 관계식(c_y=2c_x, c_a+c_c=2c_b)이 열 풀랭크 → 값이 반사점으로 유일하게 결정, 주기 전이 불가. (b) det34 창 6개(A (9,11],(11,13],(13,15]; B (9,11],(10,12],(12,14]), 자기 구멍 폭 0.1·0.2, 시작 40곳, Π ≤16·≤64: 960건 모두 모순. (c) 최소 반사점 수 = 2 (단일 반사점 모순 없음), 최소 접두 L*_Π = 5–10, 최소 호 폭 L*_arc = 0.47–0.53 (h=9–14, 평탄). | PROVED (a 는 정확 계산) / FINITE-UNSAT (b) / EMPIRICAL (c) | NOTES.md §16.2–16.4, data/e37_hole_scan.jsonl, data/e31_Lstar.jsonl, data/e38_arc_width.jsonl | `python3 code/e37_hole_scan.py` |
| R23 Lemma W₀ ⇒ R19 | det34 기반 교대 색칠(소수 블록마다 폭 ≤1/10 인 로그 호 하나 이하를 뺌, 위치·ε 규칙 임의 — Theorem C 족 전체 포함)에서 W₀ 이 참이면 두 팀 모두 permutable 아님. 각 위상에서 클래스 r∈{t,t+3} 안의 반사점 쌍 (z₂−z₁)/7=1 을 써서 축척·평행이동하면 정확히 W₀ (A: t mod 14 ≠ 11, B: 모든 위상). Σε 발산·(R)·밀도 불필요. 실제 색칠(ε=1/10, 1/12; t=9–15)에서 소속·축척 모순·W₀ 포함 모두 확인(e46). | PROVED-HUMAN (자체 검토, 외부 검토 전) | docs/lemmaW.md §4, NOTES.md §16.4, §17.6, data/e46_R23_instances.jsonl | `python3 code/e46_R23_instances.py const:0.1` |
| R24 반분 보조정리 | p ≡ q (mod 2) 이면 W(N,{p,q},H) 의 증인을 같은 홀짝 클래스로 제한·반분하면 W(N/2,{p/2,q/2},H′) 의 증인(구멍 호는 λ(n/2)=λ(n) 으로 O(1/N) 안에서 보존). 따라서 UNSAT 은 위로 전파되고 모든 쌍은 홀수 차 쌍으로 귀착; 홀수 차 쌍은 제한하면 반사점 1개(SAT)가 되어 하강 불가. | PROVED-HUMAN | NOTES.md §17.3, docs/lemmaW.md §6.3 | (증명) |
| R25 W 의 경계 (R13 정정) | **엔진(건전·불완전) 기준** 임계 창 비 ≈3.069 는 실제 경계가 아님 — 정확 SAT 로는 구멍 없는 W₀ 이 T = 2N+7 (N=8–28), T=69 (N=32) 에서 이미 UNSAT (비 2.88→2.16). 엔진 자료의 나머지(구멍 폭 ≤0.3 견딤, 쌍의 차 1–128 성립, ℕ 창 1-최소 코어 ≈√N, Z 형 블록 선행 없음)는 엔진 기준 진술로 유지. | EMPIRICAL (엔진) / FINITE-UNSAT (정확 경계, N ≤ 32) | NOTES.md §17.2–17.4, §18.1, data/e45_boundaries.jsonl, data/e48_W0_exact.jsonl | `python3 code/e48_W0_exact.py thresholds` |
| R26 회전 구멍 det34 색칠 사멸 (조건부; R14 에서 R28 로 무조건화) | **1번 방 R1(ODD-KILL on D, 점근, 증명기 건전성)에 조건부로**, det34 기반 Theorem C 색칠(소수 블록 O_t 에서 회전 로그 호 [φ_t, φ_t+ε_t) 를 뺌, ε_t ≤ 1/10, 각 홀짝 부류에서 Σε_t = ∞, 초기 위상 임의)은 두 팀 모두 permutable 아님. 핵심: 클래스 r∈{t,t+3} 은 O_{t−1}∪O_t∪O_{t+1} 에서 X 자신의 구멍만 빼고 X; 구멍 회피 조건 (L) 3/4 ≤ φ_t ≤ 1−ε_t 이면 로그 폭 ≥ 7/4 인 구멍 없는 창이 있고, 회전 위상은 (L) 을 연속 두 자기 블록에서 무한히 자주 만족(A 는 한쪽이 t ≢ 11 mod 14); 창 비 c = 2^{1.7} 에서 W₀ 점은 (q/L, g/L) → (0.4446, 0), x+y = 1/(c−1) 이 정확히 성립해 D(조건 c > 3.1277, COR 회피 c < 4.5) 안의 콤팩트 집합에 들어감. 의존성: 1번 방 R1; W₀ = ThFG (R27); R23 의 클래스·위상 표; Q2 의 유한 선행자 논증. 불필요: 구멍 뚫린 W₀, 궤도, 정규성 (R), 밀도. 실제 색칠(ε=1/10, 1/12; t=7–12) 구멍 회피 창 19건 모두 정확 SAT UNSAT. | PROVED-HUMAN (1번 방 R1 에 조건부; 자체 검토, 외부 검토 전) | NOTES.md §18.2, docs/lemmaW.md §9, data/e49_R26_instances.jsonl | `python3 code/e49_R26_instances.py const:0.1 0.0 0.9 7 12` |
| R27 W₀ = ThFG | W₀(N,T)(반사점 {0,1} 먼저, 창 (N,T]) 는 a = x − N 으로 ThFG(N−1, N; T−N)(팬 단위 (2a+r) ≺ a, r ∈ {N−1, N}) 과 판정이 같음; 구멍 R 이 있으면 [1,L] ∖ (R−N) 위 ThFG. 정확 SAT 2개(즉시 추이성) + 1번 방 sat_fan: 구멍 없음 176건, 구멍 있음 72건, 불일치 0. | PROVED-HUMAN (+ 기계 대조) | NOTES.md §18.1, docs/lemmaW.md §8, data/e48_W0_exact.jsonl | `python3 code/e48_W0_exact.py compare` (ROOM1_CODE 에 1번 방 fan.py 읽기 전용 사본) |
| R28 det34 색칠 사멸 (R15 정정: main Cor. 3 의 사례) | det34 기반 교대 색칠(소수 = {x ≡ t, t+3 (mod 7)} 에서 로그 호 H_t = [φ_t, φ_t+ε_t) 하나를 뺌, 폭·위치 임의, t ≥ 6): 무한히 많은 X-소수 블록에서 H_t 가 [0, δ_t) 또는 (1−δ_{t+1}, 1) 을 피하면(δ_t = log₂(1+56·2^{−t}) ≈ 81·2^{−t}) X 는 permutable 아님. 따라서 λ=0 을 감싸지 않는 모든 구멍(폭 ≤ 1 − δ_t − δ_{t+1}, 즉 고정 ε < 1 이면 충분), 모든 회전 구멍(Theorem C), 두 팀 모두. 증명: 클래스 r 은 O_{t−1}∪O_t∪O_{t+1} 에서 구멍만 빼고 X → 아래 run (2^{t−1}, 2^{t+φ}) 또는 위 run [2^{t+φ+ε}, 2^{t+2}] 안에 차트 창 a + 7·[M, 2M+6] → 차트 따름정리(R30) 로 Theorem I 에 모순. 고정 앵커 쌍 a, a+7 ∈ X (a ≡ r) 은 모든 클래스에 있어 위상 제한(τ ≡ 11) 도 사라짐. 의존성: Lopez Theorem I(Lean), R30, 클래스 run 보조정리(NOTES §18.2(c)), Q2. 1번 방·밀도·Σε·정규성 불필요. **R15 정정: "λ=0 을 감싸는 구멍은 미포함" 은 틀림 — 앵커 a ≥ 43 이면 창 a+7·[M,2M+6] 의 값 비가 2 미만이라 다수 블록 하나에 들어감; 더 직접적으로 main Cor. 3 (q=7, C=0) 이 det34 기반 교대 색칠 전체를 구멍과 무관하게 죽임. R23/R26/R28 은 새 사멸 결과가 아님(NOTES §20.1).** 실제 색칠(φ ≡ 0.45, ε = 0.1·0.5; φ = 0.02, ε = 0.9; t = 8–12) 30 창 모두 UNSAT, 감싸는 구멍(φ ≡ 0.95·0.97)은 예측대로 대부분 창 없음. | PROVED-HUMAN (외부 Lean 정리 + 자체 검토, 외부 검토 전) | NOTES.md §19.3, docs/lemmaW.md §11, data/e52_R28_instances.jsonl | `python3 code/e52_R28_instances.py fixedat:0.45:0.1 8 12` |
| R29 W₀ = Lopez Theorem I (창 2N+8) | W₀(N, T) 는 T ≥ 2N+8 이면 모든 N ≥ 7 에서 UNSAT: [M, 2M+6] (M = N+1) 의 여덟 앵커 제약이 정확히 Π′={0,1} 이 주는 관계이므로 Lopez et al. Theorem I(Lean, abd9764) 그 자체. 정확 SAT(즉시 추이성): N = 2..128 전부 T_min − 2N ∈ {5,6,7,8}; (N, 2N+7] 이 SAT 인 N = 7, 15, 23 과 N ≡ 1 (mod 8) 중 9, 17, …, 121 (65 제외) — Lopez §6 의 목록·1번 방 Prop W 와 동일. 정확 MUS 크기 ≈ 2.7L (N 에 선형, 창 거의 전부 사용): 유계 증명서 없음, 손 증명은 Lopez 의 사다리(zigzag/flood) 전 구간 논증. | PROVED (외부 Lean) + FINITE (경계 자료) | NOTES.md §19.1–19.2, data/e50_thresholds.jsonl, data/e51_mus.jsonl | `python3 code/e50_W0star_thresholds.py 2 128`; `python3 code/e51_mus.py 32` |
| R30 차트 따름정리 (기존 결과 인용) | T permutable, a, a+d ∈ T ⇒ {a + d·i : M ≤ i ≤ 2M+6} ⊆ T 인 M ≥ 8 은 유한개. 값 형태: X₀ ≡ a (mod d), (X₀−a)/d ≥ 8, X₁ ≥ 2X₀ − a + 6d 인 구간 [X₀, X₁] 의 클래스 a mod d 전부를 무한히 자주 가지면 죽음. 출처: 프로젝트 main/chart_lemma.md Lemma 1′ (q=1 은 Lopez Corollary I). | PROVED (기존, 인용) | NOTES.md §19.4, main:chart_lemma.md §2b | (증명) |
| R31 비주기 {3,4} Theorem C 족 (교대 부분 경우) | sturm34 (Sturmian, 4-간격 빈도 β = 2−φ = 0.382, 기반 밀도 0.296, 구멍 뒤 0.262), rand34 (i.i.d. {3,4}, 빈도 1/2; 씨앗 1–3), 교대 소유, ε = 1/12 회전 구멍: SPLIT 축 (a) 분할 floor, (b) 블록 경계를 걸치는 것 포함 모든 비 2 창에서 각 팀 ≥ 1/4 (최악 0.250 / 0.2585), (c) 소수 간격 ≥ 3, (d) mod 4·mod 8 모든 클래스 두 색(t = 6–14; rand34 씨앗 2 는 t = 6 에서 하나 예외) 모두 만족. q ≤ 64 클래스 단면의 최소 예외 수가 t = 12, 13, 14 에서 6, 25, 63 (sturm) / 9, 18, 45 (rand) 로 커짐 → 고정 법 Cor. 3·Lemma OCT 밖(KNOWN_RESULTS §E 관문 통과). Theorem C 증명은 기반의 잔여류 구조를 쓰지 않으므로 이 족들도 모든 유한 반사점 집합에 대해 궤도 없음. | FINITE 점검 (t ≤ 14) + PROVED (궤도 없음, Theorem C 의 기반 무관성) | NOTES.md §21.1, data/e53_split_axes.jsonl | `python3 code/e53_split_axes.py sturm34 const:0.083333 1 14` |
| R32 정확 SAT: 비주기 족의 R18 형 창 UNSAT (h = 9–12) | Π_r = X∩[1,64]∩(r mod q) 를 먼저, 창 W = X∩(7/8·2^h, 9/4·2^h]∩(r mod q) (q = 2^{h−8}, ≤ 231 값), 모든 3-AP 금지 + 즉시 추이성, 완전 판정: sturm34·rand34 모두 A·B, h = 9,10,11,12 전부 UNSAT (각 ≤ 13 초); 대조 det34 전부 UNSAT, ROT4 전부 SAT. 추가: rand34 씨앗 2·3, sturm34 β = 0.5 UNSAT; β = 0.2 의 B h=12 (96값 클래스 창) 는 SAT. 어떤 UNSAT 사례도 인스턴스 안 앵커로 만든 Theorem I 차트 창을 포함하지 않음(e57). 정확 MUS: 창 전체(비 2.56)와 값의 ~70 %(소수·다수 블록 반반)를 쓰고, 그 클래스의 반사점을 거의 전부 사용, 크기 195–380 (n ≈ 145 고정). 높이 ≥ 13 과 q 고정 지속성은 미시험. | FINITE-UNSAT (h ≤ 12, 클래스 제한 창) | NOTES.md §21.2–21.3, data/e54_exact_window.jsonl, data/e56_mus_window.jsonl, data/e57_theoremI_cover.jsonl | `EAGER_MAX=240 python3 code/e54_exact_window.py sturm34 const:0.083333 1 A 12 16 3` |
| R33 자라는 법의 chart: 원리적 장애 | Sturmian 기반에서 한 팀이 클래스 구간(값 비 ≥ 2)을 갖는 최소 법 d_t 는 연분수 분자 17, 44, 71, 186 (≈ 2^{t/2}), 무작위는 32→577. chart 사멸은 고정 앵커 쌍을 무한히 많은 창에 재사용해야 하므로(Lemma 1′ 증명의 "큰 M 에서 창은 두 앵커 뒤" 단계), d_t → ∞ 이면 앵커 쌍이 서로 다르고 ω-순서는 각 쌍의 한 원소를 그 창 바로 뒤에 두어 모든 제약을 만족할 수 있음. 앵커를 앞 블록에서 고르는 방식(4번 방 Lemma OCT)도 고정 쌍이 필요해 우회 안 됨. | PROVED-HUMAN (장애 논증) + EMPIRICAL (d_t) | NOTES.md §21.4, data/e55_class_runs.jsonl | `python3 code/e55_class_runs.py sturm34 const:0.083333 9 14 1200` |
| R34 고정 차트 지속성 + 무작위 대조 | 앵커 두 개 (f, g) ⊆ X∩[1,64], q = 47–50 고정, 창 {x ∈ X : x ≡ f (q), 7/8·2^h < x ≤ 9/4·2^h}, 정확 SAT (즉시 추이성 ≤ 320 원소): sturm34 A 는 h = 14, B 는 h = 13–14, rand34 A 는 h = 12–14, B 는 h = 13–14 에서 UNSAT (그 아래는 SAT). 대조: bernalt:0.262 (같은 교대 블록 밀도, 위치 무작위) A h = 14, B h = 13–14 UNSAT; bern50 (i.i.d. ½, 비교대) A·B h = 13–14 UNSAT; det34 B h = 13–14 UNSAT (A h=14 는 416 원소로 중단). 전환은 창 크기(차트 값 ≈ 100–150)에 따라 일어나며 구조와 무관. ∀-쌍(쌍 ≤ 64, 차트 ≤ 120 값): sturm34 1016/1017, rand34 1008/1008, bernalt 1041/1041 쌍에 가젯 — 판별력 없음. | FINITE (h ≤ 14) | NOTES.md §22.1–22.2, data/e58_chart_persist.jsonl | `EAGER_MAX=320 python3 code/e58_chart_persist.py persist sturm34 const:0.083333 B 2 49 10 14` |
| R35 탑·로그 밀도 | 차트 안 최대 탑 T(A, ℓ, d): d = 3 상대 폭 ≤ 0.21 이고 높이에 따라 감소, T3 가정 ℓ ≥ A/4+3 은 h = 9–12 어디서도 미충족(두 족, 모든 쌍 ≤ 64); d = 4 ≤ 0.08. 각 팀의 블록별 로그 몫 ≈ 0.27 / 0.73 → 극한 로그 밀도 0.500 (탑 휴리스틱의 임계값). | FINITE / 계산 | NOTES.md §22.3–22.4, data/e59_towers.jsonl | `python3 code/e59_towers.py sturm34 const:0.083333 9 12` |
| R36 rand34 확률 환원 (Q2 + 마르코프 지배 + 2차 BC) | rand34(ε=1/12 회전 구멍, 블록별 독립 {3,4} 갱신): O₁₀(A 다수)·O₁₁(B 다수)의 상대 팀 구멍 안에 q=50 인 결정적 앵커 쌍 A=(1535,1585), B=(2170,2220) 이 확률 1로 존재. {3,4} 갱신 4상태 마르코프 연쇄(비자명 고유값 반지름 ρ=0.87855)에서 정확 행렬 거듭제곱 P^50(s,0) ∈ [0.285072, 0.286285] (오차 ≤ 6.42×10⁻⁴) → 차트 C_X(f_X, g_X) 가 독립 교대 베르누이 하한 모형 W_dom(M) (소수 옥타브 0.285 − 1/12 구멍, 다수 옥타브 0.713) 을 확률적으로 지배. 블록 독립 + 2차 Borel–Cantelli + Q2 로 ∑_m P(Σ(W_dom(M_m)) UNSAT) = ∞ 이면 거의 확실히 두 팀 모두 비permutable (Observation 5 대비 q=1,2 의 gap-3 지배 깨짐 회피). 실측 정확 SAT: W_dom `[M,4M]` M=16,24,32,48 에서 8, 15, 24, 30/30 UNSAT (100%); 실제 rand34(20씨앗, 결정적 구멍 쌍) A h=11 [1,4]·h=12 [1,3] 20/20 UNSAT, B h=12 [1,3] 19/20, [1,3.5] 20/20 UNSAT. | PROVED-HUMAN (환원) + FINITE (확률 표) | NOTES.md §23.1, data/e60_rand34_prob.jsonl | `python3 code/e60_rand34_prob.py all` |
| R37 rand34 명시적 가젯 족 장애 (§6-1 중단 기준) | W_dom(M) 의 UNSAT 확률 하한을 알려진 명시적 가젯 족의 1차 적률로 증명할 수 없음: (a) 선형 크기 족(Theorem I·T3–T7·구간 사슬)은 poly(M)·p^{Ω(M)}→0; (b) 최소 가젯(M=4..48, 크기 6..17, |g|/log₂M ≈ 2.51–3.04) 전부 정확 유리수 ker(A)=0(강체, 자유도 0)이고, 일반 r-매개변수 O(log M) 족은 α·log₂(1/p_eff) > r 이면 0 으로 수렴; (c) 성장비 독립 창 `[M, M³]` 에 순수 앵커-0 반증자 B_N (|B_N|=log₂N+5, 5줄 증명) + 이진 앵커 사슬을 써도 크기 ≥ 2 log₂s 이고 rand34 교대 블록의 기하평균 밀도 √(10)/7 = 0.4518 < 1/2 (2단계 분기 계수 40/49 = 0.816 < 1, 구멍 포함 0.773 < 1)이라 분기 나무조차 임계 이하로 소멸. 대조로 무작위 UNSAT 창(bern50·bernalt_mM, M=24,32,48)의 MUS 13건 전부 ker_dim=0 이고 창의 59–86% (Θ(M)) 를 사용 → 전역 무작위 CSP 현상. | PROVED-HUMAN (장애·B_N 증명) + FINITE (MUS·강체성) | NOTES.md §23.2, data/e60_rand34_prob.jsonl | `python3 code/e60_rand34_prob.py mus` |
| R38 sturm34 매개변수 공간·유리 보폭 특이점·균등분포 | 정확 동치식 x ∈ S_base ⟺ {θ(x+1/2)} ∈ (0, θ), θ = (9+√5)/38 ≈ 0.295686 (불일치 0, [9, 2¹⁶]). (a) ∀-쌍 유한 덮기 장애(PROVED-HUMAN): 다수 블록 s→∞ 극한 S_comp(ψ₀, γ) 의 유리 보폭 γ ∈ {1/3, 2/3, 1/4, 3/4, 1/5, 2/5, 3/5, 4/5} 에서 나오는 7개 주기 패턴 전부(밀도 3/4 인 i≢3 mod 4, i≢2 mod 4 포함)가 명시적 무한 유효 순서를 가짐(Lemma 4a 양의 핵 5개 + 2층 v₂(x)/v₂(x−1) 순서 2개; X=300 검증). θ 가 무리수이므로 {qθ mod 1} 조밀 → 임의 X₀ 에 대해 실제 sturm34 쌍 (f, f+q) 이 [2, X₀] 에서 SAT (실제 증인: γ≈1/4 q=197 f=281015, γ≈1/5 q=2828 f=4762702, X₀=200 까지 SAT); 발산 곡선 X_min(ε)→∞ (γ=1/4+ε: 32→>250). 소수 블록 극한 S_base(ψ₀, θ) 도 X=300 전부 SAT. → case2_frontier §4 형 유한 덮기 불가. (b) ∃-쌍(q=1: A=(18,19), B=(11,12)): γ=θ 고정으로 특이점 제거, 이차 무리수 θ 의 균등분포로 밑-2 정규성 없이 모든 위상 조밀 방문; 실측 `[M,4M]` M∈[32,79] A 24/24·B 23/24 UNSAT. 단 M→∞ 에서 Theorem 4 가 유한 가젯을 금지하고 구멍(비 1.0595) 밖 최대 연속 구간 길이가 3 이라 현 매개변수 증명기 적용 불가. | PROVED-HUMAN (특이점 장애) + FINITE (증인·균등분포) | NOTES.md §23.3, data/e61_sturm34_param.jsonl | `python3 code/e61_sturm34_param.py all` |
| R20 교대 검열 탐색 | 교대 소유 + gap-3 + 밀도 ≥1/4: 깊이 2 사슬 금지 검열은 시험한 모든 (F,u₀) 에서 UNSAT(자유 소유는 SAT); 깊이 3, F=64 에서 소수 간격 상한 6–96 은 UNSAT, 192/무상한은 SAT (h4096). | FINITE-UNSAT | NOTES.md §11.3–11.4, data/e16_s5alt.jsonl | `python3 code/e16_s5alt.py alt 4096 3 64 256 1200 4 24` |

Round 11 추가 파일(가장 큰 것): data/e28_core.jsonl 339,371 B, export/samples/rand345_s1_k6_t6_16.json 575,907 B, export/samples/det34_k6_t6_16.json 567,008 B — sha256 은 아래 "Round 11 파일 목록".

## 3. 정의와 가정
- 블록: §11 이후 O_t = (2^t, 2^{t+1}]. §1–§10 의 LP 실험은 B_j = (M0·2^j, M0·2^{j+1}], 앵커 j = B_j∪B_{j+1}∪B_{j+2}.
- **범위 (R15, PM 정정; pm/KNOWN_RESULTS.md §B): 교대 소유는 GAP-AFFORD‴-SPLIT 의 축이 아니다. ALT-ORBIT, 궤도 구속, Theorem C·D, R23/R26/R28, R31–R32 의 족은 모두 교대 소유를 가정하므로 SPLIT 의 교대 부분 경우에만 적용된다.** 4번 방 rot8irr(교대형 아님)와 비교할 때 이 차이를 둔다.
- 교대 소유(MmM/mMm): t ≥ t₁ 에서 한 팀이 O_t 의 소수이고 소수 소유자가 t 마다 바뀜. **다른 방(~/gapafford, 1·2·4번 방)의 MmM/mMm 인코딩은 읽지 않았고 이 문장으로 재정의함.**
- gap-3: 블록 소수의 서로 다른 두 값 차가 ≥3. 소수 밀도 ρ_t = |소수∩O_t|/2^t. 밀도 하한(1/4)은 e16 검열 탐색(R20)에서만 쓰고, R9/R11/R13–R15 는 쓰지 않음(R13 은 결과로 ≥1/4 를 만족).
- 구멍: X 소수 블록에서 X 가 없는 최대 연속 구간. hole_X(t) = 그 최대 길이.
- 로그 위치 λ(x) = log₂x mod 1, 로그 호 = 원 ℝ/ℤ 의 호. 구멍의 로그 호 = 그 구간의 λ 상.
- 상대 빈틈 질량 μ_X^{(K)}(t) = 길이 ≥K 인 구멍들의 로그 호 측도 합. gap-3 소수에선 대략 1−3ρ_t 와 같음 — **2번 방의 "빈틈 질량 ≥ 1−3ρ−o(1)" 과 같은 양인지는 그 방 정의 확인 필요.**
- 궤도: u_{k+1} = 2u_k − f_k, f_k ∈ F(유한, 같은 팀), 모든 u_k 같은 팀. permutable = 단조 3-AP 없는 ω-순서(각 원소 선행자 유한) 존재. lem:orbit = Wkasel paper/main.tex 의 Orbit obstruction.
- 지불(R16–R18): Π 를 초기 구간으로 둘 때 x 보다 먼저 와야 하는 더 큰 값의 수 |Desc_Π(x)|. **2·4번 방의 DOUBLING-BRIDGE / ALT-SPARSE-PAY 정확한 정의는 받지 못함 — "놓인 반사점 z ≺ x ⇒ 2x−z ≺ x" 로 정식화.**
- δ_j = D_j/(|B_j|+|B_{j+1}|) (값 단위 강제 변위 비율), D_j = 앵커 j 창의 최소 변위 값 수(CP-SAT).

## 4. 철회·막다른 길
- RETRACTED: "Sherali–Adams 2단계가 x≡1/2 를 자른다"(§5 제안) — HULL-HALF 로 원리상 불가능, 수치로도 λ 불변.
- RETRACTED: R2 초안 하한 μ ≥ |T∩B1|·|B0|/3 — H-삼중쌍 위치를 잘못 셈, 5ρM²/12 로 정정.
- 막다른 길: 유한 LP/유량 장부로 AFFORD′ 닫기 (L0–L5). 다시 하지 말 것.
- 막다른 길: "교대 소유만으로 초임계(궤도 강제)" — 깊이 3 검열이 SAT 라 거짓. 간격 상한이 함께 있어야 함(→ ALT-ORBIT).
- 막다른 길: 궤도 논법으로 양의 상대 빈틈 질량 강제 — Theorem C 가 반례.
- 고정 거리 단방향 prefix 제약 F(s) 를 ω 결과처럼 쓰는 것: 무작위 밀도 1/2 대조군도 죽어 ω 결과가 아님.
- 주의: §1–§10 의 무작위/격자 시험 색칠은 모두 lem:orbit 으로 이미 죽는 색칠이었음(§11.2). 그 위의 LP 수치는 창 단위로는 맞지만 후보 쌍은 아님.

- RETRACTED (커밋 전): "e29 주기 42 전이로 모순이 k=42,84,126 에서 재현" — CP-SAT 의 최소 특수해가 e = v 자체라 c = 0, 전이된 코어가 원래 코어였음(공허). 강체성(R22a)이 원인.
- 정정: R13 의 "밀도 ≥ 2/7 − ε_t ≥ 1/4" 는 산술 오류 — 로그 호 [a,a+ε) 는 정수의 2^a(2^ε−1) 비율(최대 2−2^{1−ε})을 덮음. 밀도 1/4 는 ε ≤ 0.0931 에서만 보장.
- 정정: Round 10 의 R18 (ε = 6/t) 은 Theorem C 가정 밖. 가정 안 재시험이 새 R18.
- 막다른 길: 한 코어를 주기(42)로 옮겨 모든 높이 증명 — 강체성 때문에 불가.

- 정정 (2번 방 검토 77f5832, Theorem C (a)): 밀도 주장 — R11 에서 이미 한 정정(ε ≤ 0.093, 권장 1/12)과 같음을 확인. 2번 방 실측 최소 0.2471 은 공식 0.2474 에 이산 경계 효과가 더해진 값.
- 정정 (Theorem C (b)): "μ(t)=ε_t(1+o(1)), 즉 1−3ρ_t→0" 철회 — {3,4} 기반에선 1−3ρ ≥ 1/7. §13 서두의 μ≈1−3ρ 동일시와 §13.4 문장을 μ^{(K)}(K≥5) 기준으로 고침(선형 측도에선 μ^{(K)} ∈ [0.69,1.39]·ε_t).
- 정정 (Theorem C (c)): 일반 ε_t 증명의 틈 인정 — "계단 보조정리"로 보강하고 진술에 정규성 (R) 추가. ε=1/10 고정·1/12 고정·κ/t 에서 궤도 없음 증명됨. 상수 e^{20}→e^{40} 정정(결론 무영향).
- 정정 (Theorem A 둘째 경우): "interior 유지" 를 명시 — 상대 위치 [1/4,3/4] 시작, 2^{t₀} ≥ 16(max F + c) 이면 표류 합 ≤ 1/16 이라 매 단계 interior.
- 막다른 길: Lemma W 를 Kasel Z(M) 으로 환원(전파가 Z 형 블록 선행을 만들지 않음), 잔여류 반분 하강(홀수 차 쌍에서 반사점 1개로 줄어듦).

- 정정 (R13, PM 발견): R25 의 "임계 창 비 ≈3.069" 는 전파 엔진의 경계일 뿐 — 정확 SAT 경계는 T = 2N+7 부근(N ≤ 28). 엔진 모순 자료 자체는 건전하므로 유지.
- 보류(R13): W₀ 의 손 구조 증명(자기상사 배치) — Kasel RESISTS 영역의 손 증명과 같은 문제라 우선순위 낮춤.

- 정정 (R14): PM 의 W₀* ("(N, 2N+7] 은 N ≥ N₁ 에서 UNSAT") 는 거짓 — N = 7, 15, 23 과 N ≡ 1 (mod 8) 의 9, 17, …, 121 (65 제외) 에서 SAT (정확 SAT, Lopez §6·1번 방 Prop W 와 일치). 맞는 진술은 2N+8 이고 이미 Lopez Theorem I(Lean).
- 정리 (R14): R26 의 1번 방 R1 의존은 R28 로 제거됨(R26 은 R28 의 특수 경우). 구멍 뚫린 ThFG 명세(§7)는 λ=0 을 감싸는 구멍에만 필요.

- 정정 (R15): R23/R26/R28 은 main Cor. 3 (q = 7, C = 0) 에 포섭됨 — det34 기반 교대 색칠은 다수 블록에서 다수 팀이 다섯 잔여류 단면을 통째로 가짐. R28 의 "λ=0 을 감싸는 구멍은 미포함" 진술 철회(앵커 a ≥ 43 이면 창이 비 2 미만으로 들어감; e52 의 t = 11 창이 그 예였고 작은 t 효과가 아님).
- 막다른 길 (R15): 자라는 법의 chart (R33).

- 정정 (R16): ROT4 는 Lopez Corollary P 로 죽는 색칠이라 "살아 있는" 대조군이 아님 — R32 의 ROT4 SAT 는 그 인스턴스 형태에서 모순이 안 잡혔다는 뜻일 뿐. 대조군을 비구조 무작위 집합(bernalt, bern50)으로 교체.
- 정정 (R16): R32 의 신호는 구조 특유가 아님 — 같은 밀도의 무작위 집합도 같은 높이에서 UNSAT (R34).

- 막다른 길 (R17, §6-1 중단 기준): `rand34` 의 창 UNSAT 확률 하한을 **명시적 가젯 족의 1차 적률(합사건/유한 매개변수 족/성장비 이진 사슬)** 로 증명하는 길 — 알려진 모든 족(선형 크기, 강체 O(log M), 성장비 B_N + 이진 사슬)이 기대값 → 0 으로 수렴하며, 무작위 창 MUS 자체가 창의 59–86%(Θ(M))를 쓰는 전역 현상(R37).
- 막다른 길 (R17, §6-2): `sturm34` 에 `case2_frontier` §4 형 **∀-쌍 유한 좌표 매개변수 덮기**를 옮기는 길 — 유리 보폭 특이점(γ = 1/3, 1/4, 1/5, …)의 7개 주기 패턴이 명시적 무한 유효 순서를 갖고 {qθ mod 1} 조밀성으로 임의 X₀ 까지 SAT 인 실제 쌍이 무한히 많음(R38a).

## 5. 지금 실행 중인 작업
없음. (e31 의 h=14 A 는 1500 s 시간 초과로 중단 — 등급 영향 없음.)

## 6. 다음 태스크 제안 (우선순위순, 최대 3개)
1. **독립 교대 베르누이 모형 `W_dom(M)` 의 전역 확률 하한 (1차 적률 외 경로)** — 목표: R36 으로 `rand34` 가 환원된 순수 독립 모형 `W_dom(M)` (또는 더 단순한 `Bernoulli(p)` on `[M, 4M]`) 에서, 명시적 가젯 족 대신 **허용 가능한 AP-free 순서 수(엔트로피) 대 앵커-1 + 3-AP 제약의 1차 적률/컨테이너/상위밀도 세기**로 $\mathbb{P}(\Sigma(W) \text{ SAT}) \to 0$ (또는 $< 1 - p_0$) 을 증명할 수 있는지 탐색. 중단 기준: 2-adic/홀짝 분할 순서 족의 크기가 제약 소거를 이기면 그 정확한 이유 기록. 자기 평가: 성공 시 `rand34` 의 무조건 확률-1 사멸(R36 결합) 완결.
2. **긴 구간 없는 조밀 집합용 매개변수 가젯 / ∃-쌍 `sturm34` 공략** — 목표: R38b 의 q=1 고정 차트(구멍 밖 최대 연속 구간 길이 3)에서 `ladder_prover` 의 구간 매크로(zigzag/flood/quarter)를 "확률적/주기적/Sturmian 결손을 허용하는 약화된 사다리 매크로"로 일반화할 수 있는지 검토, 또는 `W_dom(M)` 의 전역 모순(1번)이 의사무작위/Sturmian 불일치(discrepancy) 경계로 결정적 전이되는지 탐색. 중단 기준: 결손 허용 매크로가 SAT 대조군(`mod4_012` 등 밀도 3/4)을 못 가르면 기록.
3. **보류 (지시대로)**: λ=0 구멍(해소), 논문 골격, Lean 진술, 일반 기반 진술 후보.

## 7. 다른 방과의 접점
- 받아야 할 것: 2번 방 DOUBLING-BRIDGE 가젯의 정확한 정의(반사점 크기 범위, 창 크기, 사용하는 AP 종류)와 "빈틈 질량" 정의; 4번 방 ALT-SPARSE-PAY 의 지불·미루기 정의; 1번 방의 MmM/mMm 인코딩.
- 줄 수 있는 것: Theorem C 회전 구멍 색칠 생성기(code/e22_sweep.py, 결정적 기반은 e26 의 BASE=det34) — 궤도로는 안 죽는 리트머스 시험지; Prop P(다리 닫힘 = 궤도 이론) — 닫힘만 쓰는 다리 논증은 이 색칠을 못 죽임; 건전한 다리+AP+추이성 전파기 code/e26_forced_order.py(ABJ 건전성 대조 포함); Theorem D 의 덮개 조건(아래 Q2)을 가정으로 쓸 수 있음.

- 4번 방(room4-cex, 읽기 전용) Lemma EP = 이 방의 다리 시드 규칙에 Π = {z0, z0′} 을 넣은 것, 결론은 Prop P 의 강제 관계 한 단계. Prop P 상 닫힘만으로는 모순 불가 → 4번 방은 단일 사용(장부 프록시)을 더하고, 이 방은 AP 가운데 규칙+추이성만 더해 장부 없는 순수 순서 모순을 얻음(NOTES §16.5). 공통 핵심: 차이가 작은 이른 반사점 쌍; 반사점 하나로는 둘 다 안 됨.
- 4번 방 0ccdba8 (읽기 전용, STATUS R24–R29·§8): TC-L5 는 Theorem C 족(ε ≤ 1/10)에서 큰 소수 이음매마다 double duty 를 강제하지만 Kasel 에선 가격(NG4)이라 모순 아님; 절제 결과 모순 재료는 단일 사용이고 WMD(=다리 닫힘)만으로는 30/30 SAT — Prop P 와 일치. 따라서 장부 없이 Theorem C 족을 죽이는 길은 R18 형 순수 순서 모순뿐이며, R18 은 단일 사용을 숨겨 쓰지 않음(위 감사). R27/R28 과 R18 은 충돌하지 않음: 그쪽 모형엔 놓인 Π 가 없고 WMD 는 존재형(값마다 다리 하나), R18 은 Π 를 먼저 두고 모든 다리 + AP 가운데 규칙을 함께 씀(NOTES §16.7).
- **1번 방에 줄 것 (R13, 구멍 뚫린 ThFG 명세 — R14: R28 로 det34 의 비감싸기 구멍은 불필요해짐, λ=0 을 감싸는 구멍에만 필요)**: ThFG_H(q, q+1; L, I) — [1,L] ∖ I 의 단조 3-AP 없는 순서, 팬 단위 (2a+r) ≺ a (r ∈ {q, q+1}, a, 2a+r ∈ [1,L] ∖ I), I = [⌈αL⌉, ⌊βL⌋], α = x(2^{h₀} − 1), β = x(2^{h₀+ε} − 1). 매개변수: x = q/L ∈ [0.30, 0.46], h₀ ∈ [0, log₂(1+1/x) − ε] (구멍의 창 안 상대 로그 위치), ε = 1/10 (+O(1/L)), 두 계열·모든 잉여류, p = q+1 (g = 1). 요청: 이 콤팩트 매개변수 집합에서 L ≥ L₀ 이면 UNSAT. 이게 증명되면 R26 과 같은 논증으로 det34 기반·임의 위치 구멍(폭 ≤ 1/10) 색칠 전체가 사멸(NOTES §18.3, docs/lemmaW.md §10). 3번 방 쪽 자료: 정확 SAT 로 구멍 W₀ = 구멍 ThFG 72건 일치(e48).
- 1번 방에서 받은 것(읽기 전용): R1 진술(44f241f), code/fan.py 의 sat_fan(교차 판정용, e48·e49 에서 사용).
- 줄 수 있는 것(갱신): export/theoremC.py + export/README.md (Theorem C 색칠 생성기, mod 4·mod 7 클래스별 밀도·간격 표).

## 8. PM 질문 답변 (Round 16)
**Q9. sturm34·rand34 의 UNSAT 은 (i) T3 탑, (ii) 구간 사슬, (iii) 그 밖 중 무엇인가.** (iii) 입니다. (i) 아님: 모든 쌍 ≤ 64 의 차트에서 X 가 가진 깊이 3 탑의 최대 상대 폭은 0.21 이하이고 높이에 따라 줄며, 증명된 T3 의 가정 ℓ ≥ A/4 + 3 은 h = 9–12 어디서도 충족되지 않습니다(깊이 4 는 ≤ 0.08). 각 팀의 로그 밀도는 극한에서 정확히 0.500(블록 몫 0.27 / 0.73)으로 탑 휴리스틱의 임계값이라, 탑이 없는 것과 맞습니다. (ii) 아님: 상대 팀 소수 점이 클래스 연속 구간을 평균 4 값마다 끊어 차트 안 완전 구간이 길어야 ≈ 20 이고, 구간 사슬 가젯의 전제(길이 ≥ γs 인 구간들)가 없습니다. 실제 메커니즘은 case2_frontier §3–5 의 8칸 색칠에서 본 것과 같은 계열 — 긴 구간 없이도 조밀한 차트 집합이 크기 ≈ log 의 일반 가젯(Theorem 4 가 요구하는 크기)을 품는 현상 — 이고, 결정적으로 같은 블록 밀도의 비구조 무작위 집합(교대 bernalt, 비교대 bern50)도 고정 차트(q ≈ 50)에서 sturm34·rand34 와 같은 높이(h = 13–14)에 UNSAT 이 됩니다. 그래서 이 족의 UNSAT 은 Sturmian·{3,4} 간격 구조에서 오는 것이 아니라 "밀도 ≈ 1/2 인 팀 창은 충분히 크면 가젯을 품는다" 는 일반 현상의 사례입니다. (i) 이 아니므로 "모든 높이 사멸까지 남은 단계" 는 T3 조건부 형태로는 주어지지 않고, 대신 rand34 는 Observation 5 + 독립 창에 대한 Borel–Cantelli 로 "가젯 포함 확률의 균일한 양의 하한" 보조정리 하나에 환원되며(§6-1), sturm34 는 그 결정적 판본(위상 균등분포 + 매개변수 덮기)이 필요합니다(§6-2).

## 8. PM 질문 답변 (Round 15)
**Q8. 비주기 기반 Theorem C 족은 SPLIT 축을 만족하는가, 정확 SAT 로 높이에 따라 죽는 신호가 있는가, 그 메커니즘은 chart lemma·R28 과 어떻게 다른가.** 만족합니다(교대 부분 경우로서): Sturmian {3,4}(4-간격 빈도 0.382)와 무작위 {3,4}(빈도 1/2) 기반에 ε = 1/12 회전 구멍을 넣으면 t = 6–14 에서 축 (a)–(d) 를 모두 지키고(축 (b) 는 블록 경계를 걸치는 모든 비 2 창까지 점검, 최악 0.250/0.2585), 모든 고정 법 q ≤ 64 에서 클래스 단면 예외가 높이마다 커져 Cor. 3·Lemma OCT 밖이며, Theorem C 의 궤도 차단은 기반의 잔여류 구조를 쓰지 않으므로 그대로 성립합니다. 죽는 신호는 있습니다: Π = X∩[1,64] 를 먼저 둔 R18 형 창(클래스 r mod 2^{h−8} 로 줄인 비 2.57 창)이 h = 9–12 에서 두 족·두 팀 모두 정확 SAT 로 UNSAT 이고, 같은 인스턴스 형태에서 ROT4 는 전부 SAT 입니다. 메커니즘은 chart lemma·R28 과 다릅니다. (i) 어떤 UNSAT 사례에도 인스턴스 안 반사점 쌍으로 만든 Theorem I 차트 창(한 잔여류를 비 2 구간 동안 통째로)이 없고, (ii) 정확 MUS 는 창 전체와 값의 약 70 % 를 소수·다수 블록에서 반반 쓰며 그 클래스의 반사점을 거의 다 씁니다 — "한 클래스 구간 + 고정 앵커 두 개" 가 아니라 "조밀한 팀 창 + 여러 개의 고정 초기 반사점" 입니다. 한편 chart 를 법 d_t (Sturmian 연분수 분자 17, 44, 71, 186…) 로 높이마다 바꾸는 길은 앵커 쌍이 고정되지 않아 원리적으로 막힙니다(R33). 남은 질문은 이 UNSAT 이 같은 고정 Π 로 모든 높이에서 지속되는지이고(Q2 에 의해 그것이 곧 사멸), 지금 자료(h ≤ 12, q 가 높이와 함께 커지는 클래스 제한)로는 판정할 수 없습니다.

## 8. PM 질문 답변 (Round 14)
**Q6. W₀* 의 증명 상태와, 증명되면 R26/R28 이 1번 방 의존 없이 무엇을 주는가.** PM 이 적은 형태(창 (N, 2N+7])는 **거짓**입니다: 정확 SAT 로 N = 2..128 을 전부 재 보니 (N, 2N+7] 이 SAT 인 N 이 N = 7, 15, 23 과 N ≡ 1 (mod 8) 인 9, 17, 25, 33, 41, 49, 57, 73, 81, 89, 97, 105, 113, 121 (65 만 예외) 에 있고, 이는 Lopez et al. docs/proof.md §6 의 [M, 2M+5] 가능 목록과 1번 방 Proposition W 와 정확히 같습니다. PM 이 잰 N(36, 40, 48, 56, 64, 80, 96)은 모두 ≢ 1 (mod 8) 이라 보이지 않았던 것입니다. 맞는 형태는 창 (N, 2N+8] 이고, 이것은 **이미 증명돼 있습니다**: M = N+1 로 두면 정확히 Lopez et al. 의 Theorem I(Lean 4, `Erdos197Interval.gadget`, sorry 없음)입니다. 그 손 증명은 Kasel 의 사다리 보조정리(zigzag·flood)로 전 구간에 "선도 홀짝"을 세운 뒤 M mod 8 × 선도 홀짝 16 경우를 두 메커니즘으로 닫는 구조이고, 우리 정확 MUS 가 N 에 선형(≈2.7L)이며 창 거의 전부를 쓰는 것과 맞습니다. 이것으로 1번 방 의존 없이 얻는 것: **R28** — det34 기반 교대 색칠에서 무한히 많은 소수 블록의 구멍이 λ=0 을 감싸지 않으면(폭 임의, 고정 위치든 회전이든) 두 팀 모두 permutable 아님. R26(회전 구멍)은 R28 의 특수 경우가 되어 무조건 정리가 됩니다. 의존성은 Lopez Theorem I(Lean), 차트 따름정리(R30), 클래스 run 보조정리, Q2 뿐입니다. 남는 것은 거의 모든 블록에서 λ=0 을 감싸는 구멍(그때는 클래스 run 이 비 2 조각들로 끊겨 [M, 2M+6] 이 들어가지 않음)입니다.

**Q7. 일반형 (4번 방 격자 색칠용).** W₀(2N+8 판) = Theorem I 에서 다음이 정확히 따라나옵니다(R30, 프로젝트 main/chart_lemma.md 의 Lemma 1′ 과 같은 진술). *T 가 permutable 이고 a, a+d ∈ T 이면, {a + d·i : M ≤ i ≤ 2M+6} ⊆ T 인 M ≥ 8 은 유한개다.* 증명: ω-순서에서 a, a+d 의 선행자는 유한하므로 큰 M 에서 창 전체가 a, a+d 뒤에 옴(Q2). e ∈ {0,1}, j ≤ 3 에 대해 (a + de, a + d(M+j), a + d(2M+2j−e)) 는 T 안의 3-AP 이고(꼭대기 ≤ a + d(2M+6)) a + de 가 먼저이므로 a + d(2M+2j−e) ≺ a + d(M+j). 차트 i ↦ a + di 로 [M, 2M+6] 의 순서를 읽으면 단조 3-AP 없음과 여덟 앵커 제약을 모두 만족 — Theorem I 에 모순. **값 형태**: X₀ ≡ a (mod d), (X₀ − a)/d ≥ 8, X₁ ≥ 2X₀ − a + 6d 인 구간 [X₀, X₁] 에서 T 가 잔여류 a mod d 를 통째로 가지는 일이 무한히 많이 일어나면 T 는 죽는다(구간의 값 비는 (2X₀ − a + 6d)/X₀ = 2 + (6d − a)/X₀ = 2 + O(1/N)). 주의: 두 앵커 a, a+d 는 고정이어야 하고(M 에 따라 바뀌면 안 됨), "비 2 + O(1/N)" 의 +6d 는 줄일 수 없음(+5d 판은 Prop W 처럼 무한히 많은 M 에서 성립 안 할 것으로 보임).

## 8b. PM 질문 답변 (Round 13)
**Q5. R26 이 성립한다면, 교대 영역 GAP-AFFORD′ 에 대해 정확히 무엇이 증명됐고 무엇이 남았나.** 교대 소유·gap-3 영역에서 3번 방이 증명한 것은 세 겹입니다. (1) 궤도 쪽은 완전히 정리됐습니다: ALT-ORBIT(사람 증명)는 두 팀이 permutable 이면 다수 블록 4연속과 긴 소수 구멍이 끝없이 나타나야 함을 보이고, Theorem D(덮개 법칙의 필요성)와 Theorem C(충분성, 회전 구멍 — 정정된 가정 ε_t ≤ 1/10, Σε 발산, 정규성 (R))는 lem:orbit 이 죽일 수 있는 색칠을 정확히 "긴 구멍의 로그 호가 원을 끝없이 다시 덮지 못하는 색칠"로 특징짓습니다. (2) 궤도가 못 죽이는 대표 족인 det34 기반 회전 구멍 Theorem C 색칠은, 장부 없이 "3-AP 금지 + 유한 선행자" 만으로, 1번 방 R1(증명기 건전성)에 조건부로 두 팀 모두 비permutable 입니다(R26 = 구멍 회피 창 + R27(W₀ = ThFG) + R23 의 클래스 환원 + Q2). (3) 같은 색칠을 구멍 위치 무관하게 죽이는 일은 Lemma W₀(구멍 있는 경우) 하나로 환원돼 있습니다(R23). 남는 것: (i) **임의 위치 구멍** — 회전하지 않고 매 블록 나쁜 위치(예: φ ≡ 0.45)에 고정된 구멍은 구멍 회피 창이 없어 구멍 뚫린 ThFG(§7 명세)가 필요하고, 이것은 1번 방 증명기에 넘긴 미해결입니다. (ii) **비격자 기반** — 무작위 {3,4,5} 나 비주기 {3,4} 간격처럼 소수가 잔여류 합집합이 아닌 기반에서는 "두 블록 동안 팀이 통째로 갖는 클래스" 가 없어 R23/R26 의 환원이 성립하지 않습니다(유한 증거는 모순이 나지만 환원 정리 없음; §6-3 의 일반 진술 후보가 필요). (iii) **비교대** — 소유가 블록마다 바뀌지 않는 패턴(S5 해처럼 소유가 길게 고정)은 이 방 결과 전체의 범위 밖입니다. 그리고 GAP-AFFORD′ 자체(T-TEL″ 발행을 일회용 값으로 영원히 지불할 수 없다는 장부 진술)는 닫지 않았습니다: R26 은 그 장부가 다루는 색칠 중 교대·격자 기반·회전 구멍 부분을 순서 논증으로 제거하는 결과입니다.

## 8. PM 질문 답변 (Round 12)
**Q3. Lemma W 는 알려진 결과인가, Z(M) 의 따름정리인가, 새 진술인가?** 우리가 읽은 범위(Kasel 논문 a62a839 의 Z(M)·lem:orbit·DEGS 언급, Kasel notes 의 Geneson 정리; Geneson PDF 원문은 승인 대기로 못 읽음)에서는 **새 진술**입니다.
- DEGS(= lem:orbit, F={1,2})는 무한 하강 사슬로 모순을 냅니다. Prop P 에 따라 놓인 반사점만으로 강제되는 관계는 유한 창 안에서 비순환이므로, W 처럼 한 창 안에서 나는 모순은 그 메커니즘으로는 안 나옵니다(AP 가운데 규칙이 필수). 따름정리 아님.
- Z(M) 도 유한·국소이고 "먼저 놓인 원소가 완성 값을 앞당긴다"는 점은 같지만, 블록 하나 전체(≈M/4 개 반사점)를 먼저 두고 한 옥타브 창을 봅니다. W 는 반사점 2개, ≈1.62 옥타브 창, 구멍 허용입니다. Z(M) 의 창을 반사점 쌍 기준으로 평행이동하면 비가 ≤7/3 < 3.069 라 W 가 적용되지 않고, 거꾸로 W 의 전파는 Z 형 블록 선행을 만들지 않습니다(e44). 서로 함의하지 않습니다. Kasel 의 반분 하강은 부분적으로만 옮겨집니다(R24).
- Geneson Lemma 4.1 은 양끝을 자른 비 4 블록(인접 옥타브 2배 다리를 피하는 배치)에서 성립하는 일정 짜기라 W 와 모순 없이 들어맞습니다.

**Q4. Lemma W 가 증명되면 R23 으로 무엇이 따라나오나, GAP-AFFORD′ 에서의 위치는?** 정확히 필요한 것은 Lemma W₀(쌍 {0,1}, 창 (N,4N−10], 구멍 폭 ≤1/8 이 n ≤ 2N+6 안) 하나입니다. 그러면 **det34 기반 교대 색칠 — 각 소수 블록 O_t 의 소수가 {x : x ≡ t, t+3 (mod 7)} 에서 폭 ≤1/10 인 로그 호 하나 이하를 뺀 것(호 위치·ε 규칙·위상 임의) — 에서 두 팀 모두 permutable 이 아님**이 따라나옵니다. Σε_t 발산도, 정규성 (R) 도, 밀도 1/4 도 필요 없으므로 Theorem C 족(ε=1/10, 1/12 포함) 전체와 그보다 넓은 족이 덮입니다. 위상 조건은 A 는 t ≢ 11 (mod 14) 인 블록이 무한히 많으면 충분(항상 참), B 는 조건 없음입니다. 범위 밖: 다른 기반(무작위 {3,4,5}, 비주기 {3,4} 간격 등 잔여류 구조가 없는 소수)과 폭이 큰 구멍입니다. GAP-AFFORD′ 전체에서의 위치: 궤도(lem:orbit)로는 죽지 않는 유일한 알려진 시험 족(Theorem C)을 장부 없이 순수 순서 논증으로 죽이는 것이므로, "Case 2 교대 gap-3 영역에서 궤도가 실패하는 곳을 다리+순서가 메운다"는 그림을 잔여류 기반 색칠에 한해 정리로 만듭니다. GAP-AFFORD′ 자체(T-TEL″ 발행을 일회용 값으로 영원히 지불할 수 없다는 장부 진술)는 닫지 않으며, 일반 교대 gap-3 색칠로 가려면 §6-3 의 일반 진술 후보(두 블록 동안 팀이 통째로 갖는 아핀 구간의 존재)가 필요합니다.

## 8a. PM 질문 답변 (Round 11)
**Q1.** R18 의 모순은 "Π 의 마지막 원소" 진술이 아니고, **작은 반사점 쌍 전체가 창 코어보다 먼저 올 수 없다**는 진술입니다. 엔진이 쓰는 가정은 "쓰인 반사점 z 가 쓰인 창 값 x, 2x−z 보다 먼저"뿐이므로, 결론은 "최소 반사점 집합 R 의 어떤 원소 뒤에 창 코어의 어떤 값이 오지 않는다"입니다.
- 최소 R 은 항상 2개 이상(단일 반사점 모순은 시험한 모든 창에서 없음, data/e28_single_reflector.json, e39).
- 높이마다 다름: A — h=9 {5,10}, 10·11 {1,5}, 12·13 {3,7}; B — 9 {4,6}, 10 {4,6,9}, 11·12 {2,6}, 13 {4,8} (창 (2^h,2^{h+2}], ε 없음). ε=1/10 코어: A (9,11] {3,10,13}, A (11,13] {1,5,7}. 반사점 2(=B 의 원소)를 특별히 쓰는 것도 아님.
- 공통점: 모두 X∩[1,16] 안, 차이가 작은 쌍(대개 4). R23 에서는 같은 mod 7 클래스의 두 원소가 쌍 역할. 따라서 모든 높이에 쓸 고정 유한 집합으로 Π = X∩[1,16] (또는 [1,64]) 하나를 쓰면 충분하고, 시험 범위에서는 실제로 그렇게 됨.

**Q2.** (R19 ⇐ R18, 정확히는 "고정 유한 Π 로 무한히 많은 높이에서 모순 ⇒ 비permutable") X 가 3-AP 단조열 없는 ω-순서 ≺ (각 원소의 선행자가 유한) 를 가진다고 하자. Π 는 유한이므로 Q = {y ∈ X : y ⪯ max_≺ Π} 는 **ω-순서의 선행자 유한성 때문에 유한 집합**이다 — 증명에서 유한성을 쓰는 곳은 오직 여기다. 높이 h 를 2^h > max Q 로 잡으면 창 W = X ∩ (2^h, 2^{h+k}] 의 모든 값은 Π 의 모든 원소 뒤에 온다. 그러면 다리 시드(z ∈ Π, y = 2x−z: (z,x,y) 가 3-AP 이고 z 가 먼저이므로 y ≺ x), AP 가운데 규칙(e ≺ m ⇒ e′ ≺ m, m ≺ e ⇒ m ≺ e′), 추이성이 모두 ≺ 에서 참이므로 엔진이 도출한 모든 관계가 ≺ 에서 성립한다. 그 높이에서 엔진이 p ≺ q 와 q ≺ p 를 함께 도출하면 모순이므로, 그런 높이가 max Q 위에 하나라도 있으면 ≺ 는 존재할 수 없다. 따라서 "고정된 Π 에 대해 임의로 큰 높이에서 모순" 이 필요충분한 요구이고, Π 가 높이와 함께 커지면(Q 도 커지므로) 이 논증은 성립하지 않는다 — 그래서 Q1 의 "Π ⊆ X∩[1,16] 고정" 이 중요하다.

**[PM 메모 Round 11 추가] R18 에 단일 사용이 숨어 있는가 — 없음.**
- 엔진(e26, e28)이 쓰는 규칙은 정확히 셋: (seed) z∈Π, x, y=2x−z ∈ X ⇒ y ≺ x; (AP) 팀 내 3-AP (e,m,e′) 에서 e ≺ m ⇒ e′ ≺ m, m ≺ e ⇒ m ≺ e′; (TR) 추이성. 위치 전제는 "Π 가 창 값보다 먼저" 하나뿐이고, 이는 Q2 에서 ω-순서의 선행자 유한성으로 큰 창마다 참이 되는 경우 나눔.
- 쓰지 않는 것: "아래 블록의 같은 팀 값 전부가 변위된 y 보다 앞"(4번 방 단일 사용/all-disp), double duty 금지, 존재형 WMD, 변위·전진 장부, 뒤집힘 개수.
- 검증: e41 이 저장된 유도 13개(ε=1/10 코어 7개 포함)의 모든 단계를 위 세 규칙만으로 다시 확인(실패 0, 팀 소속은 export/theoremC 로 재계산). e41(2) 는 엔진 없이 CP-SAT 위치 모형만으로 ε=1/10 코어 6개(≤100값)가 INFEASIBLE 임을 확인. e42 대조: "Π 먼저" 제약만 빼면 6개 모두 FEASIBLE. 즉 3-AP 금지 외의 재료는 "Π 먼저" 하나.

### Round 11 파일 목록 (이름·크기·sha256)
- `NOTES.md` 83381 B sha256 7c076a4bc9aa5b89e036174a645e61d3401f69fd427831d2d7c98b82f717c61d
- `code/e28_core.py` 8066 B sha256 f9331e12a2a31d04b81bce5f2ec086cd3e7a4b0880cf2529830f274304cdccf8
- `code/e29_transport.py` 4393 B sha256 e6acf71377bca7fd5e98c7a941dc21764efc1158f5786f1a1acc336fe3faa183
- `code/e31_Lstar.py` 1698 B sha256 71e9606f3d1fad543fc85e268af8d24a16c88c544b7431eb325cbf42e93d53ae
- `code/e32_robust.py` 1215 B sha256 e78bc1a3fdfa2b5c4aa182bab97aae5700d0f79efff236a404a4348b5973ab11
- `code/e33_nat_control.py` 873 B sha256 076c8715fdb49efa25e3ab51116183f3ba22c99f273eded984b826ca123d015c
- `code/e34_class_window.py` 1829 B sha256 dbe9790d2e72c8ac7900e7b291b71ee9d826f0fd4d48de0dbd3ef0bca0fffdef
- `code/e35_nat_hole.py` 1549 B sha256 53c8a81cd153e8b5ee4f1e67957e71db27ce3a0f5ba516609c258c1b0f696be3
- `code/e36_eps01.py` 1686 B sha256 63d40da7dd6a43e8870b871ce1f8b9dbb2c0d3749aec3acf7d2153effed61f50
- `code/e37_hole_scan.py` 1710 B sha256 0f73d856342c9c6397e4df11c1d29019768cf7be8f8fda30570089abe3816ca3
- `code/e38_arc_width.py` 1618 B sha256 6b41fb9999675f96f7bb13c7119345fcd94cff2ebfbc2f1cd182869965f37c19
- `code/e39_lemmaW.py` 1437 B sha256 1c0fc00591dd13c3754a6afecb191b746a9eafad49a87a08d8c65dd018828500
- `code/e40_lemmaW_edge.py` 1069 B sha256 6b6df61f0723c50f4f0408ddf272592eb61cfb7643689bbf86954405a304bdba
- `code/run_e36.sh` 259 B sha256 d1961fa730fa4d16fb3f75d7c8e80404603881073742e4be8b8e46bddf621cb2
- `data/e28_core.jsonl` 339371 B sha256 c4fc2d85f3e1ab9e2118277259227e7d739a7f8beaaa8bddda7abe00ef8451ae
- `data/e28_single_reflector.json` 1306 B sha256 293bbd531849cdfa389a41e1766cb78361b9323dc7585729500f1570996f7f6f
- `data/e29_transport.jsonl` 20282 B sha256 a149f4409f4cba9d1e228cd21cd81746d6305e6c37ff245444501381bc65d279
- `data/e31_Lstar.jsonl` 1364 B sha256 ffc2de1ff7ade015606e8835085dafe564bfc6c70cd6d8d3f510756e98746b71
- `data/e32_robust.jsonl` 5776 B sha256 985d3a2f39d77835b8f6aec944d4f7e0e70490990a5b3b6e823ad4a4fb47134f
- `data/e33_nat_control.jsonl` 1359 B sha256 b2b7650ad082c7702e7cc94c561cdeeccd221670fd19c2000390dc7bfa159ecf
- `data/e34_class_window.jsonl` 7572 B sha256 ece3937ea1c541b6c9d258384f1d5f1d070aa8630db7241e3845d8e39b7b5f9b
- `data/e35_nat_hole.jsonl` 5370 B sha256 102338a6b265c1abe050e805273a5f742d0c56acf5e1c7dea41a796786ea8139
- `data/e36_eps01.jsonl` 29574 B sha256 02b394bf7fa626eb6737443f4694f932069ee8a4b2466b0e80300cce070c2de2
- `data/e37_hole_scan.jsonl` 2992 B sha256 fda31c01f9767e0b8bb897ddda0c2a3dfd2f5da480e60a73000c92353bcd9d40
- `data/e38_arc_width.jsonl` 1328 B sha256 13a195a5000a0a1adf5a6d01c0d23dd596730e2249bbe816c113f5767667f622
- `data/e39_lemmaW.jsonl` 15450 B sha256 03098c66238eb717f945ab3a6930df13734934de2361792a3c15358882a972b3
- `data/e39_single_reflector_run.log` 684 B sha256 946216add819d751ca83d7f1d729477517d7aef04a3086799ef7861331a711a3
- `data/e40_lemmaW_edge.jsonl` 13392 B sha256 a26e84f07da16263d16c682f8aca5f4ce31861359d41740a34c70dff69b3c144
- `export/README.md` 6293 B sha256 b2426af530551b7520b58fe91bb7a7f7baaed3a1d90bc7e15893f1e4df49fb7e
- `export/samples/det34_eps01_stats.json` 19312 B sha256 e6b851577f4acdf754b1fa6c76e6e8e21070ffb36dc17ac038a148ceb20a5204
- `export/samples/det34_eps01_table.md` 1720 B sha256 c959e42da1fcf8dbb8b99637371c12fcd1ec2c02321bff85504fcd29105c8fc2
- `export/samples/det34_k6_stats.json` 26446 B sha256 4d41fa2f1e7b3d6b09bb4cf4465cbd17e38902c84cf4edf5e7c334641264ab47
- `export/samples/det34_k6_t6_16.json` 567008 B sha256 a9a8ad24eab650fb126042c19450e26a259dad17cd6905b56635b864aea194fd
- `export/samples/rand345_s1_k6_stats.json` 26760 B sha256 28a11f17b6b9520728198a0ea256a57449f053de77af83cbeb0f4a401e0055a4
- `export/samples/rand345_s1_k6_t6_16.json` 575907 B sha256 3e01453739bce8e511ed237f4f88b84549858cabfcec8e61f81cf3e6fc24deee
- `export/samples/summary_tables.md` 3382 B sha256 1d4a04c66786f93a19ead085188af78b261812b208553c64193efe6ff5d00fce
- `export/theoremC.py` 8025 B sha256 34237d34cd744af449c9eed6e7a08a75bd83c73d2a6ca6026b04689cbe802208
- `code/e41_audit.py` 4617 B sha256 d013fc8bb376eb1042dae615e43dacb63e6efc17fbcbd24155f84d3bc61a5647 (갱신 01:00)
- `code/e42_audit_control.py` 1487 B sha256 846766f49b2023ae6db150c928ce467f6f7c54d3fff901e540e3cc9450b256eb (갱신 01:00)
- `data/e41_audit.jsonl` 2434 B sha256 e2f49765a61ac59512fc5c30166c55ed3fad842038f186f94a1be1cd1daeeed2 (갱신 01:00)
- `data/e42_audit_control.jsonl` 533 B sha256 4f0803775e51b0497d73304b29771aab3732ca233f2d5c23a64c51cf8b3570c8 (갱신 01:00)
- `data/e28_core.jsonl` 339371 B sha256 c4fc2d85f3e1ab9e2118277259227e7d739a7f8beaaa8bddda7abe00ef8451ae (갱신 01:00)
- `NOTES.md` 86024 B sha256 6f96dd5b5758f0db952336a44a6022e2a52c2d49a9666217db5edeeeddf2436d (갱신 01:00)

### Round 12 파일 목록 (이름·크기·sha256)
- `docs/lemmaW.md` 11961 B sha256 adf1f6d3cc844c14ea777b3625b7f156c8d4eb1aa28f58da71ec1b9dd73f1c1a
- `NOTES.md` 99122 B sha256 8981b043d663055bacba13cfdac301115e6a418c0f3625ff5f9a1eda84c9efd0
- `code/lemmaW_check.py` 3035 B sha256 259232b283f07703431a7391034827430b7d83d56b6c421c6038a362ef460a06
- `code/e43_nat_core.py` 1765 B sha256 ef6a8216f84cf04c7480003c679f404a413c1693b3535619504df028cf667555
- `code/e44_zshape.py` 2259 B sha256 f461b2471989c951219783ba262d0129722d662178c7ea344a4289164c013869
- `code/e45_boundaries.py` 2915 B sha256 a528c55df4ecd99153348ec78b9dedc5c2a809be70a8d0edbc80e7b96996780a
- `code/e46_R23_instances.py` 2722 B sha256 4ffa08734fdd002c5cc11e1522db85ae8ffeda2bc7b707200e9e07d25f5b7d1e
- `code/e47_W0.py` 1267 B sha256 91a9837c0097067aea04acfa488e62c7532154c621d6b225478fa4da5e08bc4b
- `data/e43_nat_core.jsonl` 2172 B sha256 0c5749e75e793a11bf326c7e5bbc84a0491cb542a8b91d9e12075717207f76d5
- `data/e44_zshape.jsonl` 432 B sha256 db194e6d00dafd0b07111f7f75b3b348eded7d0f6d4de3737fcb9f2f7624e521
- `data/e45_boundaries.jsonl` 10609 B sha256 f4184c0caba200141fb90ee939827719572446aa4ab41ffc3c4272fbbdf299ab
- `data/e46_R23_instances.jsonl` 5245 B sha256 a18186f8d4fd86fd39e327a453c87052915e1069fc1f47d66b815d2f95f8b09e
- `data/e47_W0.jsonl` 1136 B sha256 d9df8aac9e2c631bd6190c8b78ce7d153a1379d6e290f3a12a96c81c35e8b5c9
- `data/e47_W0_lo_only.jsonl` 1136 B sha256 d9df8aac9e2c631bd6190c8b78ce7d153a1379d6e290f3a12a96c81c35e8b5c9

### Round 13 파일 목록 (이름·크기·sha256)
- `NOTES.md` 109191 B sha256 ead5160c2bdcdaa6fac679024059181ba6cf0c7f178623d2b7bb70c8c6708ab2
- `docs/lemmaW.md` 17631 B sha256 254f54f7f8a657b6e03a73d2f57e1f02f881f40b931e34e47f2d40eb0447b8e9
- `code/e48_W0_exact.py` 4821 B sha256 b760f64cc395e47a94508b1a6f5df5eb991db64e4ea34c004c9d750391d21a3e
- `code/e49_R26_instances.py` 3152 B sha256 83eba76247e76894542a950f0137c60767275f0a5667b9949a5c25a8de35df9f
- `export/theoremC.py` 8141 B sha256 d312edfe74beb3e602187d27b11221df27bc5dc8aa607e533a30396f806de38b
- `data/e48_W0_exact.jsonl` 28985 B sha256 2b7c2ea4948bcab03100ea75ecfe3b53ce3fab2c388f6b36f45513cee3b27ee5
- `data/e49_R26_instances.jsonl` 4924 B sha256 5d16c64d0f6d8c833c665aef2bb09118048e144b5809d40194d61e44b64def6a

### Round 14 파일 목록 (이름·크기·sha256)
- `NOTES.md` 117525 B sha256 8b0f0039e8d86abc0b32254b98349c34c6587f48413ee535fc6b16dc5bfe8d93
- `docs/lemmaW.md` 20675 B sha256 8ba4a8283cf14b0117f15d38c56b04ecffc788b05d4a162e11f1e9d8af8a7d7e
- `code/e50_W0star_thresholds.py` 890 B sha256 a97e96f090f280a94006f813f398202b2a7d58fe75929cfbe85a362f695f58c8
- `code/e51_mus.py` 2564 B sha256 7ae73a41cb2af2d0c677b745a351a6501257008c1955edf5da67a50b28dce5af
- `code/e52_R28_instances.py` 2546 B sha256 051bbc66a09492b98883e6996c9323f9062da77255efcc83a323b7ed0c8bc0d7
- `export/theoremC.py` 8532 B sha256 9a9ad42d3ee236a54704ada3db1e141a6f79c46bae0d5f5b3fe587dada585006
- `data/e50_thresholds.jsonl` 9026 B sha256 f19aec597891afde91ff63094c7ff9ab8e9fd541e0cc53c0163f8445e941e97c
- `data/e51_mus.jsonl` 13923 B sha256 e921ef78a0208dd44b9d3ef5c0a1b837fc0997ac9370acc40655985d6be2ce51
- `data/e52_R28_instances.jsonl` 12110 B sha256 7585b1c63f2373683ad7d8fb4cfa5157c9ce45801b4d086d7431020371a0c1d5

### Round 15 파일 목록 (이름·크기·sha256)
- `NOTES.md` 128070 B sha256 3d87f2b5e4ff2719099fd444dc1a87c8b3b8f0a5b2b6f068793af50684669869
- `export/theoremC.py` 9495 B sha256 96a3ca191f9323969f60348dea11804d2a0b633b1503cf50331917f5f2a7b60a
- `code/e53_split_axes.py` 2503 B sha256 7bc1e2ca50c5441c25e9b7f54eeb7abd9c16b665ef544ef065c16b7c74d9ad79
- `code/e54_exact_window.py` 5272 B sha256 9d856f0c24a5c58015ab4923267f4a13dd85d46f44005b5cbb222bc524e11e61
- `code/e55_class_runs.py` 1718 B sha256 449195376d56daf11e66465be4aa0c4fe28f7b8d1eb40fa2fd784e5e32b0c8e4
- `code/e56_mus_window.py` 3466 B sha256 07079fcf451522dce8bcde9cfdd46891ff2f251b9da961d2cfee850c9fc64c83
- `code/e57_theoremI_cover.py` 1758 B sha256 12db849a9bf800b1f99cb572ad2a2f8ce3d94a9ee1d8e9e0b0fb329fa2be9ab1
- `code/run_e54b.sh` 567 B sha256 06bee47e27930cfbfef1e600d286b977088db9759561cdfbc3d6d7bb58895399
- `data/e53_split_axes.jsonl` 5067 B sha256 6e1752b72d1852022c396f4672f2d2f3d055c70c69c17b61b8ffdcb63b2281fd
- `data/e54_exact_window.jsonl` 9528 B sha256 a9873d9c9c0f35845e2713947e6dad43d4701231903c663a4840b72b73296db2
- `data/e55_class_runs.jsonl` 1530 B sha256 f8d631d4090b1215edfc931bfd7613814eb312557525a3f73b53a0effaa24c2e
- `data/e56_mus_window.jsonl` 32149 B sha256 3d8427446c62e4269b4bb8ae679466cb0556ba0275a3ac5b981b21fafca8bc0a
- `data/e57_theoremI_cover.jsonl` 4443 B sha256 fa804a88ee01848c88468b804787cc493003647e345c49c55591d5696e6aaee6

### Round 16 파일 목록 (이름·크기·sha256)
- `NOTES.md` 134023 B sha256 25c9f073ef05ca7b5bce0a877ab0547858b5d9b65f04adac2b13966fc7bdd25f
- `code/e54_exact_window.py` 5333 B sha256 c2b869c11d090ace6d838cb334da0cce3f827b02923ffb34f0d9721f75ea9a78
- `code/e58_chart_persist.py` 3876 B sha256 e2991787716dc527cf4eb69c49a91c7d57fe7c2f6b2ba701a050ed6af37cece9
- `code/e59_towers.py` 3083 B sha256 df0d0758ceb1d1142abc5a1858b9bd0a1bd0123d0381083c4458ed2aec63b4da
- `data/e58_chart_persist.jsonl` 12795 B sha256 997e308b06d62c41ac4d6ee0bb30574d4706e0fd93862e33296ca65d9c7ce506
- `data/e59_towers.jsonl` 4226 B sha256 eb2c0980f48db32165e07e2d1126f533b6e36d6a84895d863bb0af3f51e231b2

### Round 17 파일 목록 (이름·크기·sha256)
- `NOTES.md` 151218 B sha256 4348af82f6e0a0e59a6e4800e0def5563dc5aa36ce4e4aa1995001e18f3dbb86
- `code/e60_rand34_prob.py` 11728 B sha256 a9324e5f5bab6428e52f95453b6c5124103dd6bcfb74f676c5c5d173d6daaa1c
- `code/e61_sturm34_param.py` 11926 B sha256 4b172bff2283d557915c160c648dc8eca12b2b922424939371c43899f77ec9b1
- `data/e60_rand34_prob.jsonl` 5966 B sha256 e1caffedd911b77236400bc54d1cd9d7b6fac1bca4c89234ce6759c94b64b9c4
- `data/e61_sturm34_param.jsonl` 4300 B sha256 ceea242faba962a7dee62e36baace8906c9ced9dafdf0a4a51578df69f5c6e21

