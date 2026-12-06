# LIT_BEATTY — Wythoff·Beatty·크로네커 문턱 분할은 #197 맥락에서 이미 다뤄졌는가 (감사 방, R21)

## 결론: **Theorem W는 이미 알려져 있습니다 (Lean 검증 주장 포함). Theorem B(무리수 Beatty 분할 전체)도 마찬가지입니다.**

- **출처:** Alex Lopez 외, 공개 저장소 **Alex-lop/erdos-197-kronecker**(커밋 d63a6cf 2026-11-11, 20f920d 2026-11-16).
  - **Theorem K, d = 1** (`Erdos197Kron.main_result`, 상위집합판 `Erdos197Kron.kron_sub`): α가 무리수이고 β는 실수, 0 ≤ a < b ≤ 1이면 A = {n : frac(nα + β) ∈ (a, b)}를 **포함하는 어떤 집합도** permutable이 아닙니다.
  - README 기준 Lean 상태: `lake build` 통과, `#print axioms`는 propext·Classical.choice·Quot.sound뿐입니다. AI 감사 1회(2026-11-11)를 거쳤고 사람 심사는 없습니다. 2번 방은 빌드하지 못했습니다(§4: 이 작업 공간에는 Lean 도구가 없고, Mathlib 캐시 호스트가 프록시에서 막힘).
  - 같은 내용이 Lopez 초안 erdos-195-197(9faf749) README §5.5와 `erdos-195-197.tex` §"Rotation sets and random sets"에도 있습니다. 거기서는 일반 d(여러 주파수, 토러스의 열린 창)판을 "손 증명, AI 심판 3회, Lean 아님"으로 표기합니다.
- **Wythoff로의 환원(2번 방 확인).** m ≥ 1에 대해 m ∈ A = {⌊nφ⌋} ⟺ frac((m+1)/φ) < 1/φ ⟺ frac(m·(1/φ) + 1/φ) ∈ (0, 1/φ)입니다(값이 0이 되는 일은 무리수라 없음). 2번 방이 m < 10⁶에서 수치로 대조해 불일치 0을 확인했습니다. 따라서 **α = 1/φ, β = 1/φ, (a, b) = (0, 1/φ)인 Theorem K가 곧 Theorem W**입니다. B = {⌊nφ²⌋}도 (a, b) = (1/φ, 1)로 같은 정리에 들어갑니다.
- **무리수 Beatty 일반(Theorem B).** 1/a + 1/b = 1이고 a가 무리수(1 < a < 2)이면 {⌊na⌋} = {m ≥ 1 : frac(m/a + 1/a) ∈ (0, 1/a)}이므로 역시 Theorem K, d = 1입니다. 저장소에는 Beatty "홀짝" 따름정리(`beatty_parity`)도 Lean으로 있습니다. **유리수 a는 주기 집합이라 Corollary 3으로 이미 죽습니다.**
- **증명(5줄, 2번 방이 손으로 점검해 OK).** 두 앵커 f₁, f₂ ∈ A를 θ(f₁) < θ(f₂)이고 [θ(f₁), θ(f₂)] ⊂ (a, b)가 되게 고릅니다. u ↦ 2u − f_i는 θ(2u − f) = 2θ(u) − θ(f)를 지키므로, 둘 중 알맞은 앵커를 고르면 θ가 [x₁, x₂] 안에 머뭅니다. 그러면 A 안에 무한 배가 사슬 u₀ < u₁ < …가 생깁니다. 이것을 **Kasel 궤도 보조정리**(arXiv:2609.02939 Lemma 4: 고정 유한 F에서 u_{k+1} = 2u_k − f_k인 무한 증가열은 없다)에 넣으면, ω-열거에서 위치가 무한히 내려가야 하므로 모순입니다.
- **중요한 함의(PM·다른 방에 전할 것).**
  1. **다른 방의 Theorem W/B 작업은 중단해야 합니다.** 창 (M, cM]의 고정 Π SAT/UNSAT(Q2 틀)는 이 정리에 필요하지 않습니다. 무한 사슬 논증이 훨씬 짧고 이미 Lean으로 있습니다.
  2. 2번 방 R20 감사의 "B1 정리 1: S(α)의 공선 2-앵커 **창** Σ는 SAT"(도구 한계)와 모순되지 않습니다. Theorem K는 유한 창이 아니라 **무한 사슬**로 죽입니다. 정리 1·K3 같은 "창 도구는 무력" 진술은 "집합이 살아 있다"는 증거가 전혀 아님을 다시 확인해 줍니다.
  3. PM §H의 창 실험(Wythoff A가 (3,4)로 UNSAT 등)은 맞지만(REPRO_WYTHOFF), 새 결과가 아니라 Theorem K의 유한 그림자입니다.

## 출처별 표

| # | 출처 | 정확한 진술(요지) | Theorem W와의 관계 |
|---|---|---|---|
| 1 | **Lopez, erdos-197-kronecker (Lean, d63a6cf/20f920d)** | Theorem K, d = 1: 무리수 회전 부호화 {n : frac(nα+β) ∈ (a,b)}의 모든 상위집합은 permutable 아님. 따름정리: 무리수 α의 Beatty 홀짝 집합 {n : ⌊nα+β⌋ ≡ r (mod 2)}도 permutable 아님 | **더 강함**(W와 B를 특수 경우로 포함; Lean 주장, AI 감사 1회, 사람 심사 없음) |
| 2 | Lopez 초안 erdos-195-197 (9faf749) README §5.5, tex §Rotation sets | Theorem K 일반 d(손 증명, AI 심판 3회) + Theorem RS(무작위 집합은 거의 확실히 permutable 아님) | 더 강함(손 증명 부분은 감사 안 됨) |
| 3 | Kasel, *Structural rigidity…* arXiv:2609.02939 / Wkasel/erdos197 a62a8395 notes 전체 | Beatty·Wythoff·Sturmian·Kronecker 언급 **없음**(grep: "rotation"은 mod 4 위상 회전의 뜻으로만 등장). Lemma 4(궤도 장애) = Theorem K 증명의 마지막 단계 | 관련(도구 제공), W 자체는 없음 |
| 4 | main `case2_frontier.md` | 172행 "doubling is rotation by α"(로그 주기 색칠의 휴리스틱)뿐 | 무관 |
| 5 | Peng, hexagon:2612.00104 / Galuisss/erdos-197-lean 001fbfe | grep(beatty/wythoff/golden/sturm/kronecker/rotation/irrational) 일치 0. 구성·밀도 정리(§G) | 무관 |
| 6 | Geneson, arXiv:2608.12604 | 밀도 상한 α_ℕ(3) ≥ 2/3 등(구성 논문) | 무관 |
| 7 | Yu, Zenodo 10.5281/zenodo.24718808 | 차수 ≥ 2, 무리수 최고차 계수 P와 열린 호 I: {n : P(n) mod 1 ∈ I}의 큰 n을 모두 포함하는 집합의 열거는 증가 3-AP를 가짐(유한 재색칠 포함). **d = 1 제외** | 관련(d = 1이 정확히 Theorem K; Yu는 d ≥ 2 보완). AUDIT_YU 참조 |
| 8 | erdosproblems.com/197 | 상태 OPEN, "세 집합이면 가능" 비고뿐, 댓글에 부분 해 주장 없음 | 무관 |
| 9 | 웹 검색 "Erdős Graham permutation Beatty", "monotone arithmetic progression Wythoff", "3-AP-free permutation Sturmian" | 위 1·2와 DEGS·Sharma·Adenwalla·Ho(2602.13617, 2609.12780) 계열만 나옴. Beatty/Wythoff를 다루는 다른 논문은 찾지 못함 | — |

## 남은 것(정직한 한계)

- Lean 빌드를 2번 방이 직접 돌리지 못했습니다(도구·네트워크). 빌드 재현은 Lean 환경이 있는 방에 맡겨야 합니다.
- Theorem K 증명은 손으로 점검했습니다(OK). Lean 파일 본문(`Erdos197Kron/Basic.lean` 320줄)은 정리 목록과 진술만 대조했고 줄 단위 감사는 하지 않았습니다.
