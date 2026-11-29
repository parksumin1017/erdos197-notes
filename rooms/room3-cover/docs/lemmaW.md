# Lemma W and the reduction R23 — self-contained write-up (room 3, Round 12)

Status in one line: **Lemma W is open (strong finite evidence, no proof). The reduction "Lemma W₀ ⇒ the
det34-based Theorem C colourings are not 3-AP-permutable" (R23) is proved here in full.** This file is meant to be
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

Critical window: the least T with a certificate satisfies T/N → 3.069 (3.0691 at N = 2662). In the translated form,
(T − p)/(N − p) ≈ 3.07 for p up to 300. So W₀ holds with a wide margin.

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
