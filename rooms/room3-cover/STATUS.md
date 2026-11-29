# room3-cover STATUS
- 방/세션: 3번 방 (GAP-AFFORD′ #3 ω 구조) / 갱신: 2026-11-29 22:33 KST / 기준 main 커밋: fc6c74f392b48754a91ba31283149ea88984cd0c

## 1. 한 줄 요약
유한 LP/유량 장부 경로는 구조적으로 막힘(L0–L5)을 확정했고, ω 쪽에서는 교대 소유 gap-3 색칠에 대해 ALT-ORBIT과 덮개 법칙(궤도 소멸 ⟺ 로그 원의 꼬리 덮개; 빈틈 질량 합 발산은 필요, 질량 자체는 0으로 가도 됨)을 사람 증명으로 완결했으며, 궤도를 피하는 회전 구멍 색칠(Theorem C)은 다리+AP 순서 전파에서 시험한 모든 창(2⁹–2¹⁶)마다 모순이 남(모든 높이 증명은 미완).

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
| R13 Theorem C | ε_t∈(0,1/10], 각 홀짝 부류에서 Σε_t=∞ 이면, 기반 {3,4}-간격(밀도 ≥2/7) 소수에서 로그 호 H_t(폭 ε_t, 반씩 겹치며 회전)를 비운 교대 색칠은 밀도 ≥1/4, 상대 빈틈 질량 ε_t→0 이면서 어떤 유한 반사점 집합에도 두 팀 모두 무한 궤도 없음. | PROVED-HUMAN | NOTES.md §13.2, data/e22_sweep.jsonl | `python3 code/e22_sweep.py sweep 6 64 18 1` |
| R14 Prop N | 교대 gap-3, 두 팀 permutable 이면 모든 양의 길이 로그 호와 모든 K 에 대해 그 호 안에 길이 ≥K 인 X 없는 구간을 가진 X 소수 블록이 무한히 많음. | PROVED-HUMAN | NOTES.md §13.3 | (증명) |
| R15 Theorem D | 위 설정, O_s 가 4연속 블록, K = ⌊(2^s−7)/12⌋−1, η_t = 2^{s+3−t}. 어떤 t₀ 이후 "길이 ≥K 인 X 없는 구간의 로그 호 ±η_t" 합집합이 원 전체가 아니면 X 는 F=X∩O_s 무한 궤도를 가짐. 따라서 X permutable ⇒ Σ_t μ_X^{(K)}(t) = ∞. | PROVED-HUMAN | NOTES.md §14.1, data/e24_summable.jsonl | `python3 code/e24_summable.py summ 0.5 64 18 2` |
| R16 Prop P | 유한 초기 구간 Π 이 강제하는 관계(AP 끝점이 Π)는 정확히 "x 는 Desc_Π(x) 전부 뒤" 이며, ω-확장 가능 ⟺ Π 반사점 무한 궤도 없음. Theorem C 색칠은 모든 유한 Π 에 대해 통과. | PROVED-HUMAN | NOTES.md §15.1, data/e25_bridge_payment.jsonl | `python3 code/e25_bridge_payment.py sweep 6 64 20 1 20` |
| R17 지불–빈틈 교환 | 빈틈 질량 ≤ ε 이면 최악 x 의 강제 선행자 수 ≳ 2^{s+1/(2ε)}/(24G). | CONJECTURE | NOTES.md §15.1 (개요) | – |
| R18 다리+순서 모순 | Theorem C 색칠(무작위 {3,4,5} 및 결정적 {3,4} 기반, ε_t=6/t), Π = X∩[1,64] 또는 [1,16]: 창 (2⁹,2¹²], (2¹¹,2¹³], (2¹²,2¹⁵], (2¹³,2¹⁵], (2¹⁴,2¹⁶] 에서 건전한 전파(다리 시드 + AP 가운데 규칙 + 추이성)가 모순. 결정적 기반 A 팀 (2⁹,2¹¹] 은 CP-SAT INFEASIBLE. 각 모순 = "창의 어떤 값이 Π 보다 앞" 이라는 유한 진술. 대조: ROT4, F=64 S5 해는 통과. | FINITE-UNSAT | NOTES.md §15.2, data/e26_forced_order.jsonl, data/e27_bridge_cpsat.jsonl | `BASE=det34 python3 code/e26_forced_order.py sweep 6 64 16 12 15 1 A` |
| R19 회전 구멍 색칠 사멸 | R18 의 모순이 모든 높은 창에서 성립 ⇒ Theorem C 색칠은 permutable 아님. | CONJECTURE | NOTES.md §15.3 | – |
| R20 교대 검열 탐색 | 교대 소유 + gap-3 + 밀도 ≥1/4: 깊이 2 사슬 금지 검열은 시험한 모든 (F,u₀) 에서 UNSAT(자유 소유는 SAT); 깊이 3, F=64 에서 소수 간격 상한 6–96 은 UNSAT, 192/무상한은 SAT (h4096). | FINITE-UNSAT | NOTES.md §11.3–11.4, data/e16_s5alt.jsonl | `python3 code/e16_s5alt.py alt 4096 3 64 256 1200 4 24` |

외부 데이터(복사 안 함, 출처 Wkasel/erdos197 `data/`): `ext/e179_s5_witness_h4096_D2F12_lin4.json` 17,558 B sha256 e6fb17b6a08d63d930cf2dcd9d10f4f65839907085fe431d11599de02f6ac4e1; `ext/e179_s5_witness_h4096_D2F64_lin4.json` 6,027 B sha256 61ce1d1639a3ae4c8b0e8ef6d6828eb96b4cec7848d71cae71437e88fdea3d54. e15/e26 의 witness 모드는 이 파일을 `ext/` 에 두고 실행. 5MB 초과 파일 없음. 제외: logs/(중간 로그), __pycache__/, src/(다른 저장소 클론).

## 3. 정의와 가정
- 블록: §11 이후 O_t = (2^t, 2^{t+1}]. §1–§10 의 LP 실험은 B_j = (M0·2^j, M0·2^{j+1}], 앵커 j = B_j∪B_{j+1}∪B_{j+2}.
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

## 5. 지금 실행 중인 작업
없음. (h8192 교대 검열 D=3 은 3900 s UNKNOWN 으로 종료, D=4 는 중단 — 결과 등급 변화 없음.)

## 6. 다음 태스크 제안 (우선순위순, 최대 3개)
1. **회전 구멍 색칠의 규모 균일 다리–순서 증명서** — 목표: 결정적 {3,4} 기반에서 창 [h,h+3] 모순 유도가 (h mod 21, 창 안 구멍 호)에만 의존하고 얇은 구멍에 견딤을 보여 R19 를 증명. 산출물: 유한 개 높이 검증 + 전이 논증, 또는 최소 모순 호 폭 L*(h) 의 이분 탐색 표. 중단 기준: L*(h) 가 h 와 함께 커지거나 유도가 창 전체 크기에 의존하면 중단. 자기 평가: 성공 시 **모든 높이(모든 N)** 진술로 이어짐; 실패 시 유한 사례만 늘어남.
2. **지불–빈틈 교환(R17) 엄밀화** — 목표: 빈틈 질량 ε 일 때 강제 선행자 수 2^{Ω(1/ε)} 하한 증명(Theorem D 의 조향 논증 재사용). 산출물: NOTES 새 절 + e25 로 지수 확인. 중단 기준: 도달 가능 집합의 "절반 덮임" 단계에서 계수 손실이 지수를 깨면 중단. 자기 평가: 매개변수 전체(모든 ε, 모든 N) 진술.
3. **ALT-ORBIT/Theorem D 를 axis-(e) 보조정리로 정리해 2·4번 방 정의와 대조** — 목표: 2·4번 방의 빈틈 질량·다리 정의를 받아 R11/R15 를 그 가정 형태로 옮김. 산출물: 정리 한 장 + 대응표. 중단 기준: 정의가 오지 않으면 대기. 자기 평가: 이미 증명된 모든-N 진술의 번역(새 유한 사례 아님).

## 7. 다른 방과의 접점
- 받아야 할 것: 2번 방 DOUBLING-BRIDGE 가젯의 정확한 정의(반사점 크기 범위, 창 크기, 사용하는 AP 종류)와 "빈틈 질량" 정의; 4번 방 ALT-SPARSE-PAY 의 지불·미루기 정의; 1번 방의 MmM/mMm 인코딩.
- 줄 수 있는 것: Theorem C 회전 구멍 색칠 생성기(code/e22_sweep.py, 결정적 기반은 e26 의 BASE=det34) — 궤도로는 안 죽는 리트머스 시험지; Prop P(다리 닫힘 = 궤도 이론) — 닫힘만 쓰는 다리 논증은 이 색칠을 못 죽임; 건전한 다리+AP+추이성 전파기 code/e26_forced_order.py(ABJ 건전성 대조 포함); Theorem D 의 덮개 조건(아래 Q2)을 가정으로 쓸 수 있음.

## 8. PM 질문 답변
**Q1.** 정확한 진술은 §2 의 R10, R11, R13, R15. 등급은 모두 PROVED-HUMAN.
- CASE34-SWITCH(20): 사람 증명 NOTES.md §13.5 (기계 확인 e20 CP-SAT, e21 전수열거 + DP, e23 손 증명 산술 1,652 경우 실패 0).
- ALT-ORBIT: NOTES.md §12 (Theorem A, RUN4, 조립) — §13.5 로 남은 유한 보조정리까지 사람 증명화 완료. "사람 증명화 완료" 문장은 §13.5 마지막 문단.
- Theorem C: NOTES.md §13.2 (궤도 구속 §13.1 사용).
- Theorem D: NOTES.md §14.1 (덮개 법칙 양방향 정리 §14.2). 상수는 넉넉하게 잡았고 외부 검토는 아직 없음.

**Q2.** 4번 방이 가정으로 쓸 수 있는 형태 (교대 gap-3, 두 팀 permutable 가정에서 도출):
- (H-D) 각 팀 X 와 X 다수 4연속 블록 규모 s(임의로 큰 s 가 존재, ALT-ORBIT(a)) 에 대해, K_s = ⌊(2^s−7)/12⌋−1, η_t = 2^{s+3−t} 로 두면, 모든 t₀ 와 모든 로그 호 A 에 대해 { 길이 ≥ K_s 인 X 없는 구간의 로그 호 ± η_t : t ≥ t₀, t 는 X 소수 블록 } 가 A 를 덮는다.
- 측도 형태: 모든 t₀, A 에 대해 Σ_{t≥t₀} μ_X^{(K_s)}(t; A) ≥ |A|/C (C 는 절대 상수, 확장 여유 때문) — 특히 Σ_t μ_X^{(K_s)}(t) = ∞.
- 절대 형태(Prop N): 모든 호 A 와 모든 K 에 대해 A 안에 길이 ≥K 인 구멍을 가진 X 소수 블록이 무한히 많음.
- 주의: μ_t → 0 은 허용됨(Theorem C). "양의 비율" 가정은 쓸 수 없음.

**Q3.** 결정적 Theorem C 색칠 = O_t 의 소수 {x ∈ O_t : x mod 7 ∈ {t mod 7, (t+3) mod 7}}(간격 3,4 교대, 밀도 2/7), 소유 A ⟺ t 홀수, t ≥ 6 에서 로그 호 폭 ε_t = 6/t 를 반씩 겹치며 회전시켜 비움. 내용:
- Π = X∩[1,64] 를 창보다 먼저 놓으면, 창 (2⁹,2¹²] 의 A, (2¹²,2¹⁵] 의 A·B, (2¹⁴,2¹⁶] 의 A 에서 건전한 전파가 모순을 냄. Π = X∩[1,16] 로 줄여도 (2¹²,2¹⁵] 의 A·B 에서 모순이 남.
- (2⁹,2¹¹] 의 A 는 CP-SAT 정확 모형(값 961, AP 213,286개, 시드 1,005개) 으로도 INFEASIBLE. 같은 창의 B 는 전파로 모순이 없고 CP-SAT 는 1200 s UNKNOWN.
- 의미: 각 창마다 "그 창의 어떤 값이 Π 의 어떤 원소보다 먼저 와야 함" 이 증명됨. 모든 높은 창에서 성립하면 Π 의 마지막 원소가 선행자를 무한히 가져 모순(= R19).

좁은 로그 호 실험이 답하려는 질문은 "모순 증명서가 로그 위치에서 국소적인가" 입니다. 국소적이면 결정적 기반의 주기성으로 모든 높이에 옮길 수 있습니다. 지금까지의 답은 아니오입니다: 폭 0.006–0.04 호로 제한하면, 다리가 발화하는 호에서도 모순이 없었습니다.
- 최소 호 길이: L*(h) := 창 [h,h+3] 안 어떤 호에서 모순이 나는 최소 폭 으로 정의하면, 지금 아는 것은 0.04 < L*(h) ≤ 1 (h = 12–15) 뿐입니다.
- 폭에 대한 이분 탐색으로 L*(h) 를 높이별로 뽑을 수 있고, L*(h) 가 h 에 무관한 상수로 수렴하면 규모 균일 증명서의 신호입니다. 이것이 §6 의 1번 태스크입니다.

**Q4.** 덮개 법칙이 닫는 것과 남는 것:
- 닫는 것: 교대 gap-3 색칠에 대해 "어떤 유한 반사점 집합으로 lem:orbit 이 이 색칠을 죽이는가" 를 완전히 특징지음 — 궤도 소멸 ⟺ 로그 원의 꼬리 덮개(상수배 차이). 따라서 Case 2 교대 영역에서 궤도 도구가 할 수 있는 일의 한계가 확정됨: 살아남는 색칠은 정확히 "긴 구멍이 로그 원을 끝없이 다시 덮는(질량 합 발산, 질량은 0 가능)" 색칠.
- 닫지 않는 것: GAP-AFFORD′ 자체(T-TEL'' 발행을 일회용 값으로 영원히 지불할 수 없다는 장부 진술)는 닫지 않음. 유한 LP 경로는 L0–L5 로 불가능 확정. 남는 것은 (i) 궤도가 없는 교대 색칠(회전 구멍형)에서 장부/다리–순서 도구로 죽이는 모든 높이 증명(R19), (ii) 1번 방 인코딩 기준의 AFFORD‴-SPLIT 잔여 경우와의 대응, (iii) 교대가 아닌 소유 패턴(S5 해처럼 소유가 길게 고정되는 경우)은 이 방 결과의 범위 밖.
