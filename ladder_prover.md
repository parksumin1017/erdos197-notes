# A ladder-abstraction prover for parametric anchored gadgets (Erdős #197)

Working note, 2026-11-28. Self-reviewed only. Code: `ladderprover.py` (v1), `ladder2.py` (v2).

## Why this is needed

Theorem 4 of `case2_frontier.md` says that a *finite* set of points whose coordinates are affine in a large
parameter u can never form an anchored gadget (the leading coefficients are a positive kernel vector).
So every proof that a configuration such as [M, 2M+6] is infeasible *for all large M* must use facts about
whole intervals. Lopez's hand proof of Theorem I does this with Kasel's ladder lemmas (zigzag, flood).
The prover automates such proofs. It combines a finite set of affine "named points" with these
interval-wide lemmas, used as macro rules.

## Abstraction (v2)

Parameter u. Configuration P(u) = ⋃_j I_j(u), a union of integer intervals with affine endpoints. Anchors 0
and 1 come first. Named points p(u) = a·u + b are compared by their eventual order. The variables are:

* the order variables [p ≺ q] between named points (transitivity is added lazily);
* for each interval j, each v ≥ 0 and each residue ρ ∈ [0, 2^v), a Boolean B[j, v, ρ].

The clauses come from five rules:

1. **Anchor rule.** If p and 2p − e are both named (e ∈ {0, 1}), then 2p − e ≺ p.
2. **Midpoint rule.** For each named triple that is an AP identically in u, the midpoint comes first or last.
3. **Zigzag.** For h = 2^v, the orientation o_h(c) = [c ≺ c + h] is defined when c, c + h ∈ I_j. It depends
   only on c mod 2h, and o_h(c + h) = ¬o_h(c). This is Lopez Lemma 1 (Kasel L23). The prover encodes it as
   o_h(c) = B[j, v, c mod h] ⊕ [c mod 2h ≥ h]. The rule is used only when c mod 2h is determined for all u,
   that is, when 2h divides the slope of c.
4. **Flood.** Suppose c, w and 2c − w all lie in I_j, and |w − c| = h·(odd) with h = 2^v. Then
   [c ≺ w] = o_h(c). This is Lopez Lemma 2 plus the midpoint rule. It is used only when v₂(w − c) is
   determined for all u.
5. **Validity threshold.** u₀ is computed exactly from every affine inequality the abstraction relies on:
   membership of named points and of reflection points 2c − w, and the strict order of named points.

Soundness: for u ≥ u₀, every genuine AP-free order of P(u) with 0, 1 first restricts to a model of the
abstract system. Rules 3 and 4 are theorems about AP-free orders of an integer interval, and the abstraction
applies them only inside a single interval of P(u). Hence an UNSAT result for the abstract system proves that
the configuration is infeasible for all u ≥ u₀. Values u < u₀ are checked concretely by SAT.

## Validation

* Theorem I ([M, 2M+6], M = 8u + r): proved for all 8 residues (v1 and v2). No concrete exceptions occur
  below u₀.
* Negative control: the window [M, 2M+5] is concretely feasible for M ∈ {8, 10, 16, 18, 24, 26, 34, 42, 50, 58,
  74, 82, 90} (M ≤ 90). The prover fails on exactly the residue r = 2. For r = 0 it proves infeasibility for
  large M, and concretely the feasible M with r = 0 are only 8, 16, 24. So the prover agrees with the data
  everywhere.

## Results

**Proposition W (new).** The window [M, 2M+5] with its seven anchor constraints is infeasible for every
M ≥ 8 with M ≢ 2 (mod 8), except M = 8, 16, 24. (Prover: residues r ≠ 2 with u₀ ≤ 25; M < 8u₀ + r checked
concretely.) Lopez et al. had data for M ≤ 90 and conjectured infinitely many feasible M; all of those lie in
the class 2 mod 8, plus 8, 16, 24.

**Theorem T3 (depth-3 doubling tower).** For every A ≥ 8 and every ℓ ≥ A/4 + 3, the tower
T(A, ℓ, 3) = [A, A+ℓ] ∪ [2A−1, 2A+2ℓ] ∪ [4A−3, 4A+4ℓ], with anchors 0, 1, is infeasible.
*Proof.* Write A = 16u + r and take ℓ_r = 4u + k_r with k_r = 3 (r ≤ 8), 5 (9 ≤ r ≤ 12), 6 (r ≥ 13), so
ℓ_r ≤ A/4 + 3. The prover shows T(A, ℓ_r, 3) infeasible for u ≥ 18 (r ≤ 8) and for u ≥ 17 (r ≥ 9), for all
16 residues. Concrete SAT confirms every A ≥ 8 below these thresholds; no exceptions. Larger ℓ gives a
superset, which stays infeasible. ∎ (Modulo soundness of the prover implementation.)
The measured threshold is ℓ ≈ A/4 + 1, so the depth-3 tower law is proved up to an additive constant 2.
Remark: with k = 3 the prover failed for r ≥ 9 (where ℓ − A/4 < 1), although the concrete instance there
(A = 329, ℓ = 83) is still infeasible, so this is a limit of the prover, not of the statement.

**Theorem θ-top (large-s regime of the named eight-arc colouring θ, class 0, top of the thin arc).** Let
s = 1600u and P(u) = [432u, 560u] ∪ [976u, 1280u] ∪ [1408u, 2128u] ∪ [2928u, 2960u] ∪ [4192u, 4640u]. Then
P(u) is infeasible for all u ≥ 5 (785 named points, abstract UNSAT in 84 s). P(u) is an inner approximation,
with margin 0.01·s, of the chart set C(f, g) for every pair f < g in class 0 with f within six chart points of
the top of the thin arc p₃ and s = f/(g − f) large. So all such pairs are excluded as the first two elements
of an enumeration. The other three class-0 arcs and the bounded-s region are not done yet.

## Not done / next

* Depth 2 near its threshold (ℓ/A ≈ 0.36) and depth 4 (ℓ/A ≈ 0.13): the prover fails with the current seeds.
* Far-regime band gadget for θ class 0 (phase band 0.54–0.56, window [N,16N]): the concrete core uses only
  four short intervals (ratios 1.05–1.22), concretely UNSAT at N = 16, 24, but the prover fails even with 512
  named points. Zigzag + flood seem too weak for configurations made only of short intervals; the natural next
  step is to add further interval lemmas (e.g. Sharma's lemmas used for Lopez's Gadgets P/F) as macros.
* Earlier attempt, same goal: one phase band J whose inner interval union is infeasible for all
  large N would kill class 0 outright, by the standard one-chart argument. Concretely, the c = 16 bands
  become UNSAT at N = 16–32; the prover has not yet closed one (configurations too large for the current
  seeding).
* The prover's output should be turned into a checkable certificate (named points, instantiated lemmas,
  DRUP proof), and eventually into Lean.

## Update (afternoon): Quarter macro, tower theorems for depths 4–7, rigorous kills

**Quarter macro.** Added the Quarter Lemma (Lopez et al., Lean; corollary of Sharma 2009). If q is in the early
parity and in the early quarter, then q precedes every element of the late parity, provided both are at least
4 from the ends of the interval. Sharma's Gap Lemma was already implied by zigzag + flood. Validation is
unchanged: Theorem I is proved for all residues; for [M, 2M+5] the prover fails exactly on r = 2.
Seeds are now closed under the anchor maps x → 2x, 2x − 1 and their inverses.

**Tower theorems** (T(A, ℓ, d) = ⋃_{k<d} [2ᵏ(A−1)+1, 2ᵏ(A+ℓ)], anchors 0, 1; prover over all residues of
A mod 128, with ℓ = p·u + ⌈p·r/128⌉ + 3 for A = 128u + r; the statement holds for every A at least the
largest validity threshold, and for every larger ℓ by monotonicity):

| depth d | proved for | A ≥ | sharp-ratio version, A ≡ 0 mod 2^{2d−1} |
|---|---|---|---|
| 3 | ℓ ≥ A/4 + 3 | 8 (all A; small A by SAT) | — |
| 4 | ℓ ≥ 17A/128 + 4 | 361 | ratio 17/128 ≈ 0.133 |
| 5 | ℓ ≥ 9A/128 + 4 | 626 | ratio 33/512 ≈ 0.0645 |
| 6 | ℓ ≥ 5A/128 + 4 | 2510 | ratio 65/2048 ≈ 0.0317 |
| 7 | ℓ ≥ 3A/128 + 4 | 946 | ratio 129/8192 ≈ 0.0157 |

The sharp-ratio column follows one formula, ℓ/A = (2^d + 1)/2^{2d−1} = 2^{1−d}(1 + 2^{−d}), and the prover
proves it for d = 4, 5, 6, 7 within seconds. Concretely, the measured thresholds are ≈ 0.12–0.125 at d = 4
(A = 512: ℓ/A = 0.107 is SAT, 0.137 is UNSAT) and ≈ A/16 at d = 5. A soundness check at a clearly
sub-threshold ratio (d = 4, ℓ/A = 1/16) behaves correctly: the prover fails and the concrete instance is SAT.

**Conjecture T∞.** For every d, T(A, ℓ, d) is infeasible whenever ℓ ≥ 2^{1−d}(1 + 2^{−d})A + O(1) and A
is large. For d ≤ 7 this is proved here (on the classes A ≡ 0 mod 2^{2d−1}, or with ratio p/128 on all A).

**Rigorous kills of eight-arc colourings (via towers, modulo prover soundness).** Let K be a log-periodic class.
Suppose a phase interval J of width ≥ log₂(ρ_d)/L satisfies J + kα ⊆ K for k < d, with α = 1/L and ρ_d the
proved level ratio (plus a 1% margin). Fix any anchors f < g in K. For every large u whose window phase lies
in J, the chart window contains T(A, ℓ, d). There are infinitely many such u, so K is not permutable.
A direct grid check (20000 phases, boundary margin 10⁻⁴, d ≤ 6), on random eight-arc colourings:
* period in (1/2, 1), where Lopez et al.'s tools kill nothing: 9/150 colourings have a class killed, and
  4/150 lose **both** classes, so these colourings are eliminated entirely;
* period in (1, 2): 29/150 have a class killed; 10/150 lose both.
The named colouring θ is not killed this way (best margin 0.32). Its class 0 still needs the far-band gadget,
which the prover cannot reach (see the cross-interval discussion below).

**Cross-interval rigidity (negative result).** In the θ band configuration, sampled solutions suggested
"an early element of one interval precedes every late element of another". A direct SAT search refutes this:
22 of 37 tested pairs are counterexamples at N = 40. For AP-linked pairs (a + c = 2b, three different
intervals) the rule holds; 0 counterexamples among 80 directions at N = 24 and 40. But it is not local: three
blocks of radius ≤ 20 around a, b, c admit counterexamples, with or without "a late". So it is a global
property of the configuration, and no local macro captures it. This is why θ class 0 remains open.
