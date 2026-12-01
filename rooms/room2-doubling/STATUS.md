# room2-doubling STATUS
- 방/세션: 2번 방 (GAP-AFFORD′ #2 DOUBLING-BRIDGE → R15부터 적대적 검증 방) / 갱신: 2026-11-30 18:40 KST / 기준 main 커밋: fc6c74f392b48754a91ba31283149ea88984cd0c

## 1. 한 줄 요약
**역할 전환(R15):** 원래 과제인 DOUBLING-BRIDGE는 음의 결론으로 닫았습니다(`docs/bridge_verdict_ko.md`: Case 2의 숲 사멸 조건은 2배 다리를 강제하지 않음). 이제 이 방은 **다른 방의 사람 증명을 적대적으로 검증하는 방**입니다.

R15 검증 결과:
- 4번 방 L5, TC-L5, EP는 **OK**입니다. TC-L5에는 상수 표기 틈이 있고, EP의 괄호 속 "g≥2"는 오류입니다.
- 3번 방 Theorem C는 **(a) 밀도 1/4 주장 오류**(ε=1/10에서 최소 0.2471), **(b) "1−3ρ→0" 오류**({3,4} 기반은 1−3ρ≥1/7), **(c) 틈**(상수 e^20→e^40, 일반 ε_t)입니다.
- 3번 방 Theorem D, CASE34-SWITCH, ALT-ORBIT은 **OK**입니다(서술 보강 권고). 세부 내용은 `review/` 폴더에 있습니다.

R16 검증 결과(3번 방 핵심 사슬, `review/REVIEW_room3_R23.md`):
- R23 "Lemma W ⇒ R19" 환원은 **OK**입니다. 다만 경계 틈이 하나 있어 Lemma W의 구멍 범위를 (N, 2N+2]로 넓혀야 합니다.
- Q2는 **OK**입니다.
- Lemma W를 완전한 SAT 판정기로 독립 재현하고 반례를 탐색했으며, **반례는 없었습니다**.
- 부수 발견 1: 3번 방 전파 엔진의 "모순 없음" 진술은 정확한 판정과 어긋납니다(2배 창, 넓은 구멍).
- 부수 발견 2: X-다수 블록 통째 클래스로 **구멍과 무관한** 2배 창 모순 경로(Lemma W2)가 있습니다.
- Theorem C (c)는 ε=1/10 상수에서 **증명됨**입니다.
- 정정 모음은 `review/ERRATA.md`(E1~E10)에 있습니다.

R17 검증 결과:
- 3번 방 R28·R29·R30(`review/REVIEW_room3_R28.md`): R29(W₀(N,2N+8) = Lopez Theorem I)는 Lean 원문과 글자 단위로 **OK**, 클래스 run 3옥타브는 **OK**, δ_t 상수는 **OK**입니다.
- 다만 R28의 **"Not covered: λ=0을 감싸는 구멍"은 오류**입니다. 고정 앵커 a ≥ 56이면 X-다수 블록 하나에 창이 늘 들어가므로, **det34 기반 색칠은 구멍과 무관하게 모두 main Corollary 3(q=7, C=0)으로 죽습니다.** R19·R23·R26·R28은 그 특수 경우입니다.
- 4번 방 Lemma OCT는 **OK**이고, LAT4는 **main Corollary 3(q=4)의 재증명**입니다(`review/REVIEW_room4_OCT.md`).
- 2번 방 Lemma W2(R16)도 Corollary 3의 사례이므로 추가 작업은 없습니다.

R18 검증 결과:
- `review/SCOPE_COR3.md`: Corollary 3 밖의 정확한 조건과 시험 색칠 판정표를 만들었습니다.
  - det34·Theorem C, mod-4 격자, alt3z는 사망(Cor. 3)입니다.
  - **ROT4도 사망**(Lopez Corollary P, q=1; Gadget P 전제)입니다.
  - rot8irr는 Cor. 3 밖이지만 **Gadget F 사정권일 정황이 강합니다.**
  - Sturmian / 무작위 {3,4} 기반 Theorem C는 알려진 도구 모두 밖입니다(진짜 후보).
- `review/REVIEW_room4_SPLIT.md`: rot8irr 생성기와 축은 OK, R40 UNSAT 창 7개와 ROT4 SAT 6개를 독립 재현했습니다. R41의 최소 반사점은 {35,51,59}입니다.

R19 검증 결과:
- `review/REVIEW_room1_TAIL.md`: 1번 방 "GAP-RES는 꼬리로 충분" 판독은 **결론 OK, 근거·범위 정정 필요**입니다.
  - 소비처는 T-TEL″(notes/72 §6)입니다. 가정 [D1+D2]가 "cofinitely many anchors"이고 결론은 "for all large j"이므로 **꼬리(유한 개 예외)면 충분**합니다.
  - **무한히 많은 척도로는 안 됩니다.** GAP-AFFORD′가 두 옥타브당 1의 밀도를 소비합니다.
  - 1번 방 근거 1·2(N4, N1/T-PIN)는 무관합니다. 균일 N₀는 D 밖과 짝수 g까지 덮어야 하고, α 조립은 기본 창 N/8에서 소비되므로 실효 문턱은 약 8N₀입니다.
- 출처 확인: Gadget P/F는 Lopez erdos-195-197-paper 9faf749 **README 진술뿐**(Lean 저장소 비공개)입니다. SCOPE_COR3의 T2·T3와 ROT4 사망(R2-35)을 "출처 미확인 전제"로 낮췄습니다(E17).
- `review/SCOPE_COR3.md` 확장: T4(main Theorem T3 탑과 깊이 4~7), T5(Proposition W)를 추가했습니다.
  - T4·T5는 **새로 죽이는 색칠이 없습니다**(det34만 맞고, 나머지는 t = 9 앵커 이점뿐).
  - 3번 방 sturm34·rand34(seed 1, 2)를 2번 방이 독립 재구현해 **값 단위로 일치**(2^18, 차이 0)함을 확인했습니다. 두 족 모두 축 (a)~(d)를 만족하고 **T1~T5 모두 밖**입니다.
- `review/SCOPE_LOPEZ_A3.md`: Lopez A3의 8칸 로그 주기 후보는 **(ii) 조건부 제외**입니다.
  - Case 2에 속하지만, 증명된 Case 2 보조정리로는 죽지 않습니다. 조립 가정 (iii)+(iv)(일반 GAP-AFFORD′)로만 제외됩니다.
  - 모서리 축 (b)·(c)를 위반하므로 ‴-SPLIT의 정의역 밖입니다. notes/50의 "residue = ‴-SPLIT"은 모서리 위의 잔여입니다(E19).

R20 검증 결과:
- `review/REVIEW_room4_WH.md`: 4번 방 R47 "W-H ⇒ rot8b 무효"는 **함의 OK, W-H 매개변수에 반례**입니다.
  - rot8b 독립 재구현이 2^22까지 값 단위로 일치합니다. 축 (a)~(d)는 위반 0이고, Cor. 3 최소 예외는 q ≤ 64에서도 자랍니다. rot8irr의 t = 14 결함(q = 12)은 사라졌습니다.
  - 칸 개수 세기(깨끗한 클래스 ≥ 2)는 손 점검과 정확한 유리수 위상 점검으로 OK입니다. 앵커(두 팀 네 클래스 모두 z ∈ [8, 20])와 Q2도 OK이고, 차트 상위집합 처리도 정확합니다.
  - 실제 창 12/12과 이전 실험 60/60을 4번 방 판정대로 재현했습니다.
  - **W-H(8,20,0.03,0.13,0.36; N₀ = 256)는 N = 256에서 반례가 있습니다**(양 끝 구멍, z = 14, 17, 20 SAT). 유한 크기 효과이며 N = 512, 768, 1024에서는 UNSAT입니다. N₀ = 512 또는 δ = 0.04로 고쳐야 합니다(E21). rot8b 결론은 큰 h만 쓰므로 유지됩니다.
  - R45 (iv) #10의 원인 설명은 틀렸습니다(E22). W-H는 main §6 구간 사슬 추측과 다른 것이고, Lopez "Gadget P with a hole"과 같은 계열(구멍을 견디는 Theorem I)입니다.
- SCOPE_COR3: "모서리 안/밖" 열과 표기 규칙을 추가했습니다. rot8b는 모서리 안이고 T1~T5 모두 밖입니다(Gadget F 배치 0).

## 2. 결과 표
재현 명령은 `rooms/room2-doubling/code/`에서 실행합니다(python3, `python-sat`, numpy). 결과는 `../data/*.jsonl`에 추가됩니다.

| ID | 진술 (가정·범위 포함, 정확히) | 등급 | 근거 파일 | 재현 명령 |
|---|---|---|---|---|
| R2-01 | 보조정리 CI: 교대 코너 모델(간격≥3 소수, 밀도≥ρ)에서 덮개 비율의 다음 단계가 r′ ≥ 3r+ρ−1을 만족한다. 따라서 극단 비율 수열 ρ_k=(3^k−1)/(3^{k+1}−1)→1/3이다. 정확한 가정은 근거 문서 §에 있다. | PROVED-HUMAN | docs/gap_afford_coverinverse_ko.md, docs/gap_afford_qshort_ko.md §4 | (손 증명) |
| R2-02 | 보조정리 LF: 옥타브 (A,2A]에서 간격≥3인 소수 S(|S|≥ρA)가 길이 ℓ의 빈 구간을 가지고 간격이 3+e_i이면, Σe_i ≤ (1−3ρ)A−ℓ+3이다. 따라서 ℓ ≥ (1−3ρ)A−c이면 S는 많아야 c+4개의 정확한 mod-3 격자 조각이다. | PROVED-HUMAN | docs/gap_afford_bridge_ko.md §1 | (손 증명) |
| R2-03 | 보조정리 LF′: 모든 고정 메뉴 숲이 사멸하는 것은 "모든 상대 위치가 무한히 많은 소수 옥타브에서 길이 ≥ maxF+O(1)인 빈틈에 덮이는 것"과 동치이다. 이를 만족하면서도 상대 빈틈 질량 g_m→0, Σg_m=∞, g_mA_m→∞로 둘 수 있다. 즉 ALT-ORBIT은 상대 질량의 하한을 강제하지 않는다. 9R의 ray 오차 유계에 의존한다. | PROVED-HUMAN | docs/gap_afford_bridge_ko.md §1, docs/gap_afford_barrier_ko.md | (손 증명) |
| R2-04 | 다리 규칙(N=48, 두 팀 국소 모델, 양 옥타브 빈틈 (ℓ,ℓ₂)): 두 소수 옥타브의 나머지 국소 밀도 \|S∖E\|/\|I∖E\|가 둘 다 1/3로 강제될 때에만 UNSAT이다. (12,27), (15,27), (16,28)은 UNSAT이고, 한쪽만 강제되면 SAT이다. | EMPIRICAL (UNSAT 사례는 FINITE-UNSAT) | docs/gap_afford_bridge_ko.md §2, data/bridge2.jsonl | `python3 bridge2.py` (인자는 문서 표) |
| R2-05 | 단일 팀 다리 모델(A=32, 64; ρ=0.25, 0.30)은 밀도 상한 안의 모든 ℓ에서 SAT이다. | EMPIRICAL | docs/gap_afford_bridge_ko.md §2, data/bridge.jsonl | `python3 bridge.py` |
| R2-06 | 9R 비주기 회피자 W(ρ,g,ℓ,s)는 색칠 조건(교대·간격·밀도·쓸기 창으로 숲 사멸)을 만족한다. 그러나 정확한 mod-3 조각 때문에 두 팀 순서는 척도 96, 192에서 UNSAT이다. | FINITE-UNSAT | docs/gap_afford_barrier_ko.md, docs/gap_afford_mus_ko.md, data/wmus.jsonl | `python3 construct.py`, `python3 wmus.py` |
| R2-07 | "CEGAR가 가젯 3.4만 개에서도 수렴하지 않으므로 숲 사멸과 순서 사이에 긴장이 있다"(11–12R) | RETRACTED | docs/gap_afford_separation_ko.md, data/sep_known.err | `python3 cegar.py 8 5 0.25 4 4 900 - nogen nohsplit` (알려진 SAT에서도 TIMEOUT) |
| R2-08 | 결합 대조군 N=8, L=5, ρ=0.25, Z=4(숲·창 없음, 두 팀 순서)는 SAT이다. 증인은 독립 감사(간격·밀도·AP 부재·프리픽스)를 통과했다. | CERTIFIED (SAT 증인 감사) | data/jchain.jsonl (tag=A_noF_YX), data/chain.jsonl | `python3 jchain.py 8 5 0.25 4 1800 tag=A diag=2` |
| R2-09 | 한 팀(Y) 순서 + 숲 사멸(N=8, L=5, ρ=0.25)은 d=2(32초)와 d=3(42초) 모두 SAT이다. Y숲이 실제로 전멸했음을 BFS로 감사했다. | CERTIFIED (SAT 증인 감사) | data/jchain.jsonl (D_F_Y, D3_F_Y) | `python3 jchain.py 8 5 0.25 4 1800 d=2 teams=Y diag=2` |
| R2-10 | 순서 없이 색칠만으로: 숲 Y1(블록 1→3)과 X2(블록 2→4)를 d=2 안에 동시에 사멸시키는 것은 UNSAT이다(N=16, 32, 64; ρ=0.2; 메뉴 {1,4}/{2,3} 두 배정 모두; Z=4). N=8에서는 네 숲이 모두 있어야 UNSAT이다. 한 팀만이거나 d=3이면 SAT이다(N≤32). | FINITE-UNSAT | data/jchain.jsonl (tag=feas, core), docs/gap_afford_joint_ko.md §1c | `python3 jchain.py 32 5 0.2 4 120 d=2 noorder fsel=Y1,X2` |
| R2-11 | 유한 Theorem D: 회전 창 W(g,s=½)만으로 두 팀의 모든 숲(시작 블록 0과 1, d=3)이 죽는 위상의 수는 다음과 같다(survival 인코딩이 UNSAT, 정확 도달성). ρ=.12, g=.58: N=8, 16에서 0/20, N=32, 64에서 20/20. ρ=.12, g=.54: N≤32에서 0/10, N=64에서 10/10. 생존 궤도는 메뉴 표류(약 Z/N)로 창 사이를 빠져나간다. | FINITE-UNSAT (전멸 사례) / 생존 궤도는 명시적 증인 | data/wsweep.jsonl, docs/gap_afford_joint_ko.md §2a | `python3 wsweep.py 32 5 0.12 4 0.58:0.5 Y 0 3 0.05` |
| R2-12 | 꽉 찬 구간 장애물: X팀 순서만, 창은 블록 {3,4}만(ρ=.12, ph0=.05). g=0.58이면 UNSAT이다(N=8 11.5초, N=16 158초). g≤0.55이면 SAT이다(N=8, N=16 g=.55). 블록 4의 Y 소수 창이 X를 꽉 찬 구간([136,209], N=8)으로 만든다. | FINITE-UNSAT (UNSAT 측) / SAT 측 CERTIFIED | data/jchain.jsonl (S8wb, S8g, I16), data/j14_I16a.log, data/j14_I16b.log | `python3 jchain.py 16 5 0.12 4 1200 win=0.58:0.5 ph0=0.05 teams=X wb=3,4` |
| R2-13 | 회전 창 g=0.50, s=½, 모든 블록, 두 팀 순서(N=8, L=5, ρ=.12)는 SAT이다(88초). | CERTIFIED (SAT 증인 감사) | data/jchain.jsonl (tag=G50) | `python3 jchain.py 8 5 0.12 4 900 win=0.5:0.5 ph0=0.05` |
| R2-14 | 결합 판정 불가(TIMEOUT): 두 팀 + 숲 d=3(N=8, 1830초), 창 두 팀 N=16(g=.55, .58), N=32(g=.58, 2430초), X팀 단독 N=16(g=.58, 전 블록) | (등급 없음 — 미판정) | data/j14_B3.log, j14_W16.log, j14_S16.log, j14_S32.log, j14_S16X.log | 각 로그의 인자 |
| R2-15 | 판정 DOUBLING-BRIDGE-NOT-FORCED: 숲 사멸 조건(lem:orbit, ALT-ORBIT, 덮개 법칙)을 모두 만족하면서 모든 소수 옥타브의 구멍 밖 국소 밀도가 2/7이고 구멍 선형 폭이 ≤0.137인 교대 간격≥3 색칠(Theorem C, ε=1/10)이 존재한다. 따라서 R2-04 조건(양 옥타브 국소 밀도 1/3)과 R2-12 조건(g≳0.56)은 어디서도 성립하지 않는다. | PROVED-HUMAN (존재·산술; Theorem C (c)는 3번 방) / 다리 경로의 범위는 EMPIRICAL | docs/bridge_verdict_ko.md, data/r15_verdict.json | `python3 r15_verdict.py <room4-cex/code> 8 17` |
| R2-16 | [검증] 4번 방 Lemma L5: OK. 6점 전수 검사에서 유효 순서 0개, 전제가 최소. | CERTIFIED (전수, 720개 순서) | review/REVIEW_room4.md ①, data/r15_review_checks.json (C1) | `python3 r15_review_checks.py` |
| R2-17 | [검증] 4번 방 TC-L5: OK. (1)의 상수 "−6"은 "−5.6"으로 고칠 것. 구성 26,000개 사례에서 실패 0건, 최소 창 12.0. Kasel L-DOUBLE-DUTY에 외부 의존. | EMPIRICAL (구성 검사) + 단계별 손 점검 | review/REVIEW_room4.md ①, C2 | 같음 |
| R2-18 | [검증] 4번 방 Lemma EP: 본 결과 OK. 괄호 속 "g≥2면 쌍 존재"는 거짓(g=2 반례). | 반례 명시 | review/REVIEW_room4.md ③, C6 | 같음 |
| R2-19 | [검증] 3번 방 Theorem C (a): ε_t≤1/10에서 "밀도 ≥2/7−ε_t≥1/4"는 거짓. 최소 밀도 0.2471(ε=0.1)이며 ε≤0.093이면 ≥1/4. | 반례 명시 (C3, 정확 계수) | review/REVIEW_room3.md ②, C3 | 같음 |
| R2-20 | [검증] 3번 방 Theorem C (b): {3,4} 기반에서 1−3ρ_t ≥ 1/7−O(ε)이므로 "1−3ρ_t→0"은 거짓. μ^{(K)}→0만 성립. | PROVED-HUMAN (산술) | review/REVIEW_room3.md ② | – |
| R2-21 | [검증] 3번 방 Theorem C (c): 결론은 유지되나 T(t₀)≤t₀e^{20}는 e^{40}이어야 하고, 일반 ε_t에 대한 증명은 미완(틈). | 손 점검 + C4 | review/REVIEW_room3.md ② | 같음 |
| R2-22 | [검증] 3번 방 Theorem D, CASE34-SWITCH(20), Theorem A, RUN4, ALT-ORBIT: 오류 미발견. CASE34는 독립 전수 열거에서 적의 승리 0개(S₀ 14개 × R 118개 × Q′ 145개). | CERTIFIED (CASE34 전수) / 나머지는 손 점검 | review/REVIEW_room3.md ④⑤, C5 | 같음 |
| R2-23 | [검증] 3번 방 R23 환원: 클래스 r∈{t,t+3}가 O_t∪O_{t+1}에서 X 자신의 구멍만 빼고 전부 X(독립 구현, t=6..17, 블록별 무작위 위상 200벡터, ε=0.1·0.2, 89,854,800건 위반 0). 축소는 AP와 Π 먼저를 보존하고, 쌍 위상표를 재현(저차 블록 구멍이 있어도 유지). 경계 틈: 구멍 범위 (N,2N+2] 필요(E9). | PROVED-HUMAN(손 점검) + 산술 전수 검사 | review/REVIEW_room3_R23.md ①, data/r16_r23_checks.json | `python3 r16_r23_checks.py` |
| R2-24 | [검증] 3번 방 Q2(고정 유한 Π, 무한히 많은 높이에서 모순 ⇒ 비permutable): OK. | PROVED-HUMAN(손 점검) | review/REVIEW_room3_R23.md ② | – |
| R2-25 | Lemma W 정확 판정(새 SAT 판정기, 지연 이행성, SAT 순서 재검사). 재현 h=6..8(96건)과 h=9 일부: UNSAT. 반례 탐색(큰 차이 쌍 35, 경계 구멍 60, 2N+1 경계 45, 2^h·u가 아닌 N 50, 넓은 구멍 0.2~0.8 48, 위 절반 구멍 12): 전부 UNSAT, 반례 0. 대조(반사점 하나) 6건 SAT. | FINITE-UNSAT (정확 판정, DRUP 미인증) | review/REVIEW_room3_R23.md ③, data/r16_lemmaW.jsonl | `python3 r16_lemmaW.py 128 0 0.3 0.1 0,1 600 rep` |
| R2-26 | 3번 방 엔진 음성 진술 반증: (N,2N] + Π=[1,8] 먼저는 UNSAT(N=16..128, Glucose4 완전 인코딩으로 교차 확인). det34 클래스 B r3, Π′={5,6,7,8}의 2배 창은 UNSAT(N=64..777). | FINITE-UNSAT (두 솔버) | review/REVIEW_room3_R23.md ③′, data/r16_lemmaW.jsonl (fac2*, f2min, maj*) | `python3 r16_crosscheck.py 32 64 1,2,3,4,5,6,7,8` |
| R2-27 | **[R17 재표기: main chart_lemma.md Corollary 3(q=7, C=0)의 사례 — 재발견, 추가 작업 없음]** 구멍과 무관한 경로(Lemma W2 후보): X-다수 블록의 통째 클래스(A r1, r5; B r0, r2, r3, r4, r6)를 축소한 구멍 없는 2배 창에 Π′를 먼저 두면 UNSAT(N=128..777). A는 s≡5 (mod 7)을 빼고, B는 모든 위상에서 쓸 수 있다. | FINITE-UNSAT / CONJECTURE (모든 N) | review/REVIEW_room3_R23.md ③″ | `python3 r16_lemmaW.py 256 512 0.0 0 5,6,7,8 600 maj` |
| R2-28 | [검증] 3번 방 Theorem C (c)는 ε=1/10 상수(및 1/12 상수)에서 증명됨: 호 사슬의 겹침 1/20 ≥ Δ(t₀), 40블록마다 한 바퀴. R15의 일반 ε_t 틈은 상수 폭에서 생기지 않는다. | PROVED-HUMAN(손 점검) | review/REVIEW_room3_R23.md ④ | – |
| R2-29 | [검증] 3번 방 R29: W₀(N, 2N+8)(Π′={0,1} 먼저)는 Lopez `Erdos197Interval.gadget`(abd9764)과 판정이 동치(M=N+1, 창 Icc M (2M+6), 여덟 관계 σ(2(M+j)−a)<σ(M+j)). N=7..200 강제 관계 일치. 정확 SAT로 [M,2M+6] UNSAT(M=9,37,65), [M,2M+5]는 M=10,34에서 SAT·M=9,37,65에서 UNSAT로 Lopez 표와 일치. | PROVED-HUMAN(대조) + 정확 SAT | review/REVIEW_room3_R28.md ①, data/r17_checks.json K2, data/r16_lemmaW.jsonl (r17_*) | `python3 r17_checks.py` |
| R2-30 | [검증] 3번 방 클래스 run 3옥타브: r∈{t,t+3}는 O_{t−1}∪O_t∪O_{t+1}에서 X 자신의 구멍만 빼고 X, O_{t±2}에서 끊김. 47,162,880건 위반 0. | PROVED-HUMAN + 산술 전수 검사 | review/REVIEW_room3_R28.md ②, K1 | 같음 |
| R2-31 | [검증] 3번 방 R28 δ_t: φ≥δ_t 또는 φ+ε≤1−δ_{t+1}이면 M≥8 창이 존재(80자리 정확 산술, t=8..60, 36,981건 실패 0). 위상 제한 소멸 OK. | PROVED-HUMAN + 정확 산술 | review/REVIEW_room3_R28.md ③, K3 | 같음 |
| R2-32 | [검증·오류] 3번 방 R28 "Not covered(감싸는 구멍)"는 거짓: 창 값 비율 2+(42−a)/(a+7M) < 2 (a ≥ 56), X-다수 블록 하나에 늘 창(s=8..200 산술 실패 0; 감싸는 구멍 실제 색칠 496창 위반 0). ⇒ det34 기반 색칠 전부 사멸 = main Corollary 3(q=7, C=0). | PROVED-HUMAN(산술) + 검사 | review/REVIEW_room3_R28.md ③′, K4 | 같음 |
| R2-33 | [검증] 4번 방 Lemma OCT: OK(M′−2M 항등식 실패 0). Theorem LAT4: OK, main Corollary 3(q=4, C=0)의 재증명이며 그보다 넓지 않음. Addendum 5 §4는 det34 범위를 좁게 적음(틈). | PROVED-HUMAN(대조) | review/REVIEW_room4_OCT.md, K5 | 같음 |
| R2-34 | SCOPE: Cor. 3 밖 조건(모든 d·고정 앵커에서 a+d[M,2M+6] ⊄ X가 결국 성립) + T2(Gadget P)·T3(Gadget F) 차트 판정표. det34·Theorem C / mod-4 격자 / alt3z 사망(Cor. 3, 증명), rotlin·rotlog 축 (b) 밖. | PROVED-HUMAN(사망 판정) + 계산 | review/SCOPE_COR3.md, data/r18_scope*.json | `python3 r18_scope.py <room4/code> 20 rot8irr,rot4` |
| R2-35 | [R19: Gadget P 출처 미확인(README뿐) → 조건부] ROT4는 두 팀 모두 비permutable(Lopez Corollary P, q=1): t≡0 (mod 4) A, t≡2 B에서 앵커 (46,47)/(57,58)로 Gadget P 배치가 모든 그런 t에 존재(산술 t≤40 실패 0), 실제 배치 정확 SAT UNSAT(A t=8, B t=10). | PROVED-HUMAN (Gadget P 전제; R19: 출처 미확인, README 진술뿐) | review/SCOPE_COR3.md §2, data/r18_rot4_gadgetP.json | – |
| R2-36 | Gadget P(c=8..30,40,60)·Gadget F(c=40..80)를 앵커 먼저 두고 정확 SAT로 독립 확인: 모두 UNSAT, 꼬리 없는 대조는 SAT. | FINITE-UNSAT (정확 판정) | data/r18_gadget_sanity.json | – |
| R2-37 | rot8irr: 2번 방 재구현 = 4번 방 생성기(2^13까지 차이 0); 축 (a)~(d) 2^20까지 위반 0. 클래스 구간 비 ≤ 1.825는 2^13까지만(블록 14: 비 2.0, ASPLIT m=12,16 위반 1회). Gadget F 배치 A t=10..20 전 다수 블록, B 11,13,17,21; 위상 공간 A 83%·B 44%. | EMPIRICAL (Gadget F 사정권 정황; R19: Gadget F 출처 미확인) | review/REVIEW_room4_SPLIT.md ①, data/r18_rot8_*.json | `python3 r18_rot8_phase.py 21 24` |
| R2-38 | 4번 방 R40 UNSAT 창 7개(h=9 A seam, B sub2 r0·r1; h=10 A sub4 r0·r2·r3; h=11 B sub8 r3) 독립 재판정 UNSAT, 대비 3개와 ROT4 대조 6개 SAT. R41: Π {11,35,51,59} UNSAT, 최소 반사점 {35,51,59}(차트 {4,6,7}). | FINITE-UNSAT / SAT (독립 인코더) | review/REVIEW_room4_SPLIT.md ②③, data/r18_split_windows.jsonl | `python3 r18_split_windows.py <room4/code> all` |
| R2-39 | 1번 방 꼬리 판독: 조립은 CI(m)/GAP-RES를 cofinite 척도에서만 소비(T-TEL″ notes/72 §6, notes/50 §5 "every large anchor"). 무한히 많은 척도로는 불충분(AFFORD′의 밀도). 균일 N₀는 GAP-RES 전체(D 밖·짝수 g·sub-pool)를 덮어야 하고 α 조립 실효 문턱 ≈ 8N₀(기본 창 N/8). | PROVED-HUMAN(원문 판독) | review/REVIEW_room1_TAIL.md | – |
| R2-40 | Gadget P/Cor P/Gadget F 출처 = Lopez erdos-195-197-paper 9faf749 README Addendum 2·3(mission 7), Lean 저장소 erdos-197-gadget-p 비공개. T2·T3 → "출처 미확인", R2-35(ROT4 사망) → 출처 미확인 정리 전제. | 출처 확인 | review/SCOPE_COR3.md §0, ERRATA E17 | – |
| R2-41 | SCOPE T4(Theorem T3 탑 + 깊이 4~7)·T5(Prop W) 판정(2^18, 15개 색칠): 새 사살 없음(det34만 지속, 그 밖은 t = 9 앵커 이점). | 계산(유한 범위) | review/SCOPE_COR3.md §2, data/r19_scope_H18.json | `python3 code/r19_scope.py <room4/code> <room3/export> 18` |
| R2-42 | 3번 방 sturm34·rand34(s1, s2) 독립 재구현이 3번 방 colour()와 2^18까지 값 차이 0. 세 색칠 모두 축 (a)~(d) 충족(s2는 (d) 1회), T1~T5 모두 밖 → 모서리 안의 진짜 후보. | 계산(값 단위 일치) | data/r19_room3_identity.json, data/r19_scope_H18.json | `python3 code/r19_room3_identity.py <room3/export> <room4/code> 18` |
| R2-43 | Lopez A3 8칸 로그 주기(θ): Case 2(두 팀 모든 블록 Θ(2^t)), 증명된 Case 2 보조정리·T1~T5로 안 죽음, 축 (b)·(c) 구조적 위반 → ‴-SPLIT 정의역 밖, 일반 GAP-AFFORD′로만 조건부 제외(판정 (ii)). notes/50 "residue = ‴-SPLIT"은 모서리 위 잔여(E19). | PROVED-HUMAN(원문 판독) + 계산 | review/SCOPE_LOPEZ_A3.md | – |
| R2-44 | rot8b(4번 방 R47) 독립 재구현 = 4번 방 생성기(2^22까지 차이 0); 축 (a)~(d) 위반 0(2^18); Cor. 3 최소 예외 q ≤ 64에서 0,2,5,14,29,59,116,230,454(t=9..17) 증가; t=14: rot8irr q=12 예외 0 → rot8b 59; T1~T5 모두 밖(Gadget F 0). | 계산(값 단위 일치) | data/r20_rot8b_identity.json, data/r20_wh_geom.json, data/r19_scope_H18.json | `python3 code/r20_rot8b.py <room4/code> 22` |
| R2-45 | rot8b 칸 개수 세기: K = 9, 망가지는 클래스는 c0와 (ℓ0 < δ면 c0−1 / ℓ8 < δ면 c0−3) 중 하나, ℓ0+ℓ8 = 1/8 > 2δ → 깨끗 ≥ 2; 깨끗한 클래스 구멍 = 폭 1/8 두 개, 간격 3/8, 여유 ≥ δ(최악 = δ). 유리수 위상 517점 점검. 앵커 z ∈ [8,20] 8칸 모두 존재, Q2 적용, 차트 r ≠ 0은 (N′, 2N′+1] 상위집합. | PROVED-HUMAN + 계산 | review/REVIEW_room4_WH.md ②③④ | `python3 code/r20_wh_geom.py <room4/code> 18 22` |
| R2-46 | W-H(8,20,0.03,0.13,0.36; N0=256) 반례: N=256, 구멍 (0.03,0.13),(0.84,0.13), z=14,17,20 SAT(여유 0.035: z=20 SAT; 0.04·0.05: 전부 UNSAT); N=512 z=8..20, N=768·1024 z=20 UNSAT. 실제 rot8b 창 12/12, 이전 60/60은 4번 방 판정과 일치. 가정 바깥 시험: 양 끝 여유만 필요, 폭·간격·개수 위반 표본은 UNSAT. | FINITE-SAT (반례, 순서 재검사) / FINITE-UNSAT | review/REVIEW_room4_WH.md ⑤, data/r20_wh_sat.jsonl | `python3 code/r20_wh_sat.py <room4/code> actual,corner,transfer`; `python3 code/r20_wh_followup.py` |

제외한 파일:
- 5MB 초과: 없음. data/ 전체가 4.1MB이고 가장 큰 파일은 cegar20.err(902532 B)입니다.
- 중간 상태 파일: `data/j14_a.done`, `data/j14_s.done`(작업 완료 표시)
- 캐시: `exp/__pycache__/`
- 참고 저장소 클론: `src/` — erdos197-notes, Wkasel/erdos197, lopez/erdos-195-197-paper. 우리 코드가 아니므로 제외했습니다.

## 3. 정의와 가정
- 옥타브(블록): I_k = (N·2^k, N·2^{k+1}], A_k = N·2^k, k=0..L−1. N은 우리 방의 기준 척도이며, Lopez Theorem I의 M(구간 [M,2M+6])과는 다른 기호입니다.
- 프리픽스: [1,Z]. 각 팀은 홀짝 둘 다 포함하고, 작은 이진 블록 (2^j, 2^{j+1}]∩[1,Z]마다 양 색을 갖습니다. 순서에서 프리픽스 원소가 같은 팀의 창 원소보다 앞섭니다(PIN-Ω 형태).
- 두 팀 Y/X: 색칠 y_v. 소수 팀은 교대합니다(Y가 짝수 k에서 소수).
- 밀도: 옥타브 I에서 소수 S의 밀도 = |S|/|I| ≥ ρ. 간격 조건: S의 연속 원소 차 ≥ 3. 따라서 밀도 상한은 약 1/3입니다.
- 국소 밀도(다리 문맥): 빈 구간 E를 뺀 나머지에서의 밀도 |S∩(I∖E)|/|I∖E|. "1/3로 강제"는 간격≥3 조건 아래 이 값이 최댓값(≈1/3+O(1/|I∖E|))에 도달해야 한다는 뜻이고, LF에 의해 정확한 mod-3 격자 조각과 같습니다.
- 빈틈/구멍: 소수 S가 비어 있는 구간. 상대 위치는 (v−A−1)/A ∈ [0,1)입니다.
- 창 W(g,s,ph0): 팀 U의 j번째 소수 옥타브에서 상대 위치 [ph0+j·s, ph0+j·s+g) mod 1 위의 U 소수를 금지합니다. 창 크기 g는 상대 길이입니다. 이 구간은 상대 팀이 꽉 채우게 됩니다.
- 상대 빈틈 질량 g_m: 옥타브 m에서 빈틈의 상대 길이 합. 3번 방 Theorem D의 "빈틈 질량"과 같은 뜻으로 읽었지만, 그쪽 정의를 확인할 필요가 있습니다.
- 숲(T, m0, d): 메뉴 F = T∩[1,Z]. T∩I_{m0} 전체에서 출발해 y→2y−f(f∈F)를 T 안에서 따라갑니다. "d 안에 사멸"은 I_{m0+d}에 도달하는 원소가 없다는 뜻입니다. lem:orbit은 언젠가 사멸하는 것만 요구하므로 d는 유한 절단 매개변수입니다.
- 표류: 메뉴 반사 한 번에 상대 위치가 f/(2A_k)만큼 내려갑니다. 출발 옥타브 A에서 누적 표류는 ≤ Z/A입니다.
- ω: 5R에서 순서형 논증에만 사용했습니다(τ-강하). 이 방의 현재 결과에는 쓰이지 않습니다.
- 4번 방의 "큰 구멍 포함 밀도 공리"는 정확한 진술을 아직 받지 못했습니다. 이 방의 "국소 밀도"와 같은지 확인이 필요합니다.

## 4. 철회·막다른 길
- **CEGAR 11–12R "긴장" 해석 철회(13R).** 색 마스터 + 순서 오라클 CEGAR는 알려진 SAT 인스턴스(N=8, L=5, ρ=.25, Z=4)에서도 900초·2985 가젯에서 수렴하지 못했습니다. 그 증인은 오라클을 통과합니다. 따라서 비수렴은 아무 정보가 아닙니다. 개별 MUS 가젯(UNSAT 증명서)은 유효합니다.
- "ALT-ORBIT 희소성 ⇒ DOUBLING-BRIDGE"는 일반적으로 거짓입니다(LF′).
- 두 팀 d=2 숲 사멸을 시험 조건으로 쓰지 말 것: 색칠 단계에서 UNSAT이 되는 짧은 지평 인공물입니다(R2-10).
- N≤16에서 회전 창으로 숲 사멸을 판정하지 말 것: 표류가 덮개 여유보다 큽니다(R2-11).
- 팀당 창 2개로 원을 덮는 큰 창(g≳0.56)의 결합 UNSAT을 다옥타브 장애물로 해석하지 말 것: 한 팀 국소 장애물입니다(R2-12). g≥1−3ρ이면 다리입니다.
- **R15에서 하지 않기로 한 것 (PM 지시):**
  - HOLE-INTERVAL 손 증명: 결과가 회피자 설계 제약(g<g*)일 뿐 Case 2를 닫지 않고, 판정(R2-15)에서 Theorem C 색칠의 구멍이 g*보다 훨씬 작아 경로 자체가 무관해졌습니다.
  - d=2 충돌의 매개변수화: d=2는 Kasel의 "언젠가 사멸"보다 강한 짧은 지평 조건이라 Case 2와 연결되지 않습니다.
  - B3 셀(두 팀 + 숲 d=3): N=8의 유한 사례만 늘리고, SAT든 UNSAT이든 일반 진술로 이어지지 않습니다.
- 그 밖에 9차까지의 기각 목록(유한 창 장부, NG4 예산 사각형, 주기 W, mod-3 비율만으로 (B) 판정 등): docs/NO_RETRY_ko.md

## 5. 지금 실행 중인 작업
없음. R20 계산은 모두 끝났습니다.

## 6. 다음 태스크 제안 (우선순위순, 최대 3개) — R20 결과에 따라
1. **W-H′의 문턱 지도(선형 여유형으로)**
   - 목표: 양 끝 구멍 꼭짓점에서 (N, z, 바닥·위 선형 여유)의 SAT/UNSAT 경계를 재서, 로그 δ 대신 "창이 (N, N + c₁z]와 (2N − c₂z, 2N]를 통째로 포함" 형태의 c₁, c₂를 정합니다. 1번 방 증명기에 넘길 정확한 진술을 만드는 일입니다.
   - 산출물: 문턱표와 고친 진술.
   - 중단 기준: c₁, c₂가 N = 256..1024에서 안정되면 끝입니다.
   - 자기 평가: 유한 자료지만, 증명 대상 진술의 오류를 막습니다.
2. **Lopez hole theorem(θ 클래스 1, 감사 안 된 사람 증명) 검토** — 보류(PM R20). 4번 방의 "W-H가 θ 클래스 0에 통하는가" 결과를 보고 우선순위를 정합니다. 2번 방 예측: W-H형(한 옥타브, 구멍 ≤ 0.26)은 θ에 맞지 않습니다(θ는 옥타브의 약 0.57을 다른 클래스가 차지).
3. **보류 검증(4번 방 LB / GP / VC-long, 3번 방 Prop N / P)** 및 3번 방 sturm34·rand34의 창 정확 재판정.

## 7. 다른 방과의 접점
- 4번 방에 줄 것 (R20): W-H 매개변수 반례와 고친 진술(E21), R45 (iv) #10 원인(E22), Cor. 3 검사 q ≤ 64(E23).
- 1번 방에 줄 것 (R20): 증명기에 W-H를 넣을 때는 W-H′(N₀ = 512 또는 δ = 0.04)로, 그리고 무구멍 경우가 평행이동으로 Lopez Theorem I와 같다는 점(REVIEW_room4_WH ⑤-1).
- 1번 방에 줄 것 (R19): 꼬리 판독 정정 조건(E20, REVIEW_room1_TAIL §5).
- 3·4번 방에 줄 것 (R19): Gadget P/F 출처 미확인 표기, "residue = ‴-SPLIT"의 범위(E17·E19); 3번 방 sturm34·rand34 값 일치와 T1~T5 밖 판정.
- 4번 방에 줄 것 (R17 추가): LAT4는 Cor. 3 재증명, §4의 det34 범위 정정(E12).
- 3번 방에 줄 것 (R17 추가): R28 'Not covered' 오류와 det34 전부 사멸(E11).
- 4번 방에 줄 것:
  - TC-L5 (1)의 상수 정정("−6"→"−5.6", 또는 간격 상한 4 사용).
  - EP 괄호 속 "g≥2"를 "g≥3"으로.
  - Theorem C 색칠을 축 표본으로 쓸 때 ε≤0.093이 필요하다는 점(review/REVIEW_room4.md).
- 3번 방에 줄 것 (R16 추가): R23 경계 틈 E9, 엔진 음성 진술 E10, 구멍 없는 경로 Lemma W2(R2-27), 정확 판정기 `code/r16_lemmaW.py`(완전 판정, SAT 순서 재검사 포함).
- 3번 방에 줄 것:
  - Theorem C (a) 오류(밀도), (b) 오류(1−3ρ), (c) 틈(e^40, 일반 ε_t).
  - Theorem A 둘째 경우의 interior 서술, Theorem D 경계 λ*≈0 서술 보강(review/REVIEW_room3.md).
- 받아야 할 것:
  - 4번 방 "큰 구멍 포함 밀도 공리"의 정확한 진술. 판정 R2-15의 범위를 확정하는 데 필요합니다.
  - 정정에 대한 각 방의 수용 여부.

## 8. PM 질문 답변
(R20 지시: 0 → pm/KNOWN_RESULTS §A′(2b81b9f) 확인, SCOPE 표기 규칙에 반영; 1 → review/REVIEW_room4_WH.md(①~⑤), 2 → SCOPE_COR3 첫머리 규칙 + "모서리" 열 + rot8b 행, 3 보류 → §6-2.)
(R19 지시: 0 → pm/KNOWN_RESULTS §C′ 확인(main Theorem T3·Prop W를 T4·T5로 사용, Gadget P/F 출처 질문에 답함), 1 → review/REVIEW_room1_TAIL.md, 2 → SCOPE_COR3 §0 + ERRATA E17, 3 → SCOPE_COR3 §2 + R2-41·42, 4 → review/SCOPE_LOPEZ_A3.md, 5 보류 → §6-1·3.)
(R18 지시: 1 → review/SCOPE_COR3.md, 2 → review/REVIEW_room4_SPLIT.md, 3 보류 → §6-3.)
(R17 지시: 0 → REVIEW_room3_R28.md §0(W2 = Cor. 3 사례, 제안 1 취소), 1 → REVIEW_room3_R28.md, 2 → REVIEW_room4_OCT.md(LAT4 = Cor. 3 재증명), 3 보류 → §6-2.)
(R16 지시: 1 → review/ERRATA.md, 2 → review/REVIEW_room3_R23.md, 3 보류 → §6-3, 4 → §6.)
(R14 질문 Q1–Q4 답변은 아래에 유지합니다. R15 지시 항목은 §1, §2 R2-15~22, §4, §6에 반영했습니다. Q2의 "다리 없는 우회로" 중 꽉 찬 구간 경로는 R2-15에 따라 Theorem C 색칠에는 해당하지 않습니다.)

**Q1. LF/LF′의 정확한 진술과 "밀도 1/3일 때만 다리"의 뜻**
- LF는 R2-02, LF′는 R2-03입니다. 둘 다 손 증명입니다.
- "밀도 1/3일 때만"의 밀도는 옥타브 전체 밀도 |S|/|I|가 아니라 **빈 구간 E를 뺀 국소 밀도 |S∩(I∖E)|/|I∖E|** 입니다.
- 간격≥3 조건 아래 이 값의 최댓값은 1/3+O(1/|I∖E|)이므로, "1/3 이상으로 강제"와 "최댓값에 붙음(=정확한 격자, LF)"은 같은 뜻입니다.
- 관측 근거는 N=48 국소 두 팀 모델뿐입니다. 아래 옥타브가 12/36=1/3로 강제되어도 위 옥타브에 여유가 있으면 SAT이고, **두 옥타브가 동시에** 강제될 때만 UNSAT입니다. 등급은 EMPIRICAL이며 증명은 없습니다.

**Q2. Case 2의 실제 상황에서 이 밀도 조건이 충족되는가, 아니면 우회로는?**
- 현재 충족된다고 볼 근거는 없습니다.
- Theorem D 쪽: 숲 사멸(lem:orbit)이 강제하는 것은 Σg_m=∞(원 쓸기)뿐이고, LF′에 의해 g_m→0이 허용됩니다. 따라서 국소 밀도가 1/3에 붙도록 강제되지 않습니다. 3번 방 정리의 여집합(Σg_m<∞)은 사멸 실패이므로 Case 2에서는 일어나지 않는다고 이해하고 있습니다(3번 방 확인 필요).
- 4번 방 공리 쪽: 그 공리가 연속한 두 소수 옥타브(양 팀)에서 상대 빈틈 질량 ≥ 1−3ρ−o(1)을 강제한다면 LF로 격자가 강제되고 R2-04 영역에 들어갑니다. 정확한 진술을 받지 못해 판단을 보류합니다.
- 다리 없는 우회로 후보:
  1. 꽉 찬 구간 경로(R2-12): 상대 팀의 큰 구멍이 내 다수 옥타브에 꽉 찬 구간을 만들어 Lopez P/F/Theorem I을 발동시킵니다. 밀도 1/3이 필요 없지만, 구멍의 상대 길이 g≳0.56이 필요합니다. Theorem D는 작은 g를 허용하므로 이것도 강제되지 않습니다.
  2. 메뉴 성장 대각 논증(7R): Z→∞일 때 덩어리 절대 길이가 상대 길이로 커지도록 강제되는가. 반사자 지연(T-SHARP)과 경쟁하며, 4번 방의 잔여와 같은 지점입니다.
  3. 정직한 평가: 세 경로 모두 "작은 상대 구멍 + 느린 쓸기" 회피자(9R W를 불규칙 간격으로 고친 것)에 대한 반례 검사가 먼저 필요합니다.

**Q3. 4셀 현재 결과와 매개변수 진술 가능성 (N=8, L=5, ρ=0.25, 셀당 1800초)**

| 셀 | 결과 | 등급 | 매개변수화 |
|---|---|---|---|
| 숲 없음·두 팀 | SAT, 1799.5초 (대조군) | CERTIFIED | 존재만. 모든 N으로의 확장은 명시적 구성이 필요하며 현재 없음 |
| 숲 없음·한 팀 | SAT, 36초 | CERTIFIED | 같음 |
| 숲 있음·두 팀 | d=2: 색칠 단계 UNSAT (R2-10, N=16·32·64에서도) / d=3: TIMEOUT | FINITE-UNSAT / 미판정 | d=2 쪽은 메커니즘이 국소 산술(블록 3개, 메뉴 4원소)이라 **모든 N≥16 진술로 바꿀 가능성이 높습니다**(태스크 2). d=3은 아직 불가 |
| 숲 있음·한 팀 | d=2, d=3 모두 SAT (32초, 42초) | CERTIFIED | 존재만 |

- 정성 결론: 어려움이 크게 뛰는 축은 숲이 아니라 두 팀 순서의 결합입니다(숲이 없어도 약 50배). 이것은 계산 난이도 관찰일 뿐 정리가 아닙니다.

**Q4. N=32 확장으로 무엇을 판정하려 했고, 일반 진술을 뒷받침하는가**
- 목적: 창만으로 지평 안의 모든 숲을 죽이는 회전 구멍 구성(유한 Theorem D가 성립하는 최소 척도)에서 두 팀 순서가 여전히 존재하는지 판정하는 것이었습니다.
- 결과:
  - N=32에서 전멸에 필요한 창(g=.58)은 R2-12의 꽉 찬 구간 문턱 위에 있어, 판정 대상이 문턱 효과와 섞입니다. 결합 실행은 TIMEOUT이었습니다.
  - 장애물을 피하는 창(g=.54)은 N=64에서야 전멸시킵니다.
- N=32 결합 판정 자체는 유한 사례 추가에 그칩니다.
- 대신 이 확장으로 뒷받침되는 일반 진술은 두 가지입니다.
  1. 표류 유계: 누적 표류 ≤ Z/A이므로 창만으로 사멸하려면 덮개 여유 > Z/N가 필요합니다. 손 증명 가능하며 모든 N에 대한 진술입니다. 사다리 R2-11이 이를 정량적으로 확인합니다.
  2. 꽉 찬 구간 문턱 g*가 N=8과 16에서 같다는 척도 불변성. 태스크 1의 손 증명 동기입니다.
- 결론: "유한 지평에서 빠른 쓸기가 장애물을 만든다"는 것은 지평 인공물이고, 무한 회피자에 대한 반증이 아닙니다.
