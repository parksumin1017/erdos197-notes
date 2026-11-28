# Erdős #197 — gadget size, the ∀-pair criterion, and the eight-arc survivors

Working note, 2026-11-28 (night session 2). Self-reviewed only. Conventions as in `chart_lemma.md`:
a set is permutable if it has an ω-enumeration π with no monotone 3-term AP. In a *chart* with anchors
f < g (q = g − f), chart coordinate i stands for f + q·i; anchors are i = 0, 1.

**Anchor system Σ(P).** For a finite P ⊂ ℤ_{≥2}: does P admit a linear order with
 (i) x, 2x − e ∈ P (e ∈ {0,1}) ⇒ 2x − e ≺ x, and
 (ii) every 3-AP inside P has its midpoint first or last among its three terms?
If f, g precede every element of f + qP in π, the induced order on P satisfies Σ(P) (affine image of an AP-free
order, anchor rule). For min P ≥ 3, Σ(P) is exactly "AP-free order of {0,1} ∪ P with 0, 1 first".
(For min P = 2 there is the further constraint from the AP (0,1,2), which Σ ignores; so "Σ(P) unsat" is
always a valid obstruction.) P is a *gadget* if Σ(P) is unsatisfiable.

## 1. Gadgets far from the anchors must have logarithmic size  [PROVED]

**Lemma 4a (positive kernel ⇒ satisfiable).** Let R be the set of relations of P: the 3-APs inside P and the
anchor pairs (x, y = 2x − e). Write A for the matrix of homogeneous forms, one row per relation:
u_a + u_c − 2u_b for an AP (a,b,c), and u_y − 2u_x for an anchor pair. If A u = 0 for some u ∈ ℤ^P with all
u_x > 0, then Σ(P) is satisfiable.

*Proof.* Order P by v₂(u_x) decreasing; inside one value of v₂(u_x), order by an AP-free order of the
integers φ(x) = N·u_x + x (N > 4·max P), which exists for every finite set of integers (e.g. recursive
parity split). (i): u_y = 2u_x, so v₂(u_y) = v₂(u_x) + 1 and y comes first. (ii): let (a,b,c) be an AP of P,
so u_a + u_c = 2u_b. If v₂(u_a) ≠ v₂(u_c) then v₂(u_b) = min(v₂(u_a), v₂(u_c)) − 1, so b is last. If
v₂(u_a) = v₂(u_c) = k then v₂(u_b) ≥ k; if > k, b is first; if = k, all three lie in one class, where
φ(a), φ(b), φ(c) is an AP (φ is linear and both coordinates are APs), so the AP-free order there puts b first
or last. ∎

**Theorem 4 (no bounded gadgets far from the anchors).** If Σ(P) is unsatisfiable and |P| = k, then
min P ≤ k·6^{(k−1)/2}. Equivalently, every gadget all of whose points are ≥ M has at least
(2/log₂ 6)·log₂ M − O(log log M) ≈ 0.77·log₂ M points.

*Proof.* By Lemma 4a there is no u > 0 with Au = 0. By Stiemke's lemma there is y with z := yᵀA ≥ 0,
z ≠ 0; normalise Σ z_x = 1. Take a row basis B of A (|B| = k′ ≤ k); z lies in the row space, so we may take y
supported on B, and choose k′ columns forming an invertible k′×k′ submatrix S of A_B; then yᵀ = z_Sᵀ S⁻¹.
Rows have Euclidean norm ≤ √6 (entries 1, 1, −2 or 1, −2), so by Hadamard every cofactor is ≤ 6^{(k−1)/2},
and |det S| ≥ 1; hence Σ_r |y_r| ≤ k·6^{(k−1)/2}. Now evaluate on the actual configuration x = (x_p)_{p∈P}:
(Ax)_r = 0 on AP rows and = −e on anchor rows. So
 min P ≤ z·x = yᵀ(Ax) = −Σ_{anchor rows r} y_r e_r ≤ Σ_r |y_r| ≤ k·6^{(k−1)/2}. ∎

*Remarks.* (1) Only the e = 1 relations (the second anchor) contribute: with one anchor alone the right side
is 0, so one-anchor gadgets never exist (also immediate from the v₂-order). (2) Asymptotically linear families
P(λ) = λ·H + s (λ → ∞) are never gadgets: u = H is a positive kernel vector. (3) Numerically (randomised
minimal-unsat-subset search) the smallest gadgets found at scale M = 8, 16, 32, 48, 64 have 9, 10, 13, 14, 15
points, consistent with Θ(log M). Lemma 4a was checked on 3000 random configurations (2215 with a positive
kernel vector, all satisfiable).

*Consequence for Case 2.* Every fixed-anchor argument that works at scales M → ∞ (Lopez's Theorem I,
Gadgets P/F, the chart lemma) needs configurations of size ≥ c·log M, and they must use the arithmetic of the
second anchor ("+1") at full resolution; no scale-free gadget family exists. This explains why bounded-dust
tolerance (chart lemma) cannot be pushed to diffuse dust by a fixed gadget shape.

## 2. The ∀-pair criterion  [elementary; probably folklore]

**Observation 5.** Let z₁, z₂ be the first two elements of K in π, f = min, g = max, q = g − f. Every other
element of K comes after both. Hence: *if for every pair f < g in K the chart set
C(f,g) = {i ≥ 2 : f + (g − f)i ∈ K} contains a gadget, then K is not permutable.*

The known arguments use "∃ one pair, ∃ infinitely many windows". The ∀-pair form needs, for each pair, one
gadget, which may sit at small chart coordinates where Theorem 4 allows tiny gadgets. The smallest:

**Gadget {2,3,4,6}.** Anchor rule: 3 ≺ 2, 4 ≺ 2, 6 ≺ 3. AP (2,3,4) with 3 ≺ 2 forces 3 ≺ 4; AP (2,4,6) with
4 ≺ 2 forces 4 ≺ 6. Cycle 3 ≺ 4 ≺ 6 ≺ 3. So the first two elements f < g of any permutable K never have
f + {2,3,4,6}(g − f) ⊆ K. (For K = ℕ this is a six-line proof that ℕ is not permutable, i.e. the
Davis–Entringer–Graham–Simmons theorem; nothing new there.)

## 3. Eight-arc log-periodic colourings  [COMPUTATIONAL EVIDENCE, not proofs]

Lopez et al. (Addendum 3) list as explicit surviving candidates for a YES answer the log-periodic colourings
with eight arcs per period: none with log₂-period in (1/2, 1) is killed by their tools, nor 494 of 3904 types
with period > 1; for the named colouring θ they kill class 1 only. Their tools need near-complete intervals of
ratio ≥ 3/2; these arcs have ratio ≤ 1.26.

General gadgets do not need intervals. For a chart (f, q) with f/q small, C(f,g) ∩ [N, cN] is (up to boundary
points) the same log-periodic class with a phase shift; with f/q large it is a union of long intervals.
Tests (SAT, two independent encoders, minimal-unsat-subset checks):

* **Random eight-arc colourings, period in (1/2, 1)**, 12 colourings × 2 classes × 10 random charts, windows
  [N, 4N]: the fraction of unsat windows rises with N; at N = 64 essentially every class of every colouring is
  unsat for (nearly) all charts (table in §5).
* **θ class 0 (untouched by Lopez et al.).** In relative phase ρ = φ + log₂N / L the unsat set is a fixed band
  near ρ ∈ [0.72, 1.07] that widens with N: 11, 19, 21, 28 of 60 grid phases at N = 32, 48, 64, 80. With one
  fixed chart the window phase sweeps all of [0,1) as N grows, so a band that persists for all large N kills
  class 0 (∃-pair form).
* **∀-pair form for θ class 0.** 300 random pairs (s = f/q log-uniform in [10⁻³, 10⁴]): 268 have an unsat
  window [N,4N] with N ≤ 64; the other 32 were retested with the whole chart C ∩ [2, X]: 31 unsat at X = 300,
  the last one (s ≈ 355, f near the top of the thin arc) unsat at X = 450, 600, 800. Its chart set is
  [95,132] ∪ [216,292] ∪ [311,X]: three intervals of ratios 1.35–1.45 with large holes, beyond the reach of
  Gadget P (ratio 3/2) and of "P with a hole".
* **Control.** S = ⋃ₖ [4ᵏ, 1.26·4ᵏ] is permutable (all its 3-APs lie inside one block). Windows: 0/120 unsat
  at N = 32, 48, 64. Pairs: 23 of 60 have a satisfiable chart up to X = 150. So the test does not kill
  everything; θ class 0 behaves differently (0 satisfiable charts found among 300 pairs).

## 4. What a proof for θ class 0 would need (plan)

By Observation 5 it suffices to cover all pairs (f, g). Parameters: ψ = phase of f, s = f/q.
* f with at least 6 chart points left in its arc (s·(2^{L(top−ψ)} − 1) ≥ 6): killed by {2,3,4,6}. [PROVED]
* s bounded (s ≤ S₀): the chart set on [2, X] depends only on (s, phase of q) through finitely many boundary
  curves; covering this compact parameter region by robust gadgets is a finite computation.
* f within < 6 chart points of the top of its arc and s → ∞: the chart set converges to a fixed union of long
  intervals [α_j s, β_j s] determined by θ (four cases, one per class-0 arc, times t ∈ [1,6)). Needed:
  parametric interval-union gadgets valid for all large s — the same kind of statement as Lopez's Theorem I /
  Gadget P, but with ratios < 3/2 and wide holes. Numerically unsat for s ≤ 800 (§5).

## 5. Data tables

**Random eight-arc colourings, windows [N,4N], 10 random charts per class** (`trend.py`; entries
class0/class1 unsat counts out of 10):

| N | L0.57 | L0.92 | L0.51 | L0.62 | L1.00 | L0.65 | L0.59 | L0.74 | L0.89 | L0.98 | L0.53 | L0.81 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24 | 10/1 | 5/4 | 4/9 | 0/10 | 5/10 | 1/0 | 10/3 | 0/10 | 1/3 | 2/10 | 0/1 | 5/0 |
| 32 | 10/4 | 5/9 | 9/10 | 0/10 | 10/10 | 0/1 | 10/4 | 1/10 | 2/6 | 3/10 | 7/5 | 8/1 |
| 48 | 10/10 | 10/10 | 10/10 | 8/10 | 10/10 | 3/3 | 10/10 | 2/10 | 9/9 | 8/10 | 9/7 | 10/7 |
| 64 | 10/10 | 10/10 | 10/10 | 9/10 | 10/10 | 10/6 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 |

**θ top-of-arc targeted pairs** (`toptarget.py`, class 0, f with t ∈ [1,6) chart points left in its arc):
all tested (arc, s ∈ {50,100,200}, t) cases unsat; no satisfiable case.

**∀-pair survey** (`survey.py`; per class: targeted top-of-arc pairs for each arc, s ∈ {50,120,250},
t ∈ {1,3,5}, plus 25 random pairs; a pair counts as unsat if C(f,g) ∩ [2,X] is unsat for some X ≤ 400 with
|C| ≤ 260):

* period in (1/2, 1): 8 colourings, 16 classes, ≈ 740 pairs — **all unsat**.
* period in (1, 2): 6 colourings, 12 classes, ≈ 630 pairs — all unsat except 4 pairs in two classes that hit
  the size cap; the reproducible one (L = 1.488, class 0, top of arc 0, s = 120) becomes unsat at X = 600
  (chart = seven intervals up to 600, 232 points).
* control S₂ = ⋃ₖ [3.05ᵏ, 1.5·3.05ᵏ] (permutable, log-density 0.364): 18 of 40 pairs satisfiable up to the
  cap.

**Shape of the large-s gadgets.** Minimal unsat subsets for the θ pair with s ≈ 355 (43–52 points) are
three-level doubling chains: points of I₁ = [95,132] send 2x, 2x − 1 into I₂ = [216,292]
(108→216, 110→219, 111→222, 112→224, 120→240, 131→262) and points of I₂ send theirs into I₃
(216→431/432, 219→438, 222→443/444, 225→450), with APs inside I₃ closing the cycle.

## 6. Status summary

* PROVED: Lemma 4a, Theorem 4 (gadget size ≥ c·log M far from the anchors), Observation 5 and the
  {2,3,4,6} gadget (elementary).
* EVIDENCE ONLY: general fixed-anchor gadgets (∀-pair form) appear to kill both classes of every eight-arc
  log-periodic colouring tested, including the period range (1/2,1) where the existing tools kill nothing, and
  class 0 of the named colouring θ. Not a proof: the s → ∞ top-of-arc regime needs parametric
  interval-chain gadgets (three-level doubling chains between intervals of ratio < 3/2), and the bounded-s
  regime needs a finite but large covering computation.
* Conjecture (testable, would be the key lemma): *Interval-chain gadget.* For anchors 0,1 and intervals
  I_j = [α_j s, β_j s] (j = 1,2,3) with 2I₁ ∩ I₂ and 2I₂ ∩ I₃ of length ≥ γ s, the anchor system is
  unsatisfiable for all large s, for explicit conditions on (α, β, γ). To be explored next.

## 7. Doubling towers: a sharp empirical law  [COMPUTATIONAL; mechanism identified, no proof]

Tower T(A, ℓ, d) = ⋃_{k<d} [2ᵏ(A−1)+1, 2ᵏ(A+ℓ)] (each level is the set of values 2x, 2x−1 of the previous
level), anchors 0, 1. In shifted coordinates y = x − 1 the two anchor relations become y → 2y and y → 2y+1,
so T is the union of complete binary trees of depth d − 1 rooted at the base points y ∈ [A−1, A−1+ℓ], each
child preceding its parent.

Measured threshold (lazy SAT, every A in a range; `kappa.py`, `exactlaw.py`): T is unsatisfiable iff
ℓ ≥ ℓ_d(A) with
* d = 2: ℓ₂(A)/A = 1.00, 0.92, 0.88, 0.79, 0.78, 0.73, 0.72 at A = 16 … 128 (≈ 0.36A·2, slowly decreasing),
* d = 3: ℓ₃(A) = A/4 + 1 (± 1),
* d = 4: unsat iff A ≤ ⌊(23ℓ + 13)/3⌋ for ℓ = 1 … 7 (so ℓ₄ ≈ 3A/23 ≈ A/7.7),
* d = 5: ℓ₅ ≈ A/16, d = 6: ℓ₆ ≈ A/32, d = 7: ℓ₇ ≈ A/64.
So, to first order, **the tower is a gadget iff its base has relative width ℓ/A ≳ 2^{1−d}**, equivalently iff
its top level is at least as long as the base position.

*Mechanism.* With base point y, level-(d−2) point w ≈ 2^{d−2}y′ and top point z ≈ 2^{d−1}y″, an AP
y + z = 2w needs y/2 ≲ (length of level d−2) = 2^{d−2}(ℓ+1), i.e. A ≲ 2^{d−1}(ℓ+1) — the measured threshold.
The contradiction starts exactly when long APs join the base to the top through level d − 2.

*Why this matters (heuristic, not a proof).* In a log-periodic class K of log-density δ, a chart tower of
depth d and relative width w is a phase interval of width ≈ w/(L ln 2) inside K ∩ (K − α) ∩ … ∩ (K − (d−1)α),
α = 1/L mod 1 (doubling is rotation by α). If that intersection behaves like measure δ^d split into O(d)
pieces, a piece of width ≈ 2^{1−d} exists for large d iff (2δ)^d ≫ d, i.e. iff δ > 1/2. So the tower law is
critical exactly at log-density 1/2 — the threshold in Lopez et al.'s open question "does every permutable
set have upper log-density ≤ 1/2?". (The eight-arc kills in §5 also include classes with δ < 1/2, so the
other gadgets matter as well.)

Conjecture T (would be a clean parametric gadget): for each d ≥ 3 there are c_d ≈ 2^{1−d} and A_d such that
T(A, ℓ, d) is unsatisfiable whenever A ≥ A_d and ℓ ≥ c_d·A.

## 8. Certificates

`certify.py` encodes Σ(P) literally (full transitivity), solves with CaDiCaL producing a DRUP proof, and
checks the proof with `rup_check.py` (own forward RUP checker, 2-watched literals; rejects a bogus empty-clause
proof on a satisfiable instance — tested). External checkers (drat-trim) could not be installed here.
All OK:

| instance | \|P\| | clauses | proof lines |
|---|---|---|---|
| {2,3,4,6} | 4 | 31 | 8 |
| Lopez window [8,22] | 15 | 2836 | 73 |
| θ class 0, pair s ≈ 355, MUS | 43 | 74284 | 239 |
| random eight-arc L = 0.567, class 0, window MUS | 26 | 15707 | 119 |
| tower d = 3, A = 24, ℓ = 7, MUS | 38 | 50982 | 281 |
| control [8,21] | 14 | — | SAT (as it must be) |

Membership of the θ instance re-verified with 60-digit arithmetic (exact rational arc lengths, phase 0.3141):
anchors f = 35928587425, g = f + 101065292 and all 43 points f + q·i lie in class 0, minimum distance to an
arc boundary 1.7·10⁻⁴ (normalized phase). So, rigorously: this pair is never the first two elements of class 0
in an admissible enumeration. (One pair; the ∀-pair kill of class 0 needs all pairs — §4.)
