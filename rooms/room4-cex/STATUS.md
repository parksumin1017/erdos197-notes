# room4-cex STATUS
- 방/세션: 4번 방 (GAP-AFFORD′ #4 증거 색칠) / 갱신: 2026-12-06 KST (PM 9회차) / 기준 main 커밋: fc6c74f

## 1. 한 줄 요약
9회차(Theorem W, 아래 Wythoff 집합 A = {⌊nφ⌋}):
- Π = (3,4)에서 시험한 가장 작은 c = 2.5의 M₀ = 89다(M = 89~377 UNSAT). c=3이면 M₀ = 34, c=4면 M₀ ≤ 21.
- c=4 최소 코어는 k = 8~12에서 20~53개 원소다.
- 피보나치 팽창 사상 후보(⌊xφ²⌋ 등 ±2)는 (i)~(iii)을 동시에 만족하지 못했다. 3-AP 38개 중 2개가 ±1 어긋난다.
- 대신 F₉ 코어의 반박은 **경우 나누기 없는 40걸음 강제 사슬**(Horn형)로 풀어 썼다.
- 크로네커 위상 어긋남(R54)·이음매 Lemma A(R56)·D=16 삼중쌍은 **보류**.

## 2. 결과 표
경로는 `rooms/room4-cex/` 기준. 재현 명령은 `rooms/room4-cex/`에서 `python3 code/...`로 실행한다. 스크립트는 자기 위치 기준 경로를 쓴다(데이터는 `../data/`, 없으면 스크립트 폴더). 필요 패키지는 python-sat. 기호는 §3.

| ID | 진술 (가정·범위 포함, 정확히) | 등급 | 근거 파일 | 재현 명령 |
|---|---|---|---|---|
| R1 | Lemma VC/SPLIT-Y: 팀 T의 단조 H-삼중쌍 (u,y,2y−u), u∈B_{i−1}, y∈B_i, 2y−u∈B_{i+1}이 비단조이려면 u가 이음매 i−1에서 변위되거나 y가 이음매 i에서 변위된다. 따라서 변위값 집합은 H-그래프의 꼭짓점 덮개이고 \|D_T(i−1)\|+\|D_T(i)\| ≥ ν(G_T(i)). | PROVED-HUMAN | REPORT.md §1.1, §3.3; lemma_drafts.md | — |
| R2 | Lemma GP: 교대 소유, T가 B_i의 소수(간격 ≥3), 상대팀이 B_{i±1}의 소수(간격 ≥3), 블록 하한 \|T∩B_i\| ≥ \|B_i\|/4 ⇒ 창마다 T의 변위값 ≥ \|B_i\|/6 − O(1). 간격 ≥ g ≥ 4이면 위쪽 점(y ≥ 5N/4+2) 전원이 매칭됨(GP(g)). | PROVED-HUMAN (+수치 검산 EMPIRICAL) | REPORT.md §1.1; lemma_drafts.md; code/lemma_check.py; data/logs/lemma_check.log | `python3 code/lemma_check.py` |
| R3 | Lemma DD-k: 단일 사용(블록 1·2), y_d ∈ B∩B_1 미-advanced, 앵커 a_t ∈ B∩B_1 미-displaced, w_0=2y_d−u (u∈B∩B_0), w_{t+1}=2w_t−a_t, w_1..w_{k−1}∈B∩B_2, w_k∈B∩B_3 ⇒ w_0 double duty. | PROVED-HUMAN | REPORT.md §5.3 | — |
| R4 | Lemma AP-6: p−2d,p,p+d,p+2d,p+3d,p+4d가 모두 T, p,p+d,p+2d∈B_1 미-displaced, p+3d,p+4d∈B_2 ⇒ 순서 순환. | PROVED-HUMAN | REPORT.md §7.4 | — |
| R5 | Lemma BFZ: y∈B_i=(N,2N]의 다리 (z,y,2y−z), 2y−z∈B_{i+1} ⇒ z < 2(y−N). y ≤ 5N/4이면 H-다리 없음, 반사점은 두 옥타브 이상 아래. | PROVED-HUMAN | lemma_drafts.md | — |
| R6 | Lemma LB: 간격 ≥ g ≥ 6, 교대가 크기 M0 이상의 옥타브까지 성립 ⇒ 숨은 점 H=T∩(N,5N/4]의 장거리 다리 그래프 ν ≥ \|H\| − 4 − 2M0/g (g=5: \|H\|/2 − 4 − 2M0/g). | PROVED-HUMAN (+수치: g=3..12에서 결손 ≤ 6, EMPIRICAL) | lemma_drafts.md; code/lemma_lb.py; data/logs/lemma_lb.log | `python3 code/lemma_lb.py` |
| R7 | **Lemma EP**: ω-열거 ≺(T 내부 단조 3-AP 없음). z0<z0'∈T, 1 ≤ z0'−z0 < g, q=max(pos z0, pos z0'). T가 희소인 옥타브 B_i=(N,2N]의 y∈T, pos(y)>q, y>N+z0'/2이고 상대팀이 B_{i+1}에서 간격 ≥ g이면, 2y−z0, 2y−z0' 중 T에 속한 것이 y보다 앞선다 ⇒ y는 이음매 i에서 변위. 따라서 충분히 큰 창마다 (가장 낮은 ≤ z0'/6+1개 제외) 소수팀 전원 변위(WMD). | PROVED-HUMAN | lemma_drafts.md (Addendum) | — |
| R8 | **Lemma P5**: "모두 disp"(사용되는 u ∈ T∩B_{i−1}이 사용되는 소수값 y보다 앞) 아래, 소수값 y1<y1+d, y2 (y2<y1+2d)와 u3=y1−d, u2=2y2−y1−2d, u1=y2−2d ∈ T∩B_{i−1}, w1=y1+2d, w2=2y1+4d−y2 ∈ T ⇒ y1+d ≺ w1 ≺ w2 ≺ y1+d 순환. | PROVED-HUMAN | lemma_drafts.md (Addendum) | — |
| R9 | Lemma Q4: 모두 disp(B_1) + 단일 사용(B_2), 소수값 y1<y2, y3, d=y2−y1, u1=y1−d∈T∩B_0, w=y2+d∈T∩B_2, u2=2y3−w∈T∩B_0, u3∈T∩B_0, v=2w−u3∈T∩B_3 ⇒ w double duty. | PROVED-HUMAN | lemma_drafts.md (Addendum 2) | — |
| R10 | 4블록 ABAB, 지불자 자유, 간격 3, 블록 하한 1/4, 상한 1/2, **mod 4 분할(블록 ≥16)**, 단일 사용(두 팀), WMD 강제(존재형): M=8 UNSAT(110.7초), M=12 UNSAT(2498.8초). 대조: 단일 사용 OFF → SAT; WMD 없이 단일 사용 → SAT(M=8 2.7초, M=12 122.8초). mod 3만이면 SAT. | FINITE-UNSAT | data/results.jsonl (exp=wmd_forced, chain tag _base_mod4*); data/logs/wmdF_12_4_mod4.log, base12_mod4.log | `python3 code/wmd_forced.py 8 4 4 on`; `python3 code/wmd_forced.py 12 4 4 on`; `python3 code/chain.py 12 4 --su --diffuse --eager --asplit 4` |
| R11 | 위 모델의 고정 색칠 최소 AP 증명서: M=8 → 6 AP(팀 B), M=12 → 5 AP(= P5 사례 y1=30,d=10,y2=33). | FINITE-UNSAT | data/witness/wmdF_M8_L4_4_su0.json, wmdF_M12_L4_4_su0.json; results.jsonl (exp=apmus_wmd) | `python3 code/apmus_wmd.py data/witness/wmdF_M12_L4_4_su0.json` |
| R12 | 5블록 ABABA, M=8, 지불자 자유, ASPLIT 3+4+8, 하한 1/4: 단일 사용 ON UNSAT(100.6초), OFF SAT. 단일 사용을 팀 B에만 걸어도 UNSAT. 9그룹 core K2={mod3 B1, mod4 B1, mod8 B2, mod8 B3, 하한 B0, 하한 B3, 단일사용 B: B1,B2,B3} UNSAT(최소성 미확정). | FINITE-UNSAT | results.jsonl (exp=chain, mus3); data/logs/r9_K1_minus_m3B3.log | `python3 code/chain.py 8 5 --su --diffuse --eager --asplit 3,4,8` |
| R13 | M=8에서 블록 1=(16,32]의 B 소수 패턴(간격 ≥3, mod 3·mod 4 이색)은 {17,22,27,32} 단 하나(mod 4만: 45개, M=12: 799개). | FINITE-UNSAT (완전 열거, 독립 검증 없음) | data/logs/b1_patterns.txt, b1_patterns_M12.txt | REPORT.md §5.1의 열거 코드 |
| R14 | M=12 4블록 SAT 해 27개(블록 1 패턴 27종): 블록 0~3 색칠 고정 5블록 연장이 단일 사용(팀 B) 아래 27/27 UNSAT, 단일 사용 OFF 27/27 SAT. | FINITE-UNSAT (각 사례) / 일반화는 EMPIRICAL | results.jsonl (exp=sample4, ext5); code/sample4.py, ext5.py | `python3 code/ext5.py data/witness/s4_M12_a_1.json` |
| R15 | P5·P6의 모든 사본을 금지해도 축(ABAB, 간격 3, 하한 1/4, 상한 1/2, mod 4 또는 mod 3+4)을 만족하는 색칠이 M=8,12,16,24,32에서 존재. 그 색칠들은 WMD+단일 사용 순서 판정에서 모두 UNSAT(증명서 16,14,7,5,4 AP). | EMPIRICAL (유한 SAT 증거 저장, 독립 검증 미실시) | data/witness/p5avoid_*.json; results.jsonl (exp=p5avoid, ordchk) | `python3 code/p5avoid.py 32 P5,P6`; `python3 code/ordchk.py data/witness/p5avoid_M32_P5P6.json` |
| R16 | 구멍(소수에 길이 \|B\|/4, \|B\|/2, B1·B2·B3의 아래·가운데·위) 강제 색칠 96개 표본(M=16, 32): WMD+단일 사용 아래 전부 UNSAT, 증명서 4~61 AP. | EMPIRICAL | results.jsonl (exp=holes); code/holes.py | `python3 code/holes.py 32 B1bot 2 4` |
| R17 | 존재 보조정리(일반 축): mod 4 분할 + 간격 ≥3 + 밀도 공리 ⇒ 큰 소수 이음매마다 (EP 변위 + 그 이음매의 double duty 없음) 아래 AP ≤ S개, 점 ≤ 2S개의 모순 증명서가 (N/2, 4N] 안에 존재(S 상수). Theorem C 족에서는 S = 7로 증명(R24). 일반 축에서는 미증명. | CONJECTURE | lemma_drafts.md (Addendum 3) | — |
| R23 | **Lemma L5 (이음매 빗)**: B_{i−1}=(N/2,N], B_i=(N,2N], T가 B_i 소수. 소수값 y<y'=y+d에 대해 T∩B_{i−1} 전부가 y, y'보다 앞서고 a=y−5d, a+2d, a+3d, a+4d=y−d ∈ T∩B_{i−1}이면 3-AP 없는 순서가 없다(AP 5개, 점 6개). | PROVED-HUMAN | lemma_drafts.md (Addendum 3); data/logs/theoremC.jsonl (M=32, φ=0.8 증명서가 a=34, d=7 사례) | `python3 code/theoremC_gen.py 32 4 0.8` |
| R24 | **Theorem TC-L5**: 결정적 Theorem C 색칠(O_t 소수 = 잔여 {t, t+3} mod 7, 소유 A ⟺ t 홀수, 구멍 폭 ε_t ≤ 1/10, 위상 임의)의 팀 T의 3-AP 없는 ω-순서에서, 충분히 큰 모든 t(T가 O_t 소수 소유)에 대해 T∩O_t의 어떤 값이 double duty(β_{t−1}의 높은 원소이자 β_t의 낮은 원소). 따라서 Inv_T(2^{t−1}) ≥ \|O_t∩T\|+1(이 가격 부분은 Kasel L-DOUBLE-DUTY, notes/79 §1에 외부 의존. 같은 옥타브의 double duty가 여럿이어도 \|O_t∩T\|+1). 증명서 크기 AP ≤ 7, 점 ≤ 10(t와 무관), t ≥ max(10, t_EP). 2번 방 검토(77f5832)를 반영해 상수를 0.012345N − 5.6으로 정정. | PROVED-HUMAN (자체 검토) + 산술 부분 수치 확인 660사례(t ≥ 9 전부 성립) | lemma_drafts.md (Addendum 3); REPORT.md §13.3; code/tc_l5.py; data/logs/tc_l5_7_17.json | `python3 code/tc_l5.py 7 17` |
| R25 | Theorem C 색칠(ε = 1/10, 구멍 t ≥ 3 전 블록, φ_A ∈ {0, 0.1, …, 0.9}, φ_B = φ_A+1/2), 4블록 M=8·16·32, 존재형 WMD + 두 팀 단일 사용: 30/30 UNSAT. 증명서 5~32 AP. 분류: P5 6개, P5 퇴화형(y2=y1) 2개, L5 1개, 새 패턴 21개. 축을 전부 만족하는 경우는 M=32의 9개(크기 16 블록은 mod 4 분할 실패, 밀도 미달 3회). | FINITE-UNSAT | REPORT.md §13.2; data/logs/theoremC.jsonl; code/theoremC_gen.py, classify_tc.py, run_tc.sh | `bash code/run_tc.sh`; `python3 code/classify_tc.py` |
| R26 | 비교(Theorem C 가정 밖, ε = min(0.9, 6/t)): 3번 방과 같은 t ≥ 6 구멍에서 M=8·16·32 × φ 0, 0.5 → 6/6 UNSAT. 모든 블록 구멍판은 M=8 SAT(블록 0·1 소수가 비어 WMD 공허, 축 위반 — 반례 아님), M=16·32 UNSAT. | FINITE-UNSAT (비교용, 가정 밖) | data/logs/theoremC.jsonl (eps 필드 "OUTSIDE HYPOTHESIS"), data/logs/theoremC_SAT_M8_phi*.json | `python3 code/theoremC_gen.py 32 4 0.0 --room3 --hole_from 6` |
| R27 | 절제: 같은 Theorem C 색칠(ε = 1/10)에서 WMD만 → 30/30 SAT, 단일 사용만 → 31/31 UNSAT(M=8·16·32). | FINITE-UNSAT / SAT (각 사례) | data/logs/theoremC_ablate.jsonl; code/tc_ablate.py | `python3 code/tc_ablate.py 32 0.0 0 1` |
| R28 | 고정 Theorem C 색칠(ε = 1/10) 4블록 창의 모든 3-AP 없는 순서에서 double-duty 값 수의 최솟값(정확, WMD 없음): M=8 → 12(φ 0), 10(φ 0.5) / 가운데 값 48. M=16 → 50(φ 0), 46(φ 0.5) / 가운데 값 96. WMD를 더해도 M=8은 같음. | FINITE-UNSAT (하한 쪽) + SAT 증인 (상한 쪽) | data/logs/theoremC_mindd.jsonl; code/tc_mindd.py | `python3 code/tc_mindd.py 16 0.0 0 96` |
| R29 | "단일 사용"(double duty 금지)은 ω에서 공짜가 아니다: Kasel L-DOUBLE-DUTY는 가격이며(R24의 결론이 바로 그 가격), double duty는 창마다 Θ(M)개 강제된다(R28). 따라서 R10·R25·R24는 GAP-AFFORD′에 대해 존재 규모 수요 하한이고, 공급 상한이 없으면 모순이 아니다(NG4). | PROVED-HUMAN (논리적 귀결; NG4는 Kasel notes/62 §4) | REPORT.md §13.6; §8 아래 | — |
| R30 | 판정: 공급 고리 S("어떤 팀이 무한히 많은 소수 앵커에서 Inv_T(2^{m−1}) ≤ \|O_m∩T\|")는 T-TEL″ 아래 GAP-AFFORD′에서 공허하게 따라 나온다. 역은 double duty 강제 X가 있어야 성립한다. Theorem C 족 F에서는 X = TC-L5이므로 S_F ⟺ GAP-AFFORD′_F ⟺ "F에 유효 쌍 없음"(순환). 일반 축에서 빠진 것은 R17. | PROVED-HUMAN (논리) | lemma_drafts.md (Addendum 4); REPORT.md §14.1 | — |
| R31 | Theorem C 4블록 창(ε=1/10), 팀별 3-AP 없는 순서만: 앵커별 Inv_T 정확 최솟값. M=8 φ0: A 41/존재 11, 207/10; B 37/5, 115/22. M=8 φ0.5: A 36/12, 156/8; B 35/4, 141/24. M=16 앵커 1: A 223/10(φ0), 169/8(φ0.5); B 180/22, 212/24. 모든 경우 문턱(존재+1)의 3~22배. M=16 앵커 2는 2400초 안에 판정 못 함/취소. | FINITE-UNSAT (하한) + SAT 증인 | REPORT.md §14.2; data/logs/tc_inv.jsonl, tc_inv16.out; code/tc_inv.py, tc_inv_rc2.py | `python3 code/tc_inv.py 8 0.0 0`; `python3 code/tc_inv_rc2.py 16 0.0 A 1` |
| R32 | 같은 창에서 한 팀의 두 앵커 최솟값은 한 순서로 동시에 달성되지 않는다(M=8, 두 위상, 두 팀, WMD 유무 8/8). 두 앵커 합의 최솟값은 최솟값의 합보다 14~27 크다. ROT4 대조 A는 앵커별로는 존재 미만(4/8, 0/16)이 가능하다. | FINITE-UNSAT (각 사례) | REPORT.md §14.2; data/logs/tc_inv.jsonl | `python3 code/tc_inv.py 8 0.5 0` |
| R33 | 블록 증분(M=8, L=4→6, 팀별, TC φ 0·0.5와 ROT4): (a) L블록 최적 순서를 얼리면 모든 경우(ROT4 포함) L=5로 연장 불가(구별력 없음). (b) 팀 최솟값 e의 최소 선행자 수는 L≤6에서 0(유계). (b′) Π=T∩B_0을 초기 구간으로 만드는 비용은 TC 16→79→136(B), 15→33→121(A), ROT4 A 1→35→165 등으로 모두 자람. 이 크기에서는 Theorem C 고유 현상이 아님. | FINITE (정확 최솟값) / 해석은 EMPIRICAL | REPORT.md §14.3; data/logs/tc_grow.jsonl; code/tc_grow.py | `python3 code/tc_grow.py 8 0.0 B 4 6 prefix` |
| R34 | **Lemma OCT**: 고정 앵커 a, a+d ∈ X(a ≡ c mod d), O_t의 클래스 c 원소가 2^t+s … 2^{t+1}−s'일 때 a ≥ 2s + s' + 6d이면, 클래스 c 구간 전체를 무한히 많은 t에서 갖는 X는 permutable 아님(3번 방 R30 = Lopez Corollary I의 차트 형태에서 두 줄). 앵커는 초기 구간에 있을 필요 없음(ω에서 고정 쌍은 선행자 유한). | PROVED-HUMAN (외부: Lopez Theorem I(Lean), 3번 방 R29·R30) | lemma_drafts.md Addendum 5 §1 | — |
| R35 | Lemma OCT의 정확 확인: d=4, t=8, 앵커 a, a+4를 먼저 두고 클래스 a mod 4의 O_8 구간: a = 1~28 SAT, 29~44 UNSAT. 전환점이 정확히 T − 2N = 8(N=57, T=2N+7은 SAT: W₀*(2N+7) 거짓과 일치). | FINITE-UNSAT / SAT (각 사례) | data/logs/w_anchor.jsonl; code/w_anchor.py | `python3 code/w_anchor.py 4 8 1 44` |
| R36 | **Theorem LAT4**: 블록별 mod 4 격자 색칠(t ≥ t0의 모든 블록에서 각 잔여류가 단색)은 수열 (소수 팀, 소수 클래스 집합)이 무엇이든 무효 쌍이다. 특히 "같은 잔여류를 매 블록 번갈아 소유"도 무효(PM 예상 반박). 증명: 블록마다 각 팀이 클래스 구간을 하나 이상 통째로 가짐 → 비둘기집 → Lemma OCT. (main chart_lemma Cor. 3의 q=4, C=0 경우와 같은 결론이며 Kasel ALT-DEAD의 재증명.) | PROVED-HUMAN (R34에 의존) | lemma_drafts.md Addendum 5 §2; REPORT.md §15.2 | — |
| R37 | 구멍 뚫린 준격자: 구간당 예외 C개 이하면 무효(main Cor. 3). 소수 구간만 뚫리거나 다수 구간만 뚫리면 다른 팀의 깨끗한 구간으로 무효. 살아남으려면 모든 법 d에서 두 팀의 모든 클래스 연속 구간이 결국 비 ≈ 2보다 짧아야 하고, 간격 ≥3 소수에서는 이것이 2-adic 분할(비격자)을 뜻한다. | PROVED-HUMAN (R34, main Cor. 3에 의존) | lemma_drafts.md Addendum 5 §3 | — |
| R38 | R18 방식 정확 시험(Π = X∩[1,64] 먼저, 창 ≤ 300값, 206회, 최대 43초): UNSAT 창 수 h=9/10/11/12 — altlat(대조) 9/11, 9/12, 4/8, 0/8; altshift(대조) 9/11, 7/12, 2/8, 0/8; rotlin 2/8, 2/12, 1/12, 0/12; rotlog 3/8, 2/12, 2/12, 0/12; ROT4 0/8, 0/12, 0/12, 0/8. h=12는 죽은 대조도 통과하므로 구별력 없음. 모든 높이를 통과한 후보 없음. Kasel S5 증인은 비 40~126의 클래스 연속 구간을 가짐. S5-ALT 교대 증인은 이미 비격자(블록마다 소수가 클래스 3~4개)이고 W₀ 창 0. | FINITE-UNSAT / SAT (각 창) / 해석 EMPIRICAL | REPORT.md §15.3–15.4; data/logs/r4_alt.jsonl, s5_chart_scan.jsonl; code/r4_alt.py, s5_chart_scan.py | `python3 code/r4_alt.py rotlin 9 12 --sub` |
| R39 | Kasel GAP-AFFORD‴-SPLIT 축 점검(notes/83 §0의 (a)~(d), [1,2^13]): rotlin·rotlog는 (b) 위반(2^t 바로 위에서 매번 −1~−1.25, 17·20회) → 4회차 R38의 준격자 결과는 축 밖. rot8irr(로그 8칸, 블록마다 frac(t·황금비) 회전, 소수는 칸 안 4걸음·칸 경계 3걸음)는 (a)~(d) 모두 만족(최악 (b) 여유 +2), m=3,5,6,7 ASPLIT도 t ≥ 7에서 만족, d ≤ 16 클래스 연속 구간 비 ≤ 1.825(Lemma OCT·Cor. 3 밖). (e)는 미부과. | FINITE (기계 점검) | REPORT.md §16.2; code/split_axes.py, r4_alt.py | `python3 -c "import r4_alt,split_axes; print(split_axes.report(r4_alt.make('rot8irr',13),13)['ok'])"` (code/에서) |
| R40 | rot8irr의 R18 방식 정확 시험(Π = X∩[1,64] 먼저): UNSAT 창 h=9 (A seam, B sub2 r0·r1), h=10 (A sub4 r0·r2·r3), h=11 (B sub8 r3), h=12 없음. 고정 법 창 q=4: h=9 2/8, h=10 3/8, h=11 0/4(다수팀 창은 300값 초과로 미시험), q=8: 0/16, 0/16, 1/16. ROT4는 같은 고정 법 창 72개 전부 SAT. | FINITE-UNSAT / SAT (각 창) | REPORT.md §16.3; data/logs/r4_alt.jsonl, r5_fixedq.jsonl; code/r5_fixedq.py | `python3 code/r5_fixedq.py rot8irr 4 9 11 mus` |
| R41 | rot8irr UNSAT 창의 정확 MUS(전이성 고정, AP·Π 원소 군 삭제법): 다수팀 잔여류 창은 AP 96~351개, 점 45~115개(블록 전체), 같은 클래스 Π 원소 3~7개만 사용(예: h=11 B sub8 r3 → Π {11,35,51,59} ≡ 3 mod 8, 차트 {1,4,6,7}). 같은 q=4에서 차트 길이 128 → 256일 때 점 45 → 93~111로 선형 증가. 소수팀 seam 창 1개는 AP 473, Π 14개. 메커니즘 = 구멍 뚫린 W₀(구멍 = 그 클래스의 소수 칸, 로그 측도 약 1/4). 높이 무관 증명서 없음(중단 기준 충족, R22식 강체성 비적용). | FINITE (정확 MUS) | REPORT.md §16.3; lemma_drafts.md Addendum 6 §2; data/logs/r5_mus.jsonl, r5_fixedq.jsonl; code/r5_mus.py | `python3 code/r5_mus.py rot8irr 11 B sub8r3` |
| R42 | (R46으로 대체) Conjecture W-H: 반사점 집합 R(\|R\| ≥ 3)을 먼저 두고 창 (N,2N]에서 로그 측도 ≤ δ의 구멍을 뺀 집합에는 (큰 N, 적절한 구멍 위치에서) 3-AP 없는 순서가 없다. δ ≈ 1/4에서 성립하면 rot8irr 다수팀이 모든 높이에서 죽는다. "적절한 위치"는 필요하다: 구멍 비율 0.13~0.30인 다수팀 창 여럿이 SAT. | CONJECTURE | lemma_drafts.md Addendum 6 §3 | — |
| R43 | h=12 UNSAT 부재의 원인: 같은 종류 창의 SAT 전환이 아니라 Π ⊆ [1,64]에서 q = 2^{h−8}이 커져 같은 클래스 차트 반사점이 ≤ 4로 줄어든 탓. q=8 h=12 다수팀 창(316~424값): Π ⊆ [1,64]면 0/8, Π ⊆ [1,128]이면 r=0 UNSAT, 고정 앵커 쌍(차트 z ≥ 8)이면 rot8irr 4/8·rot8b 6/8 UNSAT. | FINITE-UNSAT / SAT (각 창) | REPORT.md §17.0; data/logs/r5_fixedq.jsonl, r6_pimax128.out, r6_anchor.jsonl; code/r5_fixedq.py, r6_anchor.py | `LIMIT=500 TEAM=A python3 code/r5_fixedq.py rot8irr 8 12 12`; `python3 code/r6_anchor.py rot8b 8 11 12` |
| R44 | rot8irr 결함: 클래스가 한 칸 경계에서 두 번 내려갈 수 있어 t=14에서 다수팀이 mod 8 클래스 구간을 예외 1개로 가짐(무한히 자주면 main Cor. 3 범위). 교체 족 rot8b(칸 경계마다 정확히 한 번 감소): [1,2^17]에서 축 (a)~(d)·m=3,5,6,7 ASPLIT 성립, 블록당 간격 3 정확히 8개, 클래스 구간 최소 예외 수 14, 29, 59, …, 116824(h=9…22)로 Cor. 3 밖. R40·R41(t ≤ 13, 예외 ≥ 14)은 유한 결과로 유효. | FINITE (기계 점검) | REPORT.md §17.1; lemma_drafts.md Addendum 6 §3.0; data/logs/r6_cor3check.jsonl; code/r6_cor3check.py | `python3 code/r6_cor3check.py rot8b 9 16` |
| R45 | W-H 유한 지형(차트, 정확 SAT): (i) 구멍 없을 때 (z,z+1) 쌍은 T ≥ 2N − z + c(N−z), c ∈ {5,6,7}(N=128, z=0..12)에서 UNSAT. (ii) N=256에서 \|R\|=2와 4의 32위상 지형 동일, 짝수 차 {0,2}는 늘 SAT. (iii) 구멍 1개(1/8, 1/4)·2개(1/8, 1/2 간격): SAT ⟺ 어떤 구멍이 λ≡0에 닿음. 바닥 값 N+1 또는 N+2 하나만 빠져도 SAT. (iv) 무작위 3구멍 21/24 UNSAT(실패는 합친 폭 > 1/4 또는 위쪽 여유 0.07). (v) 실제 rot8irr 구멍의 차트 이전 23/24 일치. (vi) 후보 W-H 가정을 만족하는 무작위 42/42 UNSAT(N=256, 512). | FINITE-UNSAT / SAT (각 사례) | REPORT.md §17.2; lemma_drafts.md Addendum 6 §3.2; data/logs/chart_wh.jsonl, chart_wh2.out, chart_wh3_*.out; code/chart_wh.py, chart_wh2.py, chart_wh3.py, chart_transfer.py, chart_wh_table.py | `python3 code/chart_wh.py shift 128`; `python3 code/chart_wh3.py 256 30` |
| R46 | Conjecture W-H(z0,z1,δ,w,g) 후보 진술(R42 대체): N ≥ N0, 반사점 쌍 (z,z+1), z0 ≤ z ≤ z1, ThFG(N−z−1, N−z; L=N)(창 (N,2N])에서 a-구간 [N(2^{α_i}−1), N(2^{α_i+w_i}−1)) 최대 2개(w_i ≤ w, α_1 ≥ δ, α_2 ≥ α_1+w_1+g, α_k+w_k ≤ 1−δ)를 빼면 3-AP 없는 순서 없음. 자료가 지지하는 값: (8, 20, 0.03, 0.13, 0.36), N0=256. | CONJECTURE (유한 근거 R45) | lemma_drafts.md Addendum 6 §3.3 | — |
| R47 | (2번 방 감사 보완 반영: r ∈ {1,2,3} 클래스의 차트 상은 [N, 2N−1], N′ = 2^{h−2}−1, h ≥ 10에서 적용) **Theorem (W-H 조건부): rot8b는 무효 쌍이다(두 팀, 회전 위상 수열 무관).** 블록마다 다수팀 구멍이 λ≡0을 δ=1/32만큼 비켜 가는 클래스(mod 4)가 ≥ 2개(칸 K=8 또는 9, 클래스가 칸마다 1씩 감소, 양 끝 부분 칸이 동시에 δ보다 짧을 수 없음). 비둘기집으로 한 클래스가 무한히 자주 깨끗하고, z ∈ [8,20]인 앵커 쌍이 두 팀 네 클래스 모두에 존재하므로 W-H(8,20,0.03,0.13,0.36) 적용. 기계 확인 h=9~24(깨끗한 클래스 ≥ 2, 구멍 ≤ 2개, 폭 ≤ 0.13, 간격 ≥ 0.371, 여유 ≥ 0.034). 실제 창 정확 SAT 52/52가 "깨끗 ⟺ UNSAT"과 일치. | PROVED-HUMAN (W-H 조건부) + FINITE 확인 | lemma_drafts.md Addendum 6 §3.4; REPORT.md §17.3; data/logs/r6_clear_rot8b_9_24_0.03125.json, r6_anchor.jsonl; code/r6_clear.py | `KIND=rot8b python3 code/r6_clear.py 9 24 0.03125`; `python3 code/r6_anchor.py rot8b 4 9 11` |
| R48 | 모서리 표기(pm KNOWN_RESULTS §A′): rot8irr·rot8b와 R39~R47은 SPLIT **모서리 안** 결과. W-H와 main §6 구간 사슬의 관계: 같은 계열(고정 앵커 구간 가젯), 다른 체제. W-H는 한 옥타브, 배가 겹침 O(1), 정확 MUS 다리 4개 깊이 2. §6은 2옥타브, 선형 겹침, main §5 θ s≈355 MUS 다리 19개 깊이 3. 서로 특수 경우 아님. | FINITE (MUS 비교) + 논리 | lemma_drafts.md Addendum 6 §3.3 끝; REPORT.md §18.1; code/theta_mus.py; data/logs/theta_mus.jsonl | `python3 code/theta_mus.py` |
| R49 | θ 클래스 0(**모서리 밖**, main scripts/toptarget.py 정의 그대로)에는 W-H형 창이 없다: 옥타브 창 구멍 폭 최댓값이 모든 위상에서 ≥ 0.228, W-H 가정 만족 위상 0/64, 정확 SAT (N,2N+8] 반사점 0·1 먼저 N=128·256에서 0/64 UNSAT. 죽이는 창은 (N,cN] c=2.5: 1/32, 3: 9/32, 3.5: 22/32, 4: 27/32 UNSAT(N=128). 목표값: 창 로그 길이 ≥ log2 3, 구멍 ≤ 5, 폭 ≤ 1/3, 간격 ≥ 0.025, 끝 여유 불필요. 정확 MUS는 다리 7개 옥타브 0→1, 깊이 2(제3의 체제). 중단 기준에 따라 θ에 대한 W-H 추적 중단. | FINITE-UNSAT / SAT | lemma_drafts.md Addendum 6 §3.5; REPORT.md §18.2; code/theta_wh.py, theta_len.py; data/logs/theta_geom.json, theta_wh.jsonl, theta_len.jsonl | `python3 code/theta_wh.py sat 128 8`; `python3 code/theta_len.py 128 3` |
| R50 | 게으른 전이성 정확 판정기(lazy_order.py, 3-순환 CEGAR, 건전·완전): N=256 네 사례에서 즉시 인코딩과 일치. | FINITE (도구 검증) | code/lazy_order.py; REPORT.md §18.3 | — |
| R51 | W-H(8,20,0.03,0.13,0.36) 경계 보강: N=768 사전 등록 8사례(가정 만족 7, 바닥 여유 위반 대조 1) → 7/7 UNSAT, 대조 SAT(각 25~170초). N=1024는 사례 1·2(z=8, z=20) UNSAT, 나머지 6사례는 7회차 중단으로 미실행. 반례 없음 → 매개변수 유지. | FINITE-UNSAT / SAT | REPORT.md §18.3; code/wh_n1024.py; data/logs/wh_n1024.jsonl | `python3 code/wh_n1024.py 768` |
| R52 | AGY-4 결과 독립 재현(이 방 인코더, kron_common.py): B3 표 4/4 일치(\|P\|=97/96 포함), K3 D=1 삼중쌍 3족 × M=64·128 6/6 UNSAT, K3-Rat5(S(1/5), R={1,2,5}, [6,X]) X=100·200·300 SAT, 따름정리 1b 첫 쌍 M=128(L 0.45·0.49 SAT, 0.55·0.60 UNSAT). AGY 스크립트 exp12b 재실행도 보고서 표 2와 일치. | FINITE (재현) | REPORT.md §19.0; code/kron_common.py | — |
| R53 | 고정 위상 크로네커 S(α,L,β), α ∈ {1/φ, √2−1}, L ∈ [0.20, 0.49], β = k/8, 사전 등록 비공선 삼중쌍 7개씩(672개), 창 (M,4M]: D ≤ 8 삼중쌍은 모두 M ≤ 384에서 UNSAT. D=16 하나 (6,32,50)(√2−1, L=0.49, β=0.75)는 M=384·512에서 SAT(지시 상한, 미판정). 임계 L_c 없음. | FINITE-UNSAT / SAT | REPORT.md §19.1; code/kron_sweep.py; data/logs/kron_sweep.jsonl, kron_*.out | `python3 code/kron_sweep.py invphi 0.30 64,128,256` |
| R54 | 위상 어긋남(반사점 위상 0, 창 위상 δ = k/32): 한 옥타브 창 (M,2M]은 M=128에서 L=0.30·0.45, 첫 쌍·D=1 삼중쌍 모두 32/32 SAT. (M,4M], D=1 삼중쌍, M=128: SAT 위상 수 L=0.45: 0, 0.40: 2, 0.35: 10, 0.30: 12, 0.25: 16 (모두 δ≈1/2 둘레 띠). L=0.30은 M=128·256·512에서 12 → 10 → 8. 첫 쌍(공선)도 L=0.45에서 δ ∈ [0.375, 0.72] UNSAT. → L_c(M=128) ∈ (0.40, 0.45]. | FINITE-UNSAT / SAT | REPORT.md §19.2; code/kron_mismatch.py; data/logs/kron_mismatch.jsonl, kmis_*.out | `RTYPE=D1 python3 code/kron_mismatch.py invphi 0.30 128 4` |
| R55 | 위상 뒤집기 색칠(짝수 옥타브 위상 0, 홀수 1/2): L=1/2(두 팀 폭 1/2)은 1/φ·√2−1 모두 첫 쌍부터 M=64에서 UNSAT. L=0.30 A팀: 첫 쌍 M=64~256 SAT. 삼중쌍 5개는 M=64·96·128 SAT, 192 UNSAT(4개는 256에서 다시 SAT). (1,2,5)는 M=160·224·320·384 UNSAT(448·512는 시간 초과로 중단). | FINITE-UNSAT / SAT | REPORT.md §19.3; code/kron_flip.py; data/logs/kron_flip.jsonl | `python3 code/kron_flip.py invphi 0.3 A 64,128,192,256` |
| R56 | 구조 쪽 틀(sturm34 포함): 크로네커 집합의 차트는 크로네커 집합(α′=frac(qα), β′=frac(fα+β)). sturm34 소수 = α = L ≈ 0.2957인 크로네커 호이고 소유는 옥타브 교대. 회전 위상 족 사멸 = Lemma A(위상 어긋남 가젯: 양의 길이 J, 큰 M마다 UNSAT; 추측) + Lemma B(고른 분포 방문; 초등). 빈틈: 2옥타브 창이 위상 이음매를 넘으므로 이음매 위치를 매개변수로 둔 Lemma A가 필요(= AGY-4 정리 3 / Conjecture SB 문제). 생존 후보 없음. | CONJECTURE (틀) + 초등 보조정리 | lemma_drafts.md Addendum 7 | — |
| R57 | Zeckendorf 판정법 "n ∈ A ⟺ 표현이 짝수 개의 0으로 끝남"을 n ≤ 20000에서 확인(불일치 0). | FINITE (확인) | code/w_common.py | `python3 -c "from w_common import *"` (code/에서) |
| R58 | Σ(Π, M, c) 기초 데이터: Π ∈ {(3,4),(8,9),(11,12),(1,3,4)}, c ∈ {2.5,3,4}, M = 21~233: c=4는 전부 UNSAT, c=3은 M ≥ 34(Π=(11,12)는 ≥ 21), c=2.5는 M ≥ 89((8,9)·(1,3,4)는 ≥ 55). Π=(3,4): c=2.5 M=377 UNSAT(239초), c=3·4 M=377 UNSAT. 가장 작은 c = 2.5, M₀ = 89. | FINITE-UNSAT / SAT | REPORT.md §20.1; data/logs/w_base.jsonl; code/w_base.py | `python3 code/w_base.py 3,4 2.5 89,144,233` |
| R59 | 원소 수준 최소 코어(Π=(3,4), c=4, 삭제법): \|C_k\| = 24, 20, 42, 53, 46 (k=8..12, M=21..144), \|C_k\|/log₂M = 3.9~8.2, 상대 위치 1.03M~3.79M. | FINITE (기약 코어) | REPORT.md §20.2; data/logs/w_core_{8..12}.json; code/w_core.py | `python3 code/w_core.py 3,4 4 8,9,10,11,12` |
| R60 | 팽창 사상 후보 m₁=⌊xφ²⌋(=x+⌊xφ⌋), ⌊xφ⌋+⌊xφ²⌋, ⌊⌊xφ⌋φ⌋, 2x+⌊xφ⌋에 ±0..2를 더한 것: k=8,9,10에서 (i) m(C)⊆A, (ii) 창 안, (iii) Π∪m(C) UNSAT을 동시에 만족하는 것 0개((i)·(ii)만인 경우는 모두 (iii) 실패). AP 결함(k=9, m₁): 38개 중 0이 36, ±1이 1개씩. | FINITE | REPORT.md §20.3; data/logs/w_maps.json; code/w_maps.py | `python3 code/w_maps.py` |
| R61 | F₉ = 34 코어(원소 20개)의 정확 MUS = 3-AP 26개 + 앵커 3·4. 반박은 단위 전파만으로 완결(경우 나누기 없음): 앵커 다리 8개 + 유도 40걸음으로 67 ≺ 35 ≺ 61 ≺ 79 ≺ 67. 축은 87(= 2·45−3 = 2·61−35)이 앞으로 끌려나오는 사슬. | FINITE (사람이 읽는 증명) | REPORT.md §20.4; data/logs/w_chain_9.txt; code/w_chain.py | `python3 code/w_chain.py` |
| R18 | 다수팀도 창마다 Θ(M) 지불 | RETRACTED | REPORT.md §2.1 | `python3 code/majority.py 16 3 1 --asplit 4` |
| R19 | 블록 2 비둘기집(Adv_B(1)+D_B(2) > \|B∩B2\|)으로 5블록 충돌 폐쇄 | RETRACTED | REPORT.md §3.2 | — |
| R20 | COVER-2(다수 블록 전원 역할) | RETRACTED | REPORT.md §4.1 | — |
| R21 | Lemma MJ 초안 ν ≥ ⌊\|E_p\|/2⌋ | RETRACTED | REPORT.md §2.1 | `python3 code/lemma_mj.py` |
| R22 | DD-k만으로 섞인 역할이 닫힌다(색칠 전용 판정기의 충분성) | RETRACTED | REPORT.md §6.1 | `python3 code/stair.py 8 --save` |

**제외한 파일(중간 상태·손상):**
- `logs/patlib.json`, `logs/patlib_M8_run1.json` — 각 2,548,094 바이트, sha256 `cd94318d9becd54fd8d4fe0b44309be9ed8ba4e848149642ca320bdf53aa16ff` (패턴 CEGAR 중단 시 잘린 JSON, 동일 파일).
- `logs/ext5_done.txt` (441 B, sha256 `14c5e8366568580a09f08ab194ce9a5ec241392b9f7949b7e8307d0abbfd26fa`), `logs/ext5_timeout.txt` (117 B, sha256 `99a4773f7a7429c93068a646cd842793ebbef5c16384b2f153fce66306c5392b`) — 진행 상태 파일.
- `ref/` — 외부 저장소 읽기 전용 클론(erdos197-notes, Wkasel/erdos197). `__pycache__/`.
- `logs/theoremC_M64_p0.out` 등 M=64 실행: 메모리 부족으로 판정 없이 종료, 출력은 축 표뿐이라 제외(아래 §4).
- 5MB를 넘는 파일은 없음. 비밀정보(토큰·키) 검색 결과 없음.

## 3. 정의와 가정
- **블록**: B_i = (M·2^i, M·2^{i+1}], i = 0..L−1. 손 증명에서는 기준 희소 옥타브를 B_i = (N, 2N]로 둔다.
- **교대 소유(ABAB…)**: desig[i] = B_i의 소수팀. 4블록은 ABAB, 5블록은 ABABA. 각 팀은 한 옥타브 걸러 소수/다수.
- **간격 ≥ g**: 소수팀의 블록 내 연속 원소 차 ≥ g (기본 g = 3). 손 보조정리 LB는 g ≥ 6, GP(g)는 g ≥ 4.
- **밀도 공리(유한 프록시)**: 블록마다 소수 수 ≥ ⌈|B_i|/4⌉, ≤ ⌊|B_i|/2⌋, 다수팀 ≥ 1. Kasel의 창 diffuse 공리 (b)(모든 비율-2 창에서 각 팀 ≥ 1/4)의 **블록 단위 약화판**이며 동일하지 않다. `holes.py`에서는 구멍을 뺀 나머지 길이에 대해 ⌈(|B|−|hole|)/4⌉.
- **mod m 분할(ASPLIT/HSPLIT 프록시)**: |B| ≥ 4m인 블록에서 모든 잔여류 mod m 구간이 두 색을 모두 가짐. Kasel HSPLIT은 t ≥ 6(블록 ≥ 64)에서만 요구하므로 작은 블록에 거는 우리 조건이 더 강하다. mod 3은 ω에서 조건부(Q-ODD).
- **이음매·변위·advanced**: 이음매 i의 뒤집힌 쌍 (u∈B_i, w∈B_{i+1}, w ≺ u). u = 변위값(displaced), w = advanced.
- **단일 사용**: 같은 팀의 값이 이음매 i−1에서 advanced이면서 이음매 i에서 displaced일 수 없음 — Kasel L-DOUBLE-DUTY를 **금지 제약**으로 읽은 것. Kasel 원문은 가격 진술(double duty ⇒ 그 앵커에서 존재 규모 가격)이므로, 우리의 UNSAT은 "모든 모델에 double-duty 값 존재 ⇒ 존재 규모 가격"으로 번역된다.
- **WMD(존재형)**: 블록 i ≤ L−2의 모든 소수값이 블록 i+1의 같은 팀 값보다 뒤 — Lemma EP의 유한 완화판.
- **큰 창**: 희소 창 i 중 이른 반사점 쌍(z0,z0')이 모두 열거된 시점 q 이후에 B_i의 소수값이 열거되는 창(EP의 "pos(y) > q"). 수식으로는 i ≥ i0 where 모든 y ∈ T∩B_i에 대해 pos(y) > q가 되는 최소 i0(q 이전 값은 유한하므로 존재).
- **double duty (Kasel 정의)**: u ∈ O_m이 β_{m−1}의 뒤집힌 쌍 (u′,u)의 높은 원소(u′ ∈ O_{m−1}, u ≺ u′)이면서 β_m의 뒤집힌 쌍 (u,w)의 낮은 원소(w ∈ O_{m+1}, w ≺ u). 가격(notes/79 §1): Inv_T(2^{m−1}) = x_{m−1}(T)+x_m(T) ≥ |O_m∩T|+1. 우리의 "단일 사용" = double duty 금지.
- **Theorem C 색칠(이 방의 시험판)**: §13.1 그대로. 3번 방 NOTES §13.2의 가정(ε_t ∈ (0, 1/10], 각 홀짝 부류에서 Σε_t = ∞)에 맞추려고 ε_t = 1/10 상수를 썼다. 3번 방 실험의 ε_t = 6/t는 시험 높이에서 가정 밖이라 비교용으로만 돌렸다.
- **이 방의 이전 구멍 실험(R16)**: "한 블록의 소수에 강제로 비운 연속 구간"으로, Theorem C의 로그 호 구멍과 다르다.

- **GAP-AFFORD‴-SPLIT (Kasel notes/82 §5, notes/83 §0, notes/89 §5) — 5회차 정리**:
  - 축: (a) 전 블록 분할, floor f(t) = max(2, t−5). (b) 창 확산: 모든 (a, 2a], a ≥ 32에서 각 팀 ≥ 1/4. (c) 블록 소수 간격 ≥ 3. (d) t ≥ 6의 모든 블록에서 mod 4·mod 8 클래스 두 색. ω 법칙으로는 Cor. HSPLIT(notes/89 Cor. 3, 증명됨)이고, main chart_lemma Cor. 3에 의해 모든 m에 대해 ASPLIT가 무조건 성립. (e) 궤도 검열(깊이 2, 반사점 ≤ F, 대리 조건이며 필요조건 아님).
  - 이미 닫힌 경로와 실패 지점:
    - notes/82 (1) 아핀 이전: 수요 제약은 접두 고정(forced-first)을 주지 않는다(1a, DNP 부활). 고정 공격자는 확산형 클래스 구조에 정렬되지 않는다(1b).
    - (2) 자기유사 하강: 꽉 찬 클래스 구간이 필요하다. 확산형은 차트 면역이다(notes/83 §2 도달 한계).
    - (3) 밀도: 계단 발화 문턱 ρ* → 1(N5 반증). 팀 안의 AP는 장애물이 아니다. Varnavides형 계산은 수요만 준다.
    - (4) 회계: 4-adic 창마다 수요 ≤ 존재, 공급 = 3 × 존재. NG1~NG4.
    - notes/97 여섯 각도 전부 반증: MULTIPLICITY(첫 전제), TELESCOPE(앵커 서로소 ⇏ 합 초과), ORDER-DODGE(해석이 거꾸로), BUILD-YES(seam 항등식이 동어반복). 진단은 "모든 장부가 쌍 장부, 틈은 값 장부"이다.
    - 살아남은 단서: SC7(X = {10,14,15} 먼저 ⇒ V 7개 순서 불가, 순수 순서 사례 하나), X-CAP·X-DIFF(두 팀 공동, 값 단위), 완전 회피 밀도 ~ n^−0.304 → 0.
  - e187(F=12 약한 검열 거주자 탐색): C1(hor 4096, mods 4+8)이 7200초 TIMEOUT(data/e187_C1_local.out). notes/83 §0b는 "F=12 셀 TIMEOUT ×2, SPLIT-EMPTY(12)조차 없음"으로 기록했다. notes/50 조립 종료 시점에도 "STILL RUNNING… 미판정"이다. **끝나지 않았고 결과 없음.**

## 4. 철회·막다른 길
- 다수팀 Θ(M) 지불(R18): 패리티 탈출로 최소 변위 O(1)(M=16·24에서 정확히 2). 다시 시도 금지.
- B2 단독 비둘기집(R19): 단일 사용을 B2에만 건 SAT 해에서 합이 정확히 |B∩B2|. 다시 시도 금지.
- COVER-2(R20): 3블록 최대 idle 12/12(M=8), 10/23(M=16); 4블록 M=8에서 4/24.
- Lemma MJ 초안(R21): 무작위 반례 1개.
- DD-k만 보는 색칠 판정기(R22)·블록 3판 계단·AP-6 추가판: 전체 모델이 UNSAT인 M=8에서도 회피 색칠 존재 → 느슨함.
- 무효 기록: 첫 maxidle 버전(ITotalizer를 하한으로 잘못 사용) 결과 무효, 해당 행 삭제·기록. 전 블록 단일 사용 M=8 L=5의 idle 판정은 기저 모델이 UNSAT이라 공허.
- 막다른 길(계산): M=12 이상 5블록 자유 색칠 eager는 7GB에서 메모리 초과, lazy는 5000초 내 미판정. 패턴 일반화 CEGAR는 M=8에서 1700개 이상 패턴으로 발산.
- 막다른 길(계산): Theorem C 4블록 판정 M=64는 8GB 메모리 부족으로 종료.
- 막다른 길(논리): "큰 창마다 double duty 1개(또는 몇 개)"를 뒤집힘 수로 세어 GAP-AFFORD′와 모순을 내는 길. 가격이 선형(|O_m∩T|+1)인데 가능한 쌍 수는 제곱이고, NG4에 따라 수요 하한만으로는 닫히지 않는다. 다시 시도하려면 공급 상한이 먼저 있어야 한다.
- 막다른 길(계산): Theorem C M=16 앵커 2(윗블록 128값 포함) 최솟값은 RC2 2400초, totalizer 이분 탐색 45분 넘게 미판정.
- 막다른 길(방법): 앞 블록의 최적 순서를 얼려 다음 블록을 붙이는 증분 판정은 ROT4 대조에서도 실패하므로 구별력이 없다. 반복 금지.
- 정정: rot8irr는 t=14에서 예외 1개짜리 클래스 구간이 생기는 결함이 있어 ω-족으로는 rot8b로 교체(R44).
- 정정(버그): `r5_mus.build`가 끝점 0인 AP를 빠뜨렸다(차트 반사점 0일 때만 영향, 5회차 결과 무관). 정정 전 차트 결과는 data/logs/chart_wh_BUGGY_d_lt_b.jsonl로 격리.
- 축 밖으로 판정: rotlin/rotlog(4회차 R38)는 축 (b)를 매 옥타브 위반하므로 최전선 근거로 쓰지 않는다.
- 내려놓음(PM 4회차 지시): GAP-AFFORD′_F 목표와 3회차 제안 1~3(R18 재현, F의 장부, R32 성장). 3번 방 R28이 det34 족을 무조건 처리.
- 막다른 길(중복): GAP-AFFORD″-ALT의 격자 항목은 Kasel ALT-DEAD와 main chart_lemma Cor. 3이 이미 끝냈다. 이번 분류(R36)는 재증명이다.
- 정정(외부 자료): PM 지시문의 "W₀*(2N+7)이 N ≤ 96에서 성립"은 3번 방 d6ff8fe와 충돌한다(N ≡ 1 mod 8 등에서 SAT). 이 방은 2N+8 형태(Lopez Theorem I)만 썼다.
- 내려놓음: 일반 축의 '공급 쪽 고리'(R30). GAP-AFFORD′와 같은 종류이고 일반 축에서는 R17이 있어야 쓸 수 있다.
- 정정: 이전 STATUS의 "단일 사용 = 금지 제약"은 모델 정의로는 맞지만, ω에서 저절로 성립하는 가정이 아니다(R28: double duty는 상례).

## 5. 지금 실행 중인 작업
- 보류(PM 9회차): 크로네커 위상 어긋남(R54), 이음매 Lemma A(R56), D=16 삼중쌍.
- Σ((3,4), 610, c) c = 2.5·3 판정이 커밋 시점에 진행 중이었다(결과는 다음 커밋에).
없음. M=16 앵커 2 측정은 중단했다(§4). TC-L5 일반화와 덧셈적 가격은 PM 지시로 보류.

## 6. 다음 태스크 제안 (우선순위순, 최대 3개)
1. **Horn형 반박의 일반화**
   - 목표: R61의 40걸음 사슬이 순전파만으로 닫힌다. 모든 k에서 순전파(경우 나누기 없음)만으로 Σ((3,4), F_k, 4)가 닫히는지 먼저 확인한다.
   - 닫힌다면 강제 관계 "x ≺ y" 집합을 Zeckendorf 좌표로 기술해 귀납 가설로 삼는다. 팽창 사상 대신 강제 관계 집합의 자기유사성을 찾는 것이다.
   - 중단 기준: 순전파만으로 닫히지 않는 k가 나오면 그 k의 최소 분기 수를 기록한다.
2. **결함 ±1 AP의 처리**: m₁에서 어긋나는 두 AP를 다른 코어(삭제 순서를 바꾼 코어)로 피할 수 있는지, 즉 결함 0 AP만 쓰는 코어가 존재하는지 확인한다.
3. **c 경계**: c ∈ (2.5, 3) 사이에서 M₀(c)가 어떻게 바뀌는지.

## 7. 다른 방과의 접점
- 받아야 할 것:
  - 3번 방: Theorem D의 덮개 조건 수식(R17 일반화에 필요). Theorem C 생성 논리는 room3-cover 브랜치에서 읽어 받았다.
  - DOUBLING-BRIDGE 방: 가젯 6,408개의 정의(다리의 블록 배치, 반사점 위치)와 데이터.
- 줄 수 있는 것:
  - 2번 방에: 재현 대상 R52~R55(명령은 표에 있음). R47 경계 보완은 반영했다.
  - AGY-4에: 위상 어긋남 L_c(M=128) ∈ (0.40, 0.45]와 δ≈1/2 SAT 띠(R54). 정리 3의 크로네커 판 자료.
  - 1번 방에: R46(W-H 후보 진술, ThFG 형태와 팬 오프셋 명시) — 매개변수 증명기 입력.
  - 2번 방에: 재검사용 명령은 README의 "재현" 절(R39~R47)에 있다. rot8irr 대신 rot8b를 쓰는 것이 ω-족으로 맞다(R44).
  - 3번 방에: R41(rot8irr를 죽이는 것은 구멍 뚫린 W₀, 반사점 3~7개, 증명서 크기 선형) — 3번 방 R21(구멍 있는 W₀, CONJECTURE)의 새 사례와 다반사점 판.
  - 3번 방에: R35(W₀ 경계가 앵커 위치에 따라 T−2N=8에서 정확히 바뀜), R36(같은 잔여류 교대 격자도 Lemma OCT로 죽음), R38(4분 칸 준격자 시험 자료).
  - 3번 방에: R33(얼린 순서 연장과 인접 초기 구간 비용은 ROT4와 구별되지 않음) — R18의 구별력이 "창보다 훨씬 아래의 Π"에서 온다는 대조 자료.
  - 3번 방에: Theorem TC-L5(R24) — R19(회전 구멍 색칠 사멸)의 "모든 높이" 부분을 L-DOUBLE-DUTY 가격 형태로 증명. 3번 방 R18의 창별 모순과 달리 높이와 무관한 상수 크기 증명서. 절제 결과(R27): 우리 모델의 추가 재료는 단일 사용.
  - Lemma EP: 큰 창마다 WMD 강제(고정된 이른 반사점 쌍의 2배 다리) — 다른 방의 궤도·다리 논증에 그대로 쓸 수 있는 ω 사실.
  - Lemma P5·Q4·AP-6·DD-k: 짧은 순환/double-duty 패턴과 증명.
  - 5블록 core K2, 증명서 분류(다리 33~63%, 조밀 옥타브 내부 AP 7~30%).
  - P5/P6 회피 색칠(data/witness/p5avoid_*.json): 단일 패턴 존재 논증의 반례.

## 8. PM 질문 답변
**[9회차] Q11. 팽창 사상을 찾았나?**
- **못 찾았다.** ⌊xφ²⌋(= x + ⌊xφ⌋), ⌊xφ⌋+⌊xφ²⌋, ⌊⌊xφ⌋φ⌋, 2x+⌊xφ⌋에 상수 −2..+2를 더한 후보 중, k = 8, 9, 10에서 (i) A 안, (ii) 창 안, (iii) Π ∪ m(C) UNSAT을 동시에 만족하는 것이 없다. (i)·(ii)가 맞는 경우(예: k=10의 ⌊xφ²⌋±1)도 전부 SAT였다.
- 원인으로 보이는 것: ⌊xφ²⌋는 3-AP를 거의 보존하지만(k=9 코어 안 3-AP 38개 중 36개 결함 0), ±1 어긋나는 2개가 반박에 필요한 관계를 끊는다.
- 코어 구조에서 본 규칙성:
  - (1) 코어는 항상 창 바닥(1.03M)부터 꼭대기 근처(3.3~3.8M)까지 걸치고, 크기는 log₂M의 4~8배다(Theorem 4의 로그 하한과 같은 규모, 단조는 아님).
  - (2) **F₉ 코어의 반박은 경우 나누기 없는 단위 전파 40걸음**이다. 앵커 다리 8개(2x−3 ≺ x, 2x−4 ≺ x)가 큰 값들을 앞으로 끌어내고, 87(두 다리가 겹치는 점)이 중심축이 되어 67 ≺ 35 ≺ 61 ≺ 79 ≺ 67 순환을 만든다.
  - (3) 쓰인 공차에 피보나치 수 21, 55와 그 근처 값(5, 8, 26, 31, 32, 37, 42, 52, 57, 63)이 섞여 있다.
- 다음 설계 제안: 사상으로 코어를 옮기는 대신, 순전파로 강제되는 "x ≺ y" 관계 집합을 Zeckendorf 좌표로 기술하고 그 집합의 자기유사성을 귀납에 쓰는 쪽이다(§6-1).

**[8회차 답변 — 유지]**
**[8회차] 과제 답**
- 0(선행): AGY-4 STATUS·K3 보고서·감사 §1·KNOWN_RESULTS §F를 읽었다. 7회차 미커밋분은 로컬에만 있어 이번 커밋에 포함해 보존했다. agy-afford-general 결과를 먼저 재현했다(R52, 감사 통과분 B1·B3와 미감사분 K3-Rat5·1b 일부).
- 2(A: 이음매 뚫기):
  - 고정 위상에서는 비공선 3-반사점이 L = 0.20까지 모든 위상을 결국 잠근다. 임계 L_c가 없다(R53).
  - 위상 어긋남에서는 L_c(M=128) ∈ (0.40, 0.45]이고, 그 아래 δ≈1/2 띠가 M과 함께 좁아진다(R54).
  - 회전 위상이 UNSAT 배치를 무한히 자주 만드는지는 Lemma A(이음매 판)가 열쇠다(R56).
- 3(B: sturm34): sturm34 = α = L ≈ 0.296 크로네커 호 + 옥타브 교대로 정리했다. 위 틀에 합쳤다(Addendum 7).
- 중단 기준: 발동하지 않았다(생존 후보 없음).
- 4(보류): X-CAP, 논문·Lean 초안은 하지 않았다.

**[7회차 과제 답 (미커밋분)]**
- 0: rot8b는 모서리 안이다. W-H와 §6은 같은 계열, 다른 체제다(R48).
- 1: θ 클래스 0에는 W-H형 창이 없어 중단했다. 목표값은 R49에 있다.
- 2: N=768 7/7, N=1024 2/2 UNSAT으로 매개변수를 유지했다(R51).

**[6회차 답변 — 유지]**
**[6회차] 과제별 상태**
- 0(h=12): 도구의 인공물로 판정(R43). 같은 종류 창의 SAT 전환이 아니므로 STATUS 맨 위에는 올리지 않았다. 표는 REPORT §17.0에 있다.
- 1(W-H 지형): R45, R46.
  - 구멍 하나 대 여러 칸: rot8irr 실제 배치 이전 23/24 일치, 2구멍 규칙 동일.
  - |R|=2 대 ≥ 3: N=256에서 차이 없음.
  - 2N 대 2N+8: Lopez 경계 이동식 T ≥ 2N − z + c로 정리됨.
  - 후보 진술은 Addendum 6 §3.3에 팬 오프셋까지 적었다.
- 2(rot8irr 모든 높이): rot8irr 결함을 발견해 rot8b로 교체했고, W-H 조건부 정리를 세웠다(R44, R47). 황금비 위상은 필요 없었다(R26형 재귀 대신 블록마다 깨끗한 클래스 ≥ 2 + 비둘기집).
- 3(X-CAP): 보류.
- 4(재현성): README에 "재현" 절을 추가했다. 저장소 사본에서 R39~R47의 대표 명령을 실행해 확인했다(의존성: python3, python-sat).

**[5회차 답변 — 유지]**
**[5회차] Q9. 순수 순서 논증(3-AP 금지 + 고정 Π 먼저)이 GAP-AFFORD‴-SPLIT 족을 죽일 가능성**
- 현재 판단: **가능성은 있으나 증명 경로는 아직 없다. 일반 잔여를 죽일 확신은 낮음~중간.**
- 근거(긍정):
  - 축 (a)~(d)를 만족하고 차트(Lemma OCT, Cor. 3)가 닿지 않는 비주기 족 rot8irr에서, Π 먼저 정확 SAT가 h=9~11에 모순을 낸다(R40).
  - 같은 창에서 ROT4는 72/72 통과한다. 도구는 적어도 이 두 족을 구별한다.
  - 메커니즘이 해석 가능하다(R41). SPLIT 축의 다수팀은 간격 ≥ 3 때문에 모든 블록에서 ≥ 2/3 밀도이고, ASPLIT 아래에서도 어떤 잔여류 구간은 소수가 평균 이하로 찬다. 그 구간이 차트에서 구멍 뚫린 dyadic 블록이 되어, Π의 같은 클래스 원소가 반사점이 된다. ROT4는 팀 밀도 1/2이라 이 구조가 없다.
- 근거(부정):
  - 증명서가 블록 전체에 걸치고 차트 길이에 비례해 커진다(R41). 유계 패턴이 없으므로, 모든 높이로 가려면 Lopez Theorem I의 구멍 있는 판(Conjecture W-H)이 필요하다. 그것은 3번 방 R21과 같은 급의 미해결 정리다.
  - 같은 족 안에서도 다수팀 창 여럿이 SAT다. 구멍 위치에 따라 피할 수 있으므로, YES 쪽 색칠은 소수 칸 배치로 모든 높이의 모순 창을 피하려 할 수 있다. 그 가능성을 배제하는 논증은 없다.
  - 유한 높이(h ≤ 11, 창 ≤ 300값) 자료일 뿐이다.
- Kasel이 막혔다고 기록한 경로와의 정확한 차이:
  - notes/82 (1a): 막힌 이유는 "수요(이음매 뒤집힘)가 접두 고정을 주지 않음"이었다. 이 도구는 접두 고정을 수요에서 끌어내지 않는다. 고정된 유한 Π가 결국 모든 큰 값보다 앞선다는 것은 ω-순서의 정의(선행자 유한)에서 공짜로 나온다. 대가로 앞에 오는 것은 작은 Π뿐이고, 창 내부의 순서는 전혀 고정되지 않는다.
  - notes/82 (1b): 막힌 이유는 "고정 공격자가 확산형 클래스 구조에 정렬되지 않음"이었다. 이 도구는 정렬을 요구하지 않는다. Π 전체를 공격자로 두고, 창 내부는 정확 SAT가 모든 배치를 본다. 다만 결과적으로 쓰인 공격자는 같은 잔여류 원소들(R41)이라, 클래스 구조가 다시 나타난다. 차이는 "꽉 찬" 구간이 아니라 구멍 뚫린 구간에서도 작동한다는 점이다.
  - notes/82 (3) 밀도, (4) 회계, notes/97의 네 경로(MULTIPLICITY, TELESCOPE, ORDER-DODGE, BUILD-YES): 모두 장부(쌍 또는 값 개수 세기) 논증이다. 이 도구는 개수를 세지 않는다. notes/97 §3이 진단한 "쌍 장부 대 값 장부" 화폐 불일치 바깥에 있고, notes/97 §3이 2.4~3.4배 가치를 잰 전이성을 정확 SAT로 전부 쓴다.
  - notes/97 §2(a) SC7: 바로 이 종류(Π 먼저, 순수 순서)의 유한 사례 하나였다. Kasel은 "높이로 색인된 족으로 확장되는지에 달림"이라고 적었다. R40·R41은 그런 족의 첫 후보지만, 증명서 크기가 높이에 따라 커져 SC7 같은 고정 크기 사례는 아니다.
  - notes/81 §1("다수팀은 자기 구멍 뚫린 계단으로 못 죽임, 소수 차트가 유일한 경로"): 그 측정은 C3-core 계단(공격자 15·16 두 개)이었다. 우리 MUS는 같은 클래스 반사점 3~7개와 블록 전체 창을 쓴다. 공격자 수와 창 크기가 다르므로 모순은 아니지만, 다수팀을 겨냥한다는 점에서 Kasel의 지형도와 반대 방향이라 외부 검토가 필요하다.

**[5회차] 과제별 상태**
- 0(선행 확인): §3에 정리했다(축, 닫힌 경로와 실패 지점, e187 = TIMEOUT 미결).
- 1(메커니즘 추출): R39~R42. 정확 MUS만 사용했고 전파 엔진은 쓰지 않았다. rotlin/rotlog는 축 밖으로 판정하고 rot8irr로 교체했다.
- 2(ROT4 대조): R40. 고정 법 창 72개 전부 SAT. SAT 판정은 최대 약 10초, MUS 추출은 최대 68초, 팀별 ≤ 300값.
- 3(e187 재현): 하지 않음(PM 판단). 결과만 §3에 기록했다.

**[4회차 답변 — 유지]**
**[4회차] Q8. 1·2번 결과로 GAP-AFFORD″-ALT 세 항목 중 무엇이 정리되고 무엇이 남는가**
- 먼저 사실 확인: GAP-AFFORD″-ALT는 Kasel notes/50(CHART KILL)·notes/82에서 이미 **RETIRED**이고, 잔여는 GAP-AFFORD‴-SPLIT으로 바뀌었다. 프로젝트 main `chart_lemma.md` Cor. 3(2026-11-28)은 Kasel이 남긴 관문 두 개(N3-GROW, Q-ODD)도 없앴다. 그래서 아래 (1)·(2)의 상당 부분은 이 방의 새 결과가 아니라, W₀ = Lopez Theorem I이라는 다른 외부 정리로 같은 결론을 재확인한 것이다.
- (1) **미루는 교대 격자: 정리됨(무조건).**
  - Theorem LAT4(R36): 블록별 mod 4 격자는 소유 수열이 무엇이든 무효다. 의존은 Lopez Theorem I(Lean)과 3번 방 R29·R30이다. 1번 방 R1은 필요 없다.
  - PM의 예상 생존 패턴(같은 잔여류 매 블록 교대)도 Lemma OCT로 죽는다. 앵커 a ≥ 29를 앞선 X 옥타브에서 고르면 되고, 정확 확인 결과 전환점이 T−2N=8이다(R35).
  - 결론 자체는 Kasel ALT-DEAD, main Cor. 3과 같다.
- (2) **구멍 뚫린 준격자: 대부분 정리됨.**
  - 구간당 예외가 유계(온클래스든 오프클래스든)면 무효다(main Cor. 3, R37).
  - 구멍이 무계라도 한 팀의 구간이 깨끗하게 남으면(소수 구간만 뚫리거나 다수 구간만 뚫리는 Theorem C형 포함) 무효다.
  - 남는 것은 두 팀의 모든 클래스 구간이 모든 법에서 짧게 쪼개진 경우인데, 간격 ≥3 소수에서는 이미 2-adic 분할(비격자)이므로 (3)으로 넘어간다.
  - det34(법 7) 회전 구멍 족은 3번 방 R28이 λ=0을 감싸지 않는 구멍까지 무조건 처리했다.
- (3) **비격자 간격 ≥3 소수: 남음(= GAP-AFFORD‴-SPLIT).**
  - 이 방의 기여는 유한 자료뿐이다. 차트가 걸리지 않는 4분 칸 준격자(rotlin/rotlog)는 R18 방식 창에서 h=9~11에 UNSAT이 나왔고, ROT4는 전부 통과했다(R38).
  - "예" 쪽 후보는 찾지 못했다. Kasel S5-ALT 교대 증인은 이미 비격자이고 차트 창이 없다.
- 1번 방 R1이나 W₀*(2N+7)에 조건부인 항목은 없다. W₀*(2N+7)은 3번 방 d6ff8fe에서 거짓으로 확인되어 쓰지 않았다.

**[4회차] 과제별 상태**
- 0(2번 방 검토 반영): TC-L5 상수, EP 괄호, L-DOUBLE-DUTY 외부 의존 명시를 모두 고쳤다(lemma_drafts.md, R24 진술).
- 1(격자 잔여 분류): R34~R37, Addendum 5. 증인 구조 점검은 R38과 REPORT §15.3.
- 2(반례 탐색): R38. h = 9~12, 판정당 최대 43초, 팀별 ≤ 300값. 모든 높이를 통과한 후보가 없어 STATUS 맨 위 기록 없음.

**[3회차 답변 — 유지]**
**[3회차] Q6. '공급 쪽 고리'는 GAP-AFFORD′와 동치인가, 엄밀히 약한가?**
- Kasel 원문(그대로):
  - notes/50 §2d: "no valid pair of teams can fund one displaced value per octave forever in donation currency (single-use colored values)".
  - notes/50 원장: "for every valid Case-2 pair, the donation supply (single-use colored values, P3-accounted) cannot fund the T-TEL″ mint system (≥ 1 displaced value per 2 octaves) forever".
  - notes/79 머리말은 "(…, disjoint, forever)"를 덧붙인다.
  - notes/62 §5: "an upper bound on the OVERPAYMENT capacity of Θ(M)-dense teams in the donation currency".
- GAP-AFFORD′의 위상: 수요 정리 T-TEL″(GAP-N6a 조건부)와 합치면 "유효 쌍이 없다"와 같다. 즉 NO 답 그 자체다(notes/50 §5 조립 정리의 가정 (iv)).
- 판정:
  - **Theorem C 족에서는 동치다.** S_F ⇒ (TC-L5 + L-DOUBLE-DUTY) ⇒ F에 유효 쌍 없음 ⇒ S_F(공허).
  - **일반 축에서는 형식상 약하다.** GAP-AFFORD′ ⇒ S는 공허하게 성립하지만, 역은 일반 축의 double duty 강제(R17, 미해결)가 있어야 한다. 빠진 것은 정확히 R17이다.
  - 답이 NO라면 모든 진술이 참이 되므로, "엄밀히 약함"은 현재 알려진 함의 관계의 비대칭이라는 뜻으로만 말할 수 있다.
  - 또 S는 뒤집힘 화폐의 지불 상한으로, notes/50 §2d가 "inversion-currency closure impossible (X-INTERLEAVE)"로 막은 종류다. 따라서 일반 진술은 내려놓았다.
- 새 목표: **GAP-AFFORD′_F = Theorem C 색칠(det34, ε_t ≤ 1/10)은 유효 쌍이 아니다**(3번 방 R19). 쓸 구조는 mod 7 주기(블록 상태가 t mod 14로 반복), 회전 구멍, TC-L5가 주는 "모든 큰 소수 앵커에서 존재 규모 지불"이다.

**[3회차] Q7. Theorem C 색칠은 "아니오"(죽음)와 "예"(permutable) 중 어느 쪽으로 기우는가**
- 기울기: **"아니오" 쪽. 확신은 낮음~중간**(대략 2:1 정도의 주관적 기울기이며, 증명 근거는 없음).
- "아니오" 쪽 근거:
  - (1) 3번 방 R18: 창 높이 2^9~2^16에서 "Π가 창보다 앞"이 모순이다. 같은 도구에서 ROT4·S5 대조는 통과하므로 구별력 있는 증거다. 다만 모든 높이에 대한 증명은 없다.
  - (2) 이 방 R31: 두 팀 모두 모든 앵커에서 존재 규모의 3~22배를 지불해야 한다. ROT4의 A 팀은 앵커별로 존재 미만이 가능해서, 이 점에서는 구별된다.
  - (3) R32: 이웃 앵커의 최솟값을 동시에 달성할 수 없다. 높이에 따라 차이가 누적되는지는 미측정이다.
  - (4) TC-L5: 모든 큰 소수 앵커에서 double duty가 있다.
  - 단 (2)~(4)는 NG4에 따라 수요 하한일 뿐 모순이 아니다.
- "예" 쪽 근거:
  - (1) 유한 창은 늘 순서가 있고, 팀 최솟값 e는 L ≤ 6에서 늘 맨 앞에 올 수 있다(선행자 0, 유계).
  - (2) Prop P: 다리 닫힘만으로는 죽지 않는다(3번 방 증명).
  - (3) 이 방의 성장 측정(R33)에서 TC가 ROT4보다 나쁘다는 신호가 없다.
  - (4) 지불 크기는 가능한 쌍 수(제곱)보다 훨씬 작다.
- 이 방의 측정 자체는 중립이다. 증분 연장 실패는 ROT4에서도 일어나고, 인접 초기 구간 비용의 성장도 ROT4와 같다. 그래서 기울기는 대부분 3번 방 R18에 기대고 있다.
- 다음 측정(§6-1, R18형을 정확 모델로)이 이 기울기를 바꿀 수 있는 가장 직접적인 시험이다.

**[3회차] 과제별 상태**
- 1(순환 점검): R30, Addendum 4. 일반 S는 내려놓고 목표를 GAP-AFFORD′_F로 좁힘.
- 2(공급 측정): R31·R32. M=8 완료, M=16은 앵커 1만 완료(앵커 2는 시간 초과). M ≥ 32는 하지 않음.
- 3(반대 방향): R33. 블록당 최대 151초로 중단 기준 안에서 L=6까지 완료.
- 4(보류): TC-L5 일반화와 덧셈적 가격은 하지 않음.

**[2회차 답변 — 유지]**
**[2회차 핵심] L-DOUBLE-DUTY의 원문과 가격, 그리고 "큰 창마다 double duty 1개"가 GAP-AFFORD′와 모순인가**
- 원문 위치: Kasel `notes/79-afford-tournament.md` §1 "S1 RECURSION — Lemma L-DOUBLE-DUTY [PROVED, machine-exact ×2]"(사전 등록 §0 S1). 세 번째 규모(M=24) 재검증은 `notes/80-final-adjudication.md` §1, 원장 등재는 `notes/50-assembly.md`.
- 정확한 진술: u ∈ O_m이 β_{m−1}의 뒤집힌 쌍 (u′,u)의 높은 원소(u′ ∈ O_{m−1}, pos(u) < pos(u′))이면서 β_m의 뒤집힌 쌍 (u,w)의 낮은 원소(w ∈ O_{m+1}, pos(w) < pos(u))이면 **Inv_T(2^{m−1}) = x_{m−1}(T) + x_m(T) ≥ |O_m∩T| + 1**. 날카로움은 M=8(5에서 SAT)과 M=16(9에서 SAT)에서 확인됐다.
- **double duty 하나의 비용**: 앵커 2^{m−1}(이음매 β_{m−1}, β_m)에서 |O_m∩T|+1개의 뒤집힌 쌍. 금지가 아니라 가격이다. Kasel의 독해는 "존재 미만 지불(Inv ≤ |O_m∩T|)이면 이웃 경계의 민트 값이 서로 다르다".
- **판정: 아니다.** "큰 창마다 double duty 최소 1개"만으로는 GAP-AFFORD′와 모순이 나지 않는다.
  - 그것이 주는 것은 Inv_T(2^{m−1}) ≥ |O_m∩T|+1이라는 앵커별 수요 하한이다. NG4(notes/62 §4): 예산 하한만으로는 닫을 수 없고, 쌍은 어디서나 과지불해서 피한다.
  - 크기 비교: 가격은 선형(≈ 소수 밀도 × 2^m)이고, 그 앵커에서 가능한 쌍 수는 |O_{m−1}∩T||O_m∩T| + |O_m∩T||O_{m+1}∩T|로 제곱이다. Kasel의 C0 증인은 약 640쌍 중 528쌍을 지불하므로 존재 규모 지불은 실제로 일어난다.
  - 몇 개·어떤 규모가 필요한가: 뒤집힘 화폐로는 **창마다 몇 개라도 부족**하다. 같은 옥타브의 double duty k개는 원문 증명으로는 여전히 |O_m∩T|+1만 준다. 덧셈적 가격이 있다 해도 상한이 2|O_m∩T|라 제곱 상한에 못 미친다. 측정해 보면 double duty는 이미 창마다 Θ(M)개다(R28: M=16에서 가운데 값의 약 절반).
  - 모순에 필요한 것은 **공급 쪽 상한**이다. 예: 한 팀이 무한히 많은 자기 소수 앵커에서 Inv_T(2^{m−1}) ≤ |O_m∩T|를 지불한다. 이것이 있으면 R24(Theorem C 족)나 R17(일반 축)과 즉시 모순이지만, 이 진술은 GAP-AFFORD′의 한 형태다.
- **4번 방 결과 전체의 가치**:
  - R10·R25(유한 UNSAT)와 R24(ω 정리)는 "그 창(그 앵커)에서 존재 규모 지불이 강제된다"는 수요 쪽 결과로 읽어야 한다. 기존 3블록 하한 v*(N)보다 훨씬 강한 하한이고, 회전 구멍(궤도 면역) 색칠에도 걸린다.
  - 그러나 단일 사용을 금지로 둔 모델의 UNSAT을 GAP-AFFORD′의 증거로 쓸 수는 없다. 공급 상한이 없으면 GAP-AFFORD′를 닫지 않는다. 다음 일(§6-1)은 바로 그 공급 고리다.

**[2회차] Q5. EP의 이른 쌍은 3번 방 R18 다리 씨앗과 같은 메커니즘인가 / 실제 모순을 만드는 추가 재료는 무엇인가**
- 같은 메커니즘이다: 둘 다 "놓인 반사점 z ≺ x ⇒ 2x − z ≺ x"(L-STEP, lem:orbit, 2배 다리)다. 차이는 다음과 같다.
  - EP는 차이 < g인 두 점 {z0, z0'}만 쓰고, 상대팀 간격 ≥ g 덕분에 큰 창의 모든 소수값에 다리가 반드시 걸린다. 색칠과 무관한 최소 씨앗이다.
  - R18의 Π(= X∩[1,64] 등)는 색칠에 따라 걸리는 모든 다리를 쓰고, 추가로 "Π 전체가 창보다 앞"이라는 위치 전제를 둔다.
  - z0, z0' ≤ max Π이면 EP의 씨앗은 R18 씨앗의 부분집합이다. Prop P에 따라 EP의 닫힘만으로는 Theorem C 색칠이 죽지 않는다.
- 추가 재료는 **단일 사용**이다(이 방 모델 기준). Theorem C 색칠(ε = 1/10)에서:
  - WMD(= EP의 유한판, Prop P의 닫힘 부류)만 → 30/30 SAT.
  - 단일 사용만 → 31/31 UNSAT(R27).
  - 단일 사용은 "변위된 y는 아래 블록 어떤 같은 팀 값보다도 먼저 오지 않는다"는 닫힘 밖의 부등식이다. TC-L5에서도 EP는 변위만 주고, 모순은 단일 사용이 준 "아래 블록 전부가 y보다 앞"과 AP 5개에서 나온다.
  - 3번 방 R18의 추가 재료는 "Π가 창보다 앞" + AP 가운데 규칙 전파로, 우리와 다른 재료다.
  - 단일 사용은 Kasel 원문에서 가격이므로, 이 재료가 실제로 주는 결론은 "존재 규모 지불이 강제된다"까지다(위 핵심 질문).

**[2회차] 과제별 상태**
- 1(Theorem C 교차 시험): §13.1~13.4, R25~R27. ε = 1/10 고정, φ 10개, M=8·16·32. 반례 후보 없음.
- 2(L-DOUBLE-DUTY): 위 핵심 질문.
- 3(존재 보조정리): Theorem C 족에서 증명(R24, 증명서 크기 AP ≤ 7·점 ≤ 10, t ≥ max(10, t_EP)). 일반 축은 CONJECTURE(R17), 크기 목표는 상수 S.
- 4(보류): DRUP 인증·구멍 위치 전수 탐색은 하지 않음.
- 5(경로): `code/` 전 스크립트의 `/root/gapafford_cex` 하드코딩을 스크립트 위치 기준(`_ROOT`, `_DATA = ../data`)으로 바꿈. 다른 작업 디렉터리에서 `ordchk.py`로 R15 증명서(M=16, 7 AP)를 재현해 확인.

**[1회차 답변 — 유지]**
**Q1. Lemma EP·P5의 정확한 진술과 등급, M=8·12 4블록 UNSAT의 인증 여부**
- Lemma EP: 표 R7의 진술 그대로. 등급 PROVED-HUMAN(자체 검토만).
- Lemma P5: 표 R8의 진술 그대로(조건 y2 < y1+2d 포함). 등급 PROVED-HUMAN(자체 검토만).
- M=8·12 4블록 UNSAT(R10): pysat의 CaDiCaL 1.9.5로 판정했고 **증명 로그(DRUP/DRAT)를 남기지 않았다.** 따라서 **FINITE-UNSAT**이며 CERTIFIED가 아니다. 판정은 eager 전이성 인코딩이라 지연 추가 절의 문제는 없다. 고정 색칠 최소 AP 증명서(R11)는 사람이 손으로 따라갈 수 있는 크기(5~6 AP)로 검증했다.

**Q2. 존재 보조정리의 현재 진술(lemma_drafts.md 그대로)**
> 4. **OPEN — existence lemma:** HSPLIT (mod 4) + gap ≥ 3 + the density axioms force a P5 (or other short cycle) configuration in every large window. Naive union bounds fail for gap 3 (four dense points, each blocked with density up to 1/3); finite evidence: every mod-4-split colouring at M = 8 and M = 12 (four blocks) contains a short cycle certificate.

lemma_drafts.md는 "density axioms"와 "large window"를 수식으로 적지 않았다. 이 방에서 실제로 쓴 정의는 §3과 같다:
- 밀도 공리: 블록마다 ⌈|B_i|/4⌉ ≤ |소수 ∩ B_i| ≤ ⌊|B_i|/2⌋ (구멍 실험에서는 ⌈(|B_i| − |hole|)/4⌉ ≤ |소수 ∩ B_i|). 블록 단위 프록시이며 Kasel 창 공리 (b)와 같지 않다.
- 큰 창: i ≥ i0, 단 i0는 모든 y ∈ T∩B_i가 pos(y) > q = max(pos z0, pos z0')를 만족하는 최소 지수.
- 또 Addendum 2에서 "P5(또는 P6) 단독" 형태는 거짓으로 확인했으므로, 현재 진술은 "어떤 짧은 순환/double-duty 배치"이고 그 '짧음'의 한계도 정해지지 않았다.

**Q3. 3번 방 Theorem D의 여집합(빈틈 질량 합 발산)과 같은 조건인가**
같지 않다. 이 방의 밀도 공리는 **블록마다 양의 하한(1/4)** 을 요구하는 국소 조건이고, Theorem D의 여집합(빈틈 질량 합이 수렴)은 구멍들이 **점근적으로 무시할 만해진다**는 전역 조건이다. 둘을 잇는 고리는 추측 단계다: 빈틈 질량 합이 수렴하면 큰 창에서 각 블록의 거의 전부가 구멍 밖이 되어 "구멍 밖 길이에 대한 하한 ⌈(|B|−|hole|)/4⌉"이 사실상 블록 하한으로 돌아온다고 기대하지만, (i) 3번 방의 수식을 확인하지 못했고, (ii) 우리의 존재 판정은 상수 1/4에서만 시험했으며 더 작은 상수에서는 미검증이다. 따라서 "같은 조건"이라고 말할 수 없고, 정확한 대조는 §7의 정의를 받은 뒤에 가능하다.

**Q4. 존재 보조정리가 거짓일 가능성을 검토했는가**
했다.
- 단일 패턴 형태는 거짓: P5와 P6의 모든 사본을 금지해도 축을 만족하는 색칠이 M=8~32에서 존재(R15, mod 3+4를 더해도 존재). 소수팀이 격자형 등차열로 정렬해 피한다.
- 그러나 그 색칠들은 모두 WMD+단일 사용 순서 판정에서 다른 짧은 증명서(4~16 AP)로 죽었다. 구멍을 넣은 96개 표본(R16)도 전부 죽었다.
- 패턴 일반화 CEGAR는 수렴하지 않았고(작은 패턴을 금지할수록 증명서가 30~50 AP로 커짐), 완전한 반례(순서 판정까지 통과하는 색칠)는 하나도 찾지 못했다.
- 전수 판정은 M ≤ 12의 4블록뿐이고 M ≥ 16은 표본 판정이다. 따라서 "짧은 순환이 항상 존재한다"는 형태의 반례 가능성은 배제되지 않았다.
