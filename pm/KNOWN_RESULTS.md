# 알려진 결과 색인 (PM, 2026-11-30, 16:30 보강)

새 작업이나 지시 전에 이 표와 먼저 대조한다. 각 줄은 PM이 원문을 직접 읽었거나(✔), 2번 방이 원문과 대조해 확인한 것(②)이다. 확인하지 않은 항목은 넣지 않는다.

## A. Kasel 캠페인의 현재 열린 노드 (Wkasel/erdos197 STATUS.md 머리말, notes/88 item 9) ✔
- 열린 정리: **GAP-AFFORD′**(잔여 GAP-AFFORD‴-SPLIT), **GAP-N6a 하위 묶음**, GAP-N3-GROW(N3-b), ALT-DEAD의 SPLIT 모서리 적용 가정, Q-ODD 관문.
- 우리 main chart_lemma.md가 N3-GROW와 Q-ODD 관문을 제거한다고 주장한다(아래 C). 이 주장은 자체 검토 + PM의 줄 단위 점검(2026-11-30)만 거쳤다.
- GAP-N6a 묶음의 중심은 **GAP-RES**(notes/77 §7, notes/84): 이중 팬 이론 F(N, A)(창 [1, N], 공격자 0 ≤ q < p ≤ A, 팬 단위 (2a+r) ≺ a)의 SAT 생존 쌍을 창 길이에 균일하게 분류. ODD-KILL(홀수 간격 쌍 전부 사멸)은 그 핵심이고, H-LAT은 반분 3단으로 생존 간격 ≡ 0 mod 8. 함께 다니는 항목: FG-scaled-zone, FG-deep taxonomy, DICH-ALPHA, ThW1′-ROBUST/-TOL, DICH-F2/CASC, LLOP-α/β, PARM, ASM′ (notes/50 행 357). ✔

## A′. 중요: SPLIT은 일반 GAP-AFFORD′의 '모서리'일 뿐이다 ✔ (2번 방 R19 E19, PM 원문 확인)
- notes/50 §6의 GAP-AFFORD′ 진술은 "**모든** 유효 Case 2 쌍". "residue = ‴-SPLIT"은 모서리 위 잔여다.
- 모서리 축 (c)는 notes/83이 "notes/46 §5 axis (iii) verbatim"으로 가져온 것인데, notes/46 §5는 휴리스틱 "Dodger shape (the YES-material)"이다("No coloring with properties (i)+(ii) simultaneously is known to exist"). 축 (b)의 '≥ 1/4'도 같은 출처다.
- 증명된 필요조건은 이것뿐이다: 어떤 팀도 비 2 창 (a, 2a]를 유계 예외로 무한히 자주 갖지 않음(chart lemma의 창 형태, main chart_lemma Remark).
- 그러므로 ‴-SPLIT을 닫아도 조립은 완성되지 않는다. 모서리 밖 후보(예: Lopez A3 8칸 로그 주기 색칠, θ 클래스 0)도 남는다. "Case 2 후보"라고 쓸 때는 **모서리 안/밖**을 함께 적을 것.
- Lopez θ: 클래스 1은 Lopez hole theorem(사람 증명, Lean 아님, 감사 안 됨)으로 사망, **클래스 0은 SAT 증거만 있음**(main case2_frontier §3~5). θ 클래스 0을 엄밀히 죽이는 건 Lopez가 명시한 생존 후보를 지우는 일이다.

## B. GAP-AFFORD‴-SPLIT(모서리)의 축 (notes/83 §0) ✔
(a) 전 블록 분할, floor f(t) = max(2, t−5); (b) 창 확산: 비 2 창 (a, 2a]마다 각 팀 ≥ 1/4 (a ≥ 32); (c) 블록별 소수 간격 ≥ 3; (d) HSPLIT 호환: 모든 블록 t ≥ 6에서 mod 4와 mod 8의 모든 잔여류가 두 색; (e) 궤도 검열(대리 조건).
- **교대 소유는 축이 아니다.** 블록 교대를 가정하는 결과(3번 방 ALT-ORBIT, Theorem C/D)는 SPLIT의 부분 경우에만 적용된다.
- Kasel이 막혔다고 기록한 경로: notes/82 (1)~(4), notes/97의 네 경로(MULTIPLICITY, TELESCOPE, ORDER-DODGE, BUILD-YES). 살아남은 단서: X-CAP (notes/97 §4).

## C. 이미 증명된 도구 (이걸로 죽는 족을 "새 결과"로 세지 말 것)
- **C3 핵심 정리** (Kasel thm:c3core, 원 논문, Geneson 외부 검토): M ≡ 0 mod 8, M ≥ 16이면 (M, 2M]의 AP-free 순서는 t₅ ≺ b₅, t₃ ≺ b₆, t₁₀ ≺ b₃를 동시에 만족하지 않는다. ✔ (chart_lemma.md 인용문)
- **Chart lemma** (main chart_lemma.md Lemma 1): T permutable, c+15q, c+16q ∈ T이면 {c + qv : M′ < v ≤ 2M′} ⊆ T인 M′ ≡ 0 mod 8은 유한개. ✔ (PM 줄 단위 점검)
- **Theorem 2** (main): C-청정 dyadic 블록이 무한히 많으면 permutable 아님 → Case 1 닫힘(C3 핵심 정리만 사용). ✔
- **Corollary 3** (main, 모든 법): 유효 분할에서 모든 q, r에 대해 두 팀 모두 B(m)의 잔여류 r mod q 단면과 C개 넘게 만난다(충분히 큰 m). ✔
  - 따름: **주기 기반 + 교대 소유 색칠은 구멍과 무관하게 죽는다.** 다수 블록에서 다수팀이 상대 소수가 쓰지 않는 잔여류를 통째로 갖기 때문(예: det34 = q 7, 2번 방 R17). ②
- **Kasel Corollary HSPLIT** (notes/89 Cor. 3): 모든 k, c에 대해 (c + 2^kℤ) ∩ B(t)는 유한개 t를 빼고 두 색. 2^k-주기 소수는 무효. ✔
- **Kasel ALT-DEAD / AFFORD-CORNER** (notes/50): mod 4 블록 격자에서 L-NOTAIL(permutable 팀은 무한 AP를 포함하지 않음)이 잔여류 소유 교대를 강제. 격자 모서리 전체가 죽음, GAP-AFFORD″-ALT는 폐기. ✔
- **Lopez et al. Theorem I** (Lean, Erdos197Interval.gadget): [M, 2M+6]의 여덟 앵커 제약 = 반사점 {0,1}을 먼저 둔 창 (N, 2N+8] (M = N+1)에 AP-free 순서 없음(N ≥ 7). (N, 2N+7]은 N = 7, 15, 23과 N ≡ 1 mod 8 대부분에서 SAT. ② (2번 방 R17, Lean 원문 글자 대조)
- **Lopez Corollary I = chart lemma의 q = 1 형태**. ②
- **Prop W** (main ladder_prover.md): [M, 2M+5]는 M ≢ 2 mod 8에서 불가능(8, 16, 24 제외). ✔ (README)
- **DEGS 1977**: ℕ은 단조 3-AP 없이 순열화할 수 없다(ℕ이 permutable 아님). ✔
- **Geneson 2026** (arXiv 2608.12604): α_N(3) ≥ 2/3, α_Z(3) ≥ 2/3 (permutable 집합의 상밀도 상한 sup). 이전 결과 β_Z(3) ≥ 3/10. → 밀도만으로는 팀을 죽일 수 없다. ✔
- **Kasel L-DOUBLE-DUTY** (notes/79 §1): double duty는 금지가 아니라 가격(Inv ≥ |O_m∩T|+1). 수요 하한만으로는 모순 없음(NG4). (4번 방 원문 인용, PM 미확인)

## C′. 우리 main에 이미 있는 Case 2 최전선 작업 (2026-11-28, 자체 검토) ✔ — **방들이 다시 하지 말 것**
- **case2_frontier.md §1 Theorem 4** (증명): 반사점 {0,1}에서 거리 ≥ M인 가젯은 ≥ 약 0.77·log₂M개 점이 필요. 유계 크기 가젯 족은 없다 → 정확 MUS가 높이와 함께 커지는 건 예상된 일.
- **§2 Observation 5 (∀-쌍 판정법)**: 열거의 첫 두 원소 f < g가 나머지 전체의 반사점. 모든 쌍 f < g에서 차트 집합 C(f, g)가 가젯을 포함하면 K는 permutable 아님. 최소 가젯 {2,3,4,6}. (고정 Π 방식보다 강한 틀)
- **§3~5 8칸 로그 주기 색칠** (Lopez 등 Addendum 3의 "예" 생존 후보): 일반 고정 앵커 가젯이 시험한 모든 색칠의 두 클래스를 죽이는 SAT 증거(θ 클래스 0 포함). 증명 아님. 큰 s 꼭대기 영역에는 **매개변수 구간 사슬 가젯**이 필요.
- **§6 구간 사슬 가젯 추측**: 반사점 0, 1과 구간 I_j = [α_j s, β_j s] (j = 1,2,3), 2I₁∩I₂와 2I₂∩I₃의 길이 ≥ γs이면 큰 s에서 UNSAT. (4번 방 Conjecture W-H와 같은 계열)
- **§7 배가 탑 법칙** (경험): T(A, ℓ, d)는 ℓ/A ≳ 2^{1−d}이면 가젯. 휴리스틱으로 로그 밀도 1/2에서 임계. **Conjecture T**.
- **ladder_prover.md Theorem T3** (증명기, 자체 검토): 모든 A ≥ 8, ℓ ≥ A/4 + 3에서 T(A, ℓ, 3) = [A, A+ℓ] ∪ [2A−1, 2A+2ℓ] ∪ [4A−3, 4A+4ℓ] (반사점 0, 1)은 불가능. **Proposition W**: [M, 2M+5]는 M ≢ 2 mod 8에서 불가능(8, 16, 24 제외).
- **§8**: 다섯 UNSAT 사례를 DRUP 인증(θ 클래스 0 한 쌍 포함).
- **Lopez Gadget P / Corollary P, Gadget F** (2번 방 SCOPE_COR3 인용: Lean, P는 "not audited", F는 독립 감사 없음; main chart_lemma §2c도 언급). 출처는 Lopez 초안 erdos-195-197로 보이며, **PM은 Alex-lop/erdos-197-interval-gadget(abd9764)에서 찾지 못했다 → 출처 확인 필요.** 진술(차트형): P = 고정 앵커 + {c, c+1} ∪ [2c−1, 3c+20], F = 앵커 1, 2 + [c, c+3] ∪ [⌊3c/2⌋−13, 2c+20]. **2번 방 R19 확인: 출처는 Lopez 저장소 커밋 9faf749의 README뿐이고 Lean 코드는 비공개 → '출처 미확인 전제'로 취급. ROT4의 Corollary P 사망도 같은 등급.**

## D. 우리 쪽 확인된 결과 (2번 방 검토 통과, 정정 반영)
- 3번 방: ALT-ORBIT, 궤도 구속, Theorem D, Theorem C(상수 ε ≤ 1/10에서 궤도 없음; 밀도 1/4은 ε ≤ 0.093), CASE34-SWITCH. **Theorem C 색칠 중 주기 기반은 Corollary 3으로 죽는다** → 궤도 방법의 한계를 보이는 진술로만 의미가 있다. 비주기 기반에서는 Corollary 3 밖.
- 4번 방: Lemma L5, Lemma EP(g ≥ 3), TC-L5(det34 족 = Corollary 3로 이미 죽은 족에 대한 수요 진술).
- 1번 방: ODD-KILL g = 1 선분 CERTIFIED(L ≥ 101,310, 0.32 ≤ q/L < 0.47). D 전체는 증명기, 표본 인증.

## E. 시험 족을 만들 때의 관문
새 시험 색칠은 (1) SPLIT 축 (a)~(d)를 만족하고 (2) Corollary 3·Lemma OCT 밖(모든 고정 q에서 클래스 단면이 큰 블록마다 비유계로 쪼개짐)이어야 최전선 정보가 된다. 2번 방 review/SCOPE_COR3.md가 판정표(T1 Cor. 3, T2 Gadget P, T3 Gadget F). 여기에 main의 Theorem T3 탑, Prop W, 구간 사슬도 대조할 것. 현재 판정(2번 방 R19): T4(Theorem T3 탑, 깊이 4~7)·T5(Prop W)까지 넣어도 새 사살 없음. ROT4는 Corollary P(출처 미확인 전제)로 사망, rot8irr는 t=14 결함으로 rot8b로 교체됨(4번 방 R44), sturm34·rand34는 T1~T5 모두 밖. 모두 모서리 안 후보다.
