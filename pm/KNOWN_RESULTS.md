# 알려진 결과 색인 (PM, 2026-12-06 갱신 — Peng·Yu, Wythoff 목표)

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
- Lopez θ: **클래스 1 사망은 AGY-2가 감사·인증**(agy-lopez-audit 16e48c0·a68b6f9: Component A 산술 보정, hole_gadget_5H를 모든 H ≥ 1에서 기호 코어 RUP(H ≥ 65) + 유한 H ≤ 64 RUP로 CERTIFIED). **클래스 0은 여전히 열림**: SAT 증거만 있고, AGY-2 R3(8b5c52a)이 기약 MUS가 I₄ 연속 정수의 80~95%를 써서 유한 기울기 기호 사다리로는 원리적으로 못 닫는다고 확인.

## F. 2026-11-30 오후 ~ 12-01 AGY 기간 결과 — 감사 상태별 (PM 정리)
AGY(Gemini)가 2·3·4번 역할을 맡은 동안의 결과다. AGY는 스스로 'PROVED-HUMAN'을 붙이므로, **다른 방이 감사한 것만 확정으로 본다.**

**감사 통과 (확정으로 사용 가능)**
- 4번 방 R44: rot8b는 모든 법 q에서 Cor. 3 밖 (AGY-2 R2: OK, 일반화 증명 가능).
- AGY-4 B1 "정리 1(공선 감김수 핵)": 반사점 ≤ 2개가 공선이면 크로네커 반원 S(α) = {x : {xα} < 1/2}는 무조건 SAT → 2-앵커 고정 차트 도구는 S(α)에 원리적으로 무력 (AGY-2 R3: OK). B3 유한 전이 RUP (OK).
- 3번 방 R39 (MP ⇒ W_dom UNSAT ⇒ rand34 사멸의 조건부 함의), R40 (컷 금지 패턴 ABBA·7점, 그리고 **순수 밀도만으로는 MP가 거짓**: P₅ = {x ≢ 4 mod 5} 밀도 0.8도 유효 순서) (AGY-2 R3: OK).

**감사에서 수정 필요로 판정 (고치기 전에는 쓰지 말 것)**
- **1번 방 R11·R13**: exactcover.py가 증명기(fanprove3.py)의 광선 반올림 eff(z) = round(2·200·z)/400을 적용하지 않음(PM이 코드로 확인). R13(b) "짝수 STALL은 N > 42,000에서 닫힘"은 **오류**(반례 N = 48,000, q = 24,001); R11은 y = 0.0100 이음매 핀치; R13(a)는 g = 17 누락. **ODD-KILL T∖COR 덮개 주장은 수정 전까지 보류.** g = 1 선분 CERTIFIED(896건)는 별개로 유지.
- 4번 방 R47 (W-H ⇒ rot8b 무효): 결론·핵심 논증 건전, 경계 서술 2건 보완(r ∈ {1,2,3} 차트 상이 [N, 2N−1], N′ = 2^{h−2}−1, h ≥ 10).
- 3번 방 R36 (M_m 상수 오프셋으로 25~39개 점 오분류 → 2줄 수정식), R41 (O_{t+2} 상단 침범 O(1) 절단 필요).

**아직 아무도 감사하지 않음 (AGY 자체 판정)**
- 3번 방 R42 (Z_m 비순환 컷 분류), R43 (AB^{m−1}A 2진 샌드위치: SAT ⟺ m = 2^k), R44 (3-블록 샌드위치 이분법), R45 (L ≤ 160 Ferrers 스케일링).
- AGY-4 C1~C6: Conjecture K3 검증, K3-Rat5, 정리 2(유계 섬유 2D 기호 장벽), 정리 3(영결함 위상 이동), 따름정리 1b(호 폭 1/2 임계).

**열린 핵심 가설 (현재 최전선)**
- **MP(p, δ)** (3번 방): 조밀 무작위 집합의 모든 3-AP-free 순서가 거시적으로 홀짝 분리. 순수 밀도로는 거짓(R40)이라 의사무작위성이 필요.
- **Conjecture K3** (AGY-4): 무리수 α의 S(α)에서 비공선 3-반사점이면 큰 M에서 (M, 4M] UNSAT. 유리수에서는 거짓일 수 있음(K3-Rat5).
- **Conjecture W-H** (4번 방): rot8b용 구멍 있는 Lopez Theorem I.
- θ 클래스 0 (모서리 밖, Lopez 생존 후보).
- **PM 관찰**: 이 넷은 각각 다른 색칠 족(무작위 / 준주기 / 칸 준격자 / 로그 주기)의 사멸이다. 족별로 죽이는 것만으로는 일반 GAP-AFFORD′가 닫히지 않는다. 다음 단계의 목표는 '구조 대 무작위' 이분법처럼 족들을 묶는 일반 진술이어야 한다.

## G. 외부 신규 결과 (2026-12-01) ✔ PM 원문 확인
- **Peng, hexagon:2612.00104v1** (본문 AI 생성, "Human understanding: no parts"; **Lean 4: Galuisss/erdos-197-lean 001fbfe**, 진술 파일 Statements.lean과 감사 FinalAudit.lean 확인, sorry·추가 공리 없음, PM 빌드 미실행). permutable = 유한 위치 ω-순서 + 단조 3-AP 금지(표준).
  - `construction`: ℕ = R ⊔ B ⊔ E, 셋 다 permutable, R(X), B(X) = X/2 + O(X/log X), E(X) = O(X/log X), R·B는 홀수 법 잔여류 균등(OddResidueEstimate).
  - `window_density_gap`: λ > 2이면 모든 permutable S가 [N, λN]에서 ≥ δ_λN개를 빠뜨림(큰 N). δ₃ = 1/33, δ₄ = 3/43. → 유효 2분할의 두 팀 모두 모든 [N, 3N]에서 ≥ N/33 (축 (b)의 증명된 약한 판).
  - `doubling_sharpness`: 임의의 h → ∞에 대해, [N, 2N]에서 h(N)개 미만을 무한히 자주 빠뜨리는 permutable S 존재 → **앵커 없는 비 2 사멸 도구는 불가능.** W-H의 구멍 여유 δ > 0은 본질적.
  - `density_bounds`: 2/3 ≤ α ≤ 39/41, 1/2 ≤ β ≤ 17/18. α + β ≥ 7/6 → 밀도 논증만으로는 #197 '아니오' 불가.
- **Yu, Zenodo 10.5281/zenodo.24718808** (AI 파이프라인, Lean 없음, 사람 심사 없음 → **가설 등급**): 차수 ≥ 2, 최고차 계수 무리수인 다항식 P에 대해 {n : P(n) mod 1 ∈ I}를 포함하는 모든 집합은 증가 3-AP를 갖는 열거만 가능 → 그런 문턱 분할은 유한 재색칠 후에도 해 아님. **d = 1(회전·Beatty)은 다루지 않음.**

## H. PM 확인 (2026-12-06, pm/scripts/)
- **Wythoff 아래 집합 A = {⌊nφ⌋}** (크로네커 호 L = 1/φ ≈ 0.618): 반사점 (1,3,4), (1,3,6), (1,3,8)로 M = 16~64 모두 UNSAT. **연속 앵커 두 개 (3,4)만으로도 M ≥ 32 UNSAT, (1,4)도 M ≥ 32.** 위 집합 B = {⌊nφ²⌋} (L ≈ 0.382)는 앵커 두 개로는 SAT, 비공선 세 개 (2,5,7)로 UNSAT. 대조군: 반사점 없음 → 모두 SAT. (wythoff.py)
- **"여집합에 연속한 두 정수가 없으면 permutable 아님"은 거짓(유한 증거)**: 무작위 고립 구멍 12/12는 앵커 (a,a+1)로 비 ≥ 2.5 창에서 UNSAT(비 2에서는 SAT)이지만, **모든 고립 배치를 한꺼번에 보는 SAT에서는 탈출 배치가 존재**(앵커 한 쌍: forall_iso.py; 초기 구간 [1,K] 전체를 앵커로 써도 K = 12, 16, c = 2.5, 3에서 탈출: forall_iso2.py). 탈출 배치는 초기 구간 = 한 홀짝, 창 = 홀짝 혼합의 거시 홀짝 구조.
- 무리수 Beatty 분할 {⌊na⌋} ⊔ {⌊nb⌋} (1/a + 1/b = 1, 1 < a < 2 < b)에서 위 집합은 간격 ≥ 2라 아래 집합의 여집합은 고립 → 아래 집합(L = 1/a > 1/2)만 죽이면 분할 전체가 해가 아니다. 목표 **Theorem W(Wythoff) → Theorem B(Beatty)**.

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
