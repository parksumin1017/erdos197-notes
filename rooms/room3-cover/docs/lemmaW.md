# Lemma W and the reduction R23 — self-contained write-up (room 3, Round 12)

Status in one line: **Round 14: the hole-free W₀ on windows (N, 2N+8] is Lopez et al.'s Lean-verified Theorem I (§11), so hole-free
Lemma W₀ is PROVED; Lemma W with a hole is still open (strong finite evidence).** Earlier status: **Lemma W is open (strong finite evidence, no proof). The reduction "Lemma W₀ ⇒ the
det34-based Theorem C colourings are not 3-AP-permutable" (R23) is proved here in full. Round 13: W₀ is the
double-fan instance ThFG(N−1, N; T−N) (§8), and with hole-avoiding windows the rotating-hole family reduces to
room 1's ODD-KILL theorem R1 (R26, §9).** This file is meant to be
checked without any other file of the project. Section 5 lists the reproduction commands.

---

## 1. Setting

* An *order* of a set S ⊆ ℤ is a linear order ≺ on S. A *monotone 3-AP* is a 3-term arithmetic progression
  a < b < c (b − a = c − b) with a ≺ b ≺ c or c ≺ b ≺ a. In other words, the middle term lies between the other two.
* A set S is *permutable* if it has an order of type ω (every element has finitely many predecessors) without
  monotone 3-APs.
* λ(n) := log₂ n mod 1 is the *log-position* of n. A *log-arc* of width w is H = [α, α + w) mod 1.

**Three rules.** Let P and V be finite sets of integers, and let ≺ be an order of P ∪ V with no monotone 3-AP in which
every element of P precedes every element of V. Then:

* **(SEED)** For z ∈ P and x, y ∈ V with y = 2x − z, y ≠ x: y ≺ x.
  *Proof:* (z, x, y) is a 3-AP with middle x. Since z ≺ x, the order x ≺ y would give z ≺ x ≺ y, which is monotone.
* **(AP)** For a 3-AP (e, m, f) inside V with middle m: e ≺ m ⇒ f ≺ m, and m ≺ e ⇒ m ≺ f.
  *Proof:* m must come first or last among the three terms.
* **(TR)** ≺ is transitive.

If repeated use of these rules derives both a ≺ b and b ≺ a, then no such order exists. We call this a *certificate*.
Nothing else is assumed: no counting, no ledger, no "single use".

## 2. Statements

**Lemma W (general form, conjectured).** Let p ≠ q be integers, N > max(p, q), and T ≥ 4N − c for a fixed c.
Let V = (N, T] ∩ ℤ minus {n ≤ 2N : λ(n) ∈ H}, where H is a log-arc of width ≤ 1/5. Then there is no order of
{p, q} ∪ V without monotone 3-APs in which p and q precede all of V, for all N ≥ N₀(p, q, c).

**Lemma W₀ (the only case R23 needs).** p = 0, q = 1, V = (N, 4N − 10] minus {n ≤ 2N + 6 : λ(n) ∈ H}, H a log-arc
of width ≤ 1/8: no order of {0, 1} ∪ V with 0, 1 first and no monotone 3-AP, for all N ≥ N₀.  (The "+6" absorbs
the translation in R23 Step 3; it lets the hole poke at most 6 values into the upper half.)

By translation n ↦ n − p (3-APs are translation-invariant), Lemma W for a pair {p, p+1} is Lemma W₀ with N
replaced by N − p and c replaced by c − 3p. So **every odd-difference-1 pair reduces to W₀**.

Equivalent form of W₀ without holes (§6.1): (N, 4N − 10] has no 3-AP-free order in which every u > 2N comes
before ⌈u/2⌉.

## 3. Finite evidence (all instances contradict)

| Family | Instances | Result |
|---|---|---|
| W₀ exactly: (N, 4N−10], {0,1}, hole width 1/8 in n ≤ 2N + 6 at 40 starts; N = 2^h·u, h = 6–11, u ∈ {1, 1.23, 1.5, 1.77} | 960 | 960 certificates. 280 of them (N ≤ 200) re-derived by the independent checker `lemmaW_check.py` |
| Six pairs {0,1}, {0,2}, {0,3}, {3,4}, {1,2}, {0,4}; hole width 0.1 at 20 starts; N = 2^h·u, h = 6–11, 4 values of u; T = 4N | 2,880 | all |
| Same with T = 4N − c, c = 1–4 (4 pairs, h = 6–10) | 3,200 | all |
| Holes up to 0.3 (lower or upper half, or two holes of 0.2), N = 256 and 1024 | 20/20 per setting | all |
| Pairs with differences 1–128, sizes up to 300, N = 1024, hole 0.1 | 13 pairs × 20 | all |

Negative controls:
* A single reflector ({0} or {1}) never gives a contradiction.
* Factor-2 windows (N, 2N] never do.
* Without the condition "P first", every finite instance has an order (CP-SAT, room-3 audit e42).

Critical window: for the *propagation engine* (sound but incomplete) the least T with a certificate satisfies
T/N → 3.069. **This is not the true threshold (Round 13 correction):** exact SAT (§8) gives UNSAT already at
T = 2N + 7 for N = 8–28 (N = 32: T = 69). So W₀ holds with an even wider margin than the engine shows.

## 4. R23: Lemma W₀ ⇒ non-permutability of the det34 colourings (complete proof)

**The colourings.** Dyadic blocks O_t = (2^t, 2^{t+1}]. Values 1–8: odd → team A, even → team B.

For t ≥ 3:
* The *minority owner* of O_t is A if t is odd and B if t is even.
* The det34 *base minority* of O_t is {x ∈ O_t : x ≡ t or t+3 (mod 7)} (gaps 3, 4, 3, 4, …, density 2/7).
* The minority team owns the base minority minus a *hole*: the values x with λ(x) ∈ H_t, for one log-arc H_t of
  width ε_t ≤ 1/10 and arbitrary position, for t ≥ 6.
* Every other value of O_t belongs to the other team.

This family contains every Theorem C colouring on the det34 base (any ε rule, any phases). The theorem below needs
neither Σε_t = ∞ nor any regularity of ε_t.

**Theorem (conditional on Lemma W₀).** In every such colouring, neither team is permutable.

*Proof.* Fix a team X.

**Step 1 (a class that stays in X for two octaves).** Let O_t be an X-minority block, t ≥ 6, and let r ≡ t or t+3
(mod 7).
* Class r in O_{t+1}: the minority of O_{t+1} belongs to the other team and consists of the residues t+1 and t+4.
  Since r ∉ {t+1, t+4} (mod 7), every x ∈ O_{t+1} with x ≡ r is in X. The other team's hole only moves that team's
  minority values to X, so it cannot remove such x.
* Class r in O_t: every x ≡ r in O_t is in X unless λ(x) ∈ H_t.

Hence S := {x ∈ (2^t, 2^{t+2}] : x ≡ r (mod 7)} minus {x ∈ O_t : λ(x) ∈ H_t} is a subset of X.

**Step 2 (scaling).** Write x = 7n + r.
* In-class 3-APs correspond exactly to 3-APs in n.
* A seed y = 2x − z with z ≡ r (mod 7) becomes n_y = 2n_x − z′, where z′ = (z − r)/7.
* The hole: λ(7n + r) = λ(n) + log₂7 + θ, with 0 ≤ θ ≤ r/(7n ln 2) = O(2^{−t}). So in n-coordinates the removed set lies
  in {n : λ(n) ∈ H′}, where H′ is an arc of width ε_t + O(2^{−t}) ≤ 1/8 for t large.
* The removed values satisfy x ≤ 2^{t+1}, so n ≤ (2^{t+1} − r)/7 ≤ 2N, where N := ⌈(2^t − r)/7⌉.
* The class covers n ∈ (N − 1, (2^{t+2} − r)/7], and (2^{t+2} − r)/7 ≥ 4N − 4.

So the scaled set contains the W-type set (N, 4N − 4] minus {n ≤ 2N : λ(n) ∈ H′}.

**Step 3 (reflectors).** Let P_X := X ∩ [1, 64]. For each phase τ = t mod 14 we need two elements z₁, z₂ ∈ P_X with
z₁ ≡ z₂ ≡ r (mod 7) and (z₂ − z₁)/7 = 1, so that the scaled pair is {z′, z′ + 1}. Read off from the colouring
(values ≤ 64 are hole-free):

| X | τ | r | {z₁, z₂} | scaled pair |
|---|---|---|---|---|
| A | 1 | 1 | {22, 29} | {3, 4} |
| A | 3 | 3 | {3, 10} | {0, 1} |
| A | 5 | 5 | {19, 26} | {2, 3} |
| A | 7 | 3 | {3, 10} | {0, 1} |
| A | 9 | 2 | {23, 30} | {3, 4} |
| A | 13 | 2 | {23, 30} | {3, 4} |
| A | 11 | — | none (classes 4 and 0 hold at most one element of P_A each) | — |
| B | 0 | 3 | {38, 45} | {5, 6} |
| B | 2 | 2 | {2, 9} | {0, 1} |
| B | 4 | 4 | {4, 11} | {0, 1} |
| B | 6 | 2 | {2, 9} | {0, 1} |
| B | 8 | 1 | {8, 15} | {1, 2} |
| B | 10 | 3 | {38, 45} | {5, 6} |
| B | 12 | 1 | {8, 15} | {1, 2} |

(Verified by `e46_R23_instances.py` at t = 9–15, including membership of every class value outside the hole.)

Translate by z′ (0 ≤ z′ ≤ 5) and put N′ := N − z′.  Window: n′ = n − z′ ∈ (N′, 4N − 4 − z′] and
4N − 4 − z′ = 4N′ + 3z′ − 4 ≥ 4N′ − 10, so the W₀ window (N′, 4N′ − 10] is covered.  Hole: removed values have
n ≤ 2N (Step 2), i.e. n′ ≤ 2N′ + z′ ≤ 2N′ + 6 — inside W₀'s hole region — with log-positions in the arc H′ shifted by
log₂(1 + z′/n′) = O(1/N), absorbed in the width bound 1/8.  So the translated scaled set contains a W₀ set, and
the reflectors become {0, 1}.  A sub-order of a valid order is valid, so a W₀ certificate refutes it.

**Step 4 (ω-orders).** Suppose X has an ω-order ≺ without monotone 3-APs.
* P_X is finite, so Q := {y : y ⪯ max_≺ P_X} is finite. This is the only place where the ω-property is used.
* Choose a phase from the table (all phases for B; τ ≠ 11 for A) and t in that phase with t ≥ 6, 2^t > max Q,
  N ≥ N₀ + 5, and ε_t + O(2^{−t}) ≤ 1/8.
* Every value of S comes after every element of P_X, in particular after z₁ and z₂.
* The restriction of ≺ to {z₁, z₂} ∪ S, scaled and translated, is an order of a W₀ instance (or of a superset of one)
  with the two reflectors first and no monotone 3-AP. Lemma W₀ says no such order exists.
∎

**What the proof uses:** the three rules (§1), finiteness of predecessors (Step 4), and Lemma W₀ with hole width ≤ 1/8.
It does not use orbits, Σε_t = ∞, or any density bound.

## 5. Reproduction (run from `rooms/room3-cover/`)

| Claim | Command |
|---|---|
| independent checker, one instance | `python3 code/lemmaW_check.py 128 502 0 1 lo6 0.3 0.125` |
| W₀ grid (960 instances, 280 independently) | `python3 code/e47_W0.py` |
| six-pair grid | `python3 code/e39_lemmaW.py` |
| boundary c = 1–4 | `python3 code/e40_lemmaW_edge.py` |
| critical window, holes, pairs | `python3 code/e45_boundaries.py Q1` (also `Q2`, `Q3`) |
| R23 on actual colourings | `python3 code/e46_R23_instances.py const:0.1` |

`code/lemmaW_check.py` implements §1 in about 60 lines of plain Python. A certificate is the derivation it builds.
Saving and replaying derivations is done by `code/e28_core.py` and `code/e41_audit.py`.

## 6. Proof attempts and where they stop

**6.1 Reformulation.** With P = {0, 1} and T ≤ 4N, SEED gives exactly u ≺ ⌈u/2⌉ for every u ∈ V with u > 2N. By
Prop P (closure of seeds is acyclic), no contradiction comes from SEED + TR alone. The AP rule is essential.

**6.2 Kasel's zone system Z(M).**
* Z(M) asks for an order of (M, 2M] with no monotone 3-AP such that z ≺ y whenever 2y − z ∈ (M/4, M/2]. In
  effect, a whole block of about M/4 reflectors comes first. Kasel shows Z(M) is unsatisfiable for M ≥ 16, by halving
  descent plus a machine check at 16 ≤ M ≤ 31.
* We tried to force Z(M)'s hypothesis on a sub-block. In every largest non-contradicting window, the consistent
  closure contains no Z-shaped precedence (N = 32, 64, 128: about 4N forced pairs, no L ≥ 8). Blocked.
* The two statements are incomparable as stated: Z(M) has many reflectors and one octave, W has two reflectors and
  about 1.62 octaves.

**6.3 Halving descent (proved part).**
* If p ≡ q ≡ ρ (mod 2), restricting a W-witness to the class ρ (mod 2) and mapping n ↦ (n − ρ)/2 gives a W-witness at
  scale N/2 with reflectors {(p − ρ)/2, (q − ρ)/2}. Holes are preserved up to O(1/N), because λ(n/2) = λ(n).
* So UNSAT propagates upward from N/2 to N, and every pair reduces to an odd-difference pair.
* An odd-difference pair loses one reflector under restriction, and single reflectors are satisfiable. So the
  descent cannot reach W₀. Blocked.

**6.4 Structure for a future proof.**
* 1-minimal cores grow like about √N (N = 2^4 … 2^10: 20, 26, 45, 56, 85, 121, 174 values), so there is no fixed
  finite pattern.
* The cores sit on a short interval I ⊂ (N, 1.3N] and its images 2I, 1.5·I, 3I.
* The threshold T*/N ≈ 3.069 does not depend on N.
* A proof should exhibit, for every N, a self-similar configuration generated by x ↦ 2x, (3/2)x, 3x inside the
  window. Lean target: W₀ for each fixed N is decidable. A uniform proof needs that configuration lemma.

## 7. Relation to prior results (summary)

* **DEGS (1977) / lem:orbit** use an infinite descending chain. By Prop P that mechanism cannot give a contradiction
  inside one window. W is window-local and needs the AP rule, so it is not a corollary.
* **Kasel Z(M):** finite and local too, but with a block of reflectors and a single octave. Incomparable (§6.2).
* **Geneson (Lemma 4.1):** midpoint-first scheduling works for ratio-4 doubling blocks trimmed at both ends, i.e.
  windows that avoid the adjacent-octave doubling W uses. Consistent with W.

To our reading Lemma W is a new statement. The literature check covered Kasel's paper and notes; the Geneson PDF
itself was not read.

## 8. W₀ is a double-fan instance: W₀(N, T) = ThFG(N−1, N; T−N)

**Double-fan theory** (Kasel; used by room 1). ThFG(q, p; L) asks for an order of [1, L] without monotone 3-APs in
which (2a + r) ≺ a for r ∈ {q, p}, whenever a ≥ 1 and 2a + r ≤ L.

**Correspondence.** Put a = x − N and L = T − N.
* 3-APs inside the window are translation-invariant.
* A 3-AP that meets {0, 1} has z ∈ {0, 1} as its smallest term, because no window value is ≤ 1 and (0, 1, 2) misses
  the window. So it is (z, x, 2x − z), and with z first the only constraint is (2x − z) ≺ x. In a-coordinates this
  reads (2a + (N − z)) ≺ a: the fan units with r ∈ {N − 1, N}.
* The relative order of 0 and 1 is unconstrained.

Hence q = N − 1, p = N, g = p − q = 1 (odd): an ODD-KILL instance in room 1's language.

**Parity.** g = 1 for every N. q = N − 1 runs over all residues. ThFG's two families (window length L even or odd)
cover all L = T − N.

**Holes.** W₀ minus a set R ⊆ (N, T] is ThFG on [1, L] minus R − N, with the fan units and 3-APs restricted to the
remaining values ("holey ThFG").

**Verification** (`code/e48_W0_exact.py`) with three encoders:
* the literal W₀ with eager transitivity, SAT models decoded and re-checked;
* ThFG with eager transitivity;
* room 1's `sat_fan` (lazy).

They agree on 176 hole-free instances (N = 6–16, T ∈ [2N, 3.4N]). The two eager encoders also agree on 72 holey
instances.

**Exact thresholds** (least T with UNSAT): N = 8: 23, 12: 31, 16: 39, 20: 47, 24: 55, 28: 63, 32: 69.

## 9. R26: the rotating-hole family reduces to room 1's R1 (conditional theorem)

**Room 1's R1** (quoted from rooms/room1-gapres/STATUS.md at commit 44f241f, graded PROVED-PROVER there):

> For both families of window length and all 256 residue classes: if the ratios (q/L, g/L) of an odd-gap pair lie in
> D = {0.001 < q/L < 0.47, 0 ≤ g/L < 0.47 − q/L} minus COR = {7q + 10g ≤ 2L}, then ThFG(q, q + g; L) is UNSAT for
> L ≥ L₀(point). A uniform L₀ exists on compact subsets (finite cover by open cells).

**(a) Where W₀(N, cN) lies.** It has x + y = p/L = 1/(c − 1) exactly and y = 1/L → 0.
* It is in D ⟺ c > 1 + 1/0.47 = 3.1277.
* It avoids COR ⟺ (9 − 2c)N > −3, which holds for every N when c < 4.5.
* We use c = 2^{1.7} = 3.2490. Then x* = 0.4446, with margin 0.025 to the diagonal x + y = 0.47 and 0.158 to COR.

**(b) Translation.** Moving the reflector pair {z′, z′ + 1} (z′ ≤ 5) to {0, 1} changes the ratio to
c + (c − 1)z′/(N − z′) = c + O(1/N). The mod-7 scaling changes it by a factor 1 + O(2^{−t}).

**(c) Hole-free class runs.**
* For an X-minority block O_t and r ∈ {t, t+3} (mod 7), class r is in X on O_{t−1} ∪ O_t ∪ O_{t+1}, except for X's
  own hole in O_t. The other team's minority uses residues {t−1, t+2} in O_{t−1} and {t+1, t+4} in O_{t+1}, and its
  holes only add values to X.
* With hole H_t = [φ, φ + ε) and φ + ε ≤ 1, a window of ratio c fits in a hole-free sub-run iff
  φ ≥ log₂c − 1 or φ + ε ≤ 2 − log₂c (up to O(2^{−t})).
* We use (L): 3/4 ≤ φ_t ≤ 1 − ε_t, or (U): φ_t + ε_t ≤ 1/4. Either leaves log-span ≥ 7/4 > 1.7.

**(d) Infinitely often, for both teams.**
* The lifted phase increases by ε_t/2 ≤ 1/20 per X-minority block and tends to ∞, because Σε_t = ∞.
* Each pass through [k + 3/4, k + 9/10] lands there at least twice, in consecutive X-minority blocks t and t + 2.
  At each landing (L) holds.
* For team A one of t, t + 2 is ≢ 11 (mod 14), so a usable phase exists (§4 table). For team B every phase is usable.

**(e) Theorem R26.** Assume room 1's R1, including the soundness of its prover. Then in every det34-based Theorem C
colouring with ε_t ≤ 1/10 and Σε_t = ∞ in each parity class (any initial phases), neither team is permutable.

*Proof.* As in §4 Step 4: take a usable t with (L), 2^{t−1} > max Q, and window length L ≥ L₀. The pair and the
hole-free window give a W₀(N, ≈2^{1.7}N) witness. By §8 this is a ThFG(N − 1, N; L) witness with ratios in a compact
subset of D, contradicting R1. ∎

*Dependencies:* R1, §8, the class-run lemma (c) together with the §4 phase table, and the finiteness argument of §4
Step 4. *Not used:* holey W₀, orbits, regularity of ε_t, density bounds.

**(f) Exact checks on actual colourings** (`code/e49_R26_instances.py`):
* ε = 1/10 and ε = 1/12, several initial phases, t = 7–12.
* 19 hole-avoiding windows. In each, every class value is in X and the point lies in D \ COR.
* All 19 are UNSAT by `sat_fan` (L = 18–1531). The 8 with L ≤ 70 are also UNSAT by the eager encoder.

## 10. Arbitrary hole positions (open; specification sent to room 1)

If holes do not rotate, (L) and (U) can fail at every t. Then the window must contain the hole, which gives a holey
ThFG.

**ThFG_H(q, q+1; L, I):** I = [⌈αL⌉, ⌊βL⌋], with α = x(2^{h₀} − 1) and β = x(2^{h₀+ε} − 1).
* x = q/L ∈ [0.30, 0.46].
* h₀ ∈ [0, log₂(1 + 1/x) − ε] is the hole's relative log-position in the window.
* ε ≤ 1/10.

**Wanted from room 1's prover:** UNSAT for L ≥ L₀, uniformly on this compact parameter set, for both families and
all residues. With that, the same proof as R26 kills every det34-based colouring with one arc of width ≤ 1/10 at
arbitrary position.

## 11. Round 14: W₀ on (N, 2N+8] is Lopez et al.'s Theorem I; R28 (unconditional)

**Theorem I** (Lopez et al., github.com/Alex-lop/erdos-197-interval-gadget, commit abd9764, Lean 4, no `sorry`).
For every M ≥ 8, no 3-AP-free order of [M, 2M+6] satisfies the eight anchor constraints 2(M+j) − a ≺ M+j
(j ≤ 3, a ≤ 1).

**Identification with W₀.** With N = M − 1, these eight constraints are exactly what Π′ = {0, 1}, placed first,
forces on (N, 2N+8] (§8: 3-APs meeting {0, 1} give only SEED). Hence **W₀(N, T) is UNSAT for all N ≥ 7 and
T ≥ 2N + 8**. Our exact SAT data cover 2 ≤ N ≤ 128.

**Threshold.** T_min − 2N ∈ {5, 6, 7, 8}. The window (N, 2N+7] is satisfiable exactly at N = 7, 15, 23 and at the
listed N ≡ 1 (mod 8): 9, 17, 25, 33, 41, 49, 57, 73, …, 121. This matches Lopez et al. §6 (feasible M for
[M, 2M+5]) and room 1's Proposition W. **The constant 8 cannot be lowered to 7.**

**Chart corollary (Q7).** Let T be permutable, a, a + d ∈ T. Then only finitely many M ≥ 8 have
{a + di : M ≤ i ≤ 2M + 6} ⊆ T.
* Proof: the window eventually comes after a and a + d. The anchor rule then gives the eight constraints in the chart
  i ↦ a + di, contradicting Theorem I.
* Value form: T owns every x ≡ a (mod d) in [X₀, X₁] with X₁ ≥ 2X₀ − a + 6d and (X₀ − a)/d ≥ 8, for infinitely many
  such intervals.

**R28.**
* *Setting.* The minority of O_t is {x ≡ t, t+3 (mod 7)} minus one log-arc H_t = [φ, φ + ε) (mod 1), of any width
  and any position.
* *Theorem.* If for infinitely many X-minority t the arc avoids [0, δ_t) or (1 − δ_{t+1}, 1), where
  δ_t = log₂(1 + 56·2^{−t}), then team X is not permutable.
* *Proof.* Class r ∈ {t, t+3} is in X on O_{t−1} ∪ O_t ∪ O_{t+1} except for the hole (§9(c)). If H_t misses the bottom
  δ_t of O_t, the run (2^{t−1}, 2^{t+φ}) contains a chart window a + 7·[M, 2M+6]. If it misses the top δ_{t+1}, the
  run [2^{t+φ+ε}, 2^{t+2}] does. Apply the chart corollary with a fixed pair a, a + 7 ∈ X, a ≡ r (mod 7); such a pair
  exists in every class, so no phase restriction remains.
* *Consequences.*
  * Every non-wrapping hole of width ε ≤ 1 − δ_t − δ_{t+1} qualifies, so any fixed ε < 1 works for large t.
  * Every rotating (Theorem C) hole qualifies, so R26 now holds with no dependence on room 1.
  * Both teams are covered.
* *Not covered.* Holes that wrap around λ = 0 in all but finitely many blocks. Then each class run has ratio at most
  2, and [M, 2M+6] needs 2 + 6/M. These need a gadget that tolerates a missing chunk (the holey ThFG of §10).
* *Checks* (`code/e52_R28_instances.py`): fixed φ ≡ 0.45 (ε = 0.1 and 0.5) and φ = 0.02 (ε = 0.9), t = 8–12,
  30 windows, all UNSAT. Wrap-around φ ≡ 0.95 and 0.97: mostly no window, as predicted.
