# Erdős #197 — the affine chart lemma (Case 1 without N3-GROW)

Working note, 2026-11-28. Builds on the Kasel et al. campaign repository
(github.com/Wkasel/erdos197). The only external input is their
**C3 core theorem** (paper/main.tex, thm:c3core; hand proof, machine-audited,
externally reviewed), stated below.

## Conventions

A set T ⊆ ℤ⁺ is *3-permutable* if it has an ω-enumeration π with no monotone
3-term AP: no indices i<j<k with (π_i, π_j, π_k) = (a, a+d, a+2d) or its
reverse, d ≠ 0. Write u ≺ v for "u precedes v in π". Equivalently: on every
3-AP a < b < c inside T, the midpoint b precedes both ends or follows both.
Dyadic blocks: B(m) = (2^m, 2^{m+1}]. B(m) is *C-clean for T* if
|B(m) ∖ T| ≤ C.

For a block (M, 2M] write b_j = M + j and t_i = 2M − i.

**C3 core theorem (Kasel et al., thm:c3core).** For every M ≡ 0 (mod 8),
M ≥ 16, no linear order of (M, 2M] that is AP-free (every 3-AP of the block
has its midpoint first or last among the three) satisfies the three units
t₅ ≺ b₅, t₃ ≺ b₆, t₁₀ ≺ b₃.

Note 2b₅ − t₅ = 2b₆ − t₃ = 15 and 2b₃ − t₁₀ = 16: the units are exactly the
in-block completion constraints coming from the two values 15, 16 placed
early.

## 1. The chart lemma

**Lemma 1 (chart lemma).** Let T be 3-permutable, let q ≥ 1 and c ∈ ℤ, and
suppose α := c + 15q and β := c + 16q both lie in T. Then there are only
finitely many integers M' ≥ 16 with M' ≡ 0 (mod 8) and

    W(M') := { c + q·v : M' < v ≤ 2M' } ⊆ T.

*Proof.* Fix an admissible enumeration π of T. Only finitely many elements
precede α or β in π. For M' ≥ 16 put b'_j = c + q(M'+j), t'_i = c + q(2M'−i);
these are elements of W(M'), and the sets {b'_3, b'_5, b'_6} for distinct M'
are pairwise disjoint (b'_j determines M' given j ∈ {3,5,6}; the three values
for different M' could coincide only if M'₁ + j₁ = M'₂ + j₂ with both M'
≡ 0 mod 8 and j's in {3,5,6} — impossible since |j₁ − j₂| ≤ 3 < 8). Hence for
all but finitely many admissible M', all three of b'_3, b'_5, b'_6 come after
both α and β in π. Suppose, for contradiction, that W(M') ⊆ T for such an M'.

Define a linear order on (M', 2M'] by v ◁ w ⟺ c + qv ≺ c + qw. The map
v ↦ c + qv is affine, so it maps 3-APs of (M', 2M'] to 3-APs of W(M') ⊆ T;
since π has no monotone 3-AP, ◁ is AP-free on (M', 2M'].

Units. Since c + qM' > c + 16q = β (as M' ≥ 16), α and β are smaller than
every element of W(M').
* 2b'_5 − α = c + q(2M' − 5) = t'_5 ∈ W(M') ⊆ T. The triple α < b'_5 < t'_5
  is a 3-AP of T with α ≺ b'_5; AP-freeness of π forbids b'_5 ≺ t'_5, so
  t'_5 ≺ b'_5, i.e. t₅ ◁ b₅.
* 2b'_6 − α = c + q(2M' − 3) = t'_3; same argument: t₃ ◁ b₆.
* 2b'_3 − β = c + q(2M' − 10) = t'_10; same argument with β: t₁₀ ◁ b₃.

So ◁ is an AP-free order of (M', 2M'], M' ≡ 0 (mod 8), M' ≥ 16, satisfying
C3 — contradicting the C3 core theorem. ∎

## 2. Consequences

**Theorem 2 (Case 1, unconditional).** If T has infinitely many C-clean
dyadic blocks for some fixed C ≥ 0, then T is not 3-permutable.

*Proof.* Choose k with 2^k > C and put q = 2^k. For each C-clean block B(m),
the dust D_m = B(m) ∖ T has at most C < q elements, so some residue r_m mod q
contains no element of D_m; then every u ∈ B(m) with u ≡ r_m (mod q) lies in
T. By pigeonhole some r occurs as r_m for infinitely many m; let 𝕄 be that
infinite set of scales.

Attackers. Pick m₁ ∈ 𝕄 with 2^{m₁} ≥ 40q. Since the class r inside B(m₁) is
entirely in T, choose s ≥ 16 with α = r + q(s+15) and β = α + q both in that
class inside B(m₁) (possible because B(m₁) contains ≥ 2^{m₁}/q − 1 ≥ 39
consecutive members of the class). Put c = r + qs; then α = c + 15q,
β = c + 16q ∈ T.

Windows. For m ∈ 𝕄 with 2^m > 4c + 64q, the integers M' with

    c + qM' ≥ 2^m   and   c + 2qM' ≤ 2^{m+1}

form the interval [(2^m − c)/q, (2^m − c/2)/q], of length c/(2q) ≥ s/2 ≥ 8,
so it contains some M' ≡ 0 (mod 8); also M' ≥ (2^m − c)/q ≥ 16. For that M',
W(M') ⊆ (2^m, 2^{m+1}] and every element of W(M') is ≡ c ≡ r (mod q), so
W(M') ⊆ T. Distinct m give distinct M' (the windows lie in disjoint blocks).
This yields infinitely many M' ≡ 0 (mod 8), M' ≥ 16 with W(M') ⊆ T,
contradicting Lemma 1. ∎

In the campaign's assembly (notes/50) Case 1 = "some team has infinitely many
C₀-clean blocks". Theorem 2 closes Case 1 using only thm:c3core: **no
puncture-robustness statement (GAP-N3-GROW / N3-b) and no DIAG-DENSE are
needed.** (Theorem B1₀ is the special case C = 0, k = 0.)

**Corollary 3 (all moduli; replaces the gated Cor. Q-ODD / ASPLIT odd arm).**
Let T be 3-permutable, q ≥ 1, r a residue mod q. Then there are only finitely
many m such that the class section {u ∈ B(m) : u ≡ r (mod q)} is contained
in T up to at most C exceptions, for any fixed C. In particular, in a valid
partition (A, B) of ℤ⁺, for every q and r, both A and B meet the class r mod
q inside B(m) in more than C points, for all sufficiently large m.

*Proof.* Apply the proof of Theorem 2 to the subset: choose k with 2^k > C,
modulus Q = q·2^k; among the 2^k subclasses of r mod q (mod Q) one avoids the
≤ C exceptions in infinitely many of the blocks; then argue verbatim with
modulus Q (the class sections have ≥ 2^m/Q − 1 members, so the attacker and
window steps go through for large m). For the partition statement: if A
contained the class section up to C exceptions in infinitely many blocks,
A would not be 3-permutable; same for B. ∎

**Example (the block-alternating mod-3 lattice, notes/83 §2b).** Minority
team = multiples of 3 in alternate dyadic blocks. The team owning 3ℤ on
infinitely many blocks contains the full class section 0 mod 3 there, so
Corollary 3 (q = 3, C = 0) kills it unconditionally. The campaign listed this
as "a live, structured, arithmetic candidate … killed ONLY by Lemma Q-g …
mod BRIDGE1-AF + GAP-N2-UNIF + N3-GROW".

**Remark (non-dyadic windows).** Lemma 1 does not need dyadic alignment:
T dies as soon as it contains, for infinitely many M' ≡ 0 mod 8, the
progression segment c + q·(M', 2M'] together with the two fixed points
c + 15q, c + 16q. Equivalently: for every pair a < a + q in T (a > 15q
not needed — c may be any integer with all values positive), all but
finitely many of the segments (a − 15q) + q·(M', 2M'] with M' ≡ 0 (mod 8)
meet ℤ⁺ ∖ T.

## 2b. A second route through a Lean-verified gadget

Lopez et al. (draft of 12 Nov 2026, github.com/Alex-lop/erdos-195-197-paper,
§5.2) prove in Lean:

**Theorem I (Lopez et al., [Lean]).** For every M ≥ 8, no order of the
interval [M, 2M+6] without monotone 3-term progressions satisfies the eight
relations 2(M+j) − e ≺ M+j for j = 0,1,2,3 and e = 0,1.

**Lemma 1′.** Let T be 3-permutable and a, a+q ∈ T (q ≥ 1). Then only
finitely many M ≥ 8 satisfy {a + q·i : M ≤ i ≤ 2M+6} ⊆ T.

*Proof.* Same as Lemma 1 with the chart i ↦ a + q·i (anchors i = 0, 1 ↦ a,
a+q). For all but finitely many M the four values a + q(M+j), j ≤ 3, come
after both anchors; for e ∈ {0,1} the anchor rule applied to
(a + qe, a + q(M+j), a + q(2M+2j−e)) — a 3-AP of T whose top lies in the
window since 2j − e ≤ 6 — forces a + q(2M+2j−e) ≺ a + q(M+j). The induced
order on [M, 2M+6] then contradicts Theorem I. ∎

Theorem 2 and Corollary 3 follow from Lemma 1′ exactly as from Lemma 1, now
without any residue condition on M: with the attacker pair α, α+q chosen in
the dust-free class r (α ≡ r mod q, α ≥ 8q), each later block B(m) of the
family contains the window α + q·[M, 2M+6] for any integer M in
((2^m − α)/q, (2^{m+1} − α − 6q)/(2q)], an interval of length (α − 6q)/(2q)
≥ 1. So the Case-1 kill can rest either on thm:c3core (hand proof, audited,
externally reviewed) or on Lopez's Theorem I (Lean kernel).

Fidelity check against the Lean statement (Challenge.lean, `Erdos197Interval.gadget`): it quantifies
over an injective ranking σ on Icc M (2M+6), assumes the midpoint condition for 3-APs with
endpoints in the interval, and concludes that not all eight relations σ(2(M+j) − a) < σ(M+j) hold;
the anchors 0, 1 do not occur. Taking σ(i) := position of a + q·i in π meets every hypothesis.

Credit: Lemma 1/1′ for q = 1 is Lopez's Corollary I, and their tower theorem R* already uses the
gadget rescaled to a pair (u, u+d), so the difference-q chart itself is implicit there. What is new
here is the residue-class dodge for bounded dust (Theorem 2, Corollary 3) and its effect on the
Kasel ledger.

Relation to that draft: its Corollary I ("a permutable set with two
consecutive elements v, v+1 contains only finitely many intervals
[P, 2P − v + 6]") is the case q = 1, and §5.6 there names as the missing tool
"a version of Theorem I that tolerates a few missing points in the interval".
Theorem 2 / Corollary 3 supply exactly that for any BOUNDED number of missing
points (choose the dust-free residue class of a modulus 2^k > C). Diffuse
colourings (unbounded dust in every class section) remain untouched.

## 2c. The general principle (remark, not a theorem)

The proofs above use two facts about a gadget: (i) it is a FINITE statement about one window whose
only link to the rest of the set is through two anchors placed earlier; (ii) its configurations
form an affine-invariant family. Any such gadget — e.g. Lopez's Gadget P / Gadget F (anchor pair
a, a+1 plus a moving pair c′, c′+1 and an interval of ratio about 3/2) — transfers verbatim
along a chart x = α + q·i. So each fixed-anchor gadget kill "S contains infinitely many
configurations of shape K" upgrades to "S contains infinitely many configurations of shape K
inside one residue class mod q, with the anchors in that class", and then, by the residue dodge
(modulus 2^k > C), to "S contains infinitely many windows of the size K needs, each missing at
most C points". The window-size bookkeeping must be redone gadget by gadget (as done for
Theorem 2 with Lemma 1 and Lemma 1′); it is not checked here for Gadgets P/F.

What the principle cannot do: tolerate dust whose size grows with the scale. The anchors must be
fixed (finitely many positions), which forces a fixed modulus q, and with unbounded dust every
class mod q eventually carries dust in every window. That is exactly Case 2.

## 3. Effect on the campaign ledger (notes/50 node names)

| node (notes/50) | previous tag | with Lemma 1 |
|---|---|---|
| Theorem B1 (Case 1: a team with ∞ many C₀-clean blocks dies) | PROVED mod (H1′) = C3(p) + GAP-N3-GROW | **unconditional** (Theorem 2; uses only thm:c3core) |
| GAP-N3-GROW (N3-b) | open, Case-1 residual | **no longer needed** anywhere in the NO-assembly: its three uses (Case 1; ALT-DEAD's off-class bounded-dust gate, notes/50 line 244; the Q-ODD gate "N3-GROW at C = 2") are all replaced by Theorem 2 / Corollary 3 |
| Cor. Q-ODD / Cor. ASPLIT odd arm (notes/83) | mod BRIDGE1-AF + GAP-N2-UNIF + N3-GROW@C=2 | **unconditional** (Corollary 3, any modulus, any bounded dust) |
| block-alternating mod-3 lattice (notes/83 §2b) | live; "killed only by Lemma Q-g = Cor. Q-ODD [gated]" | **dead** |
| Case 2 (GAP-N6a sub-pool, GAP-AFFORD′) | open | unchanged |

So the conditional NO-architecture now rests on Case 2 alone.

## 4. What this does and does not do

* Removes GAP-N3-GROW from the Case-1 chain, and the Q-ODD gates from the
  chart corollaries; kills every coloring in which some team owns, up to
  bounded dust, a residue-class section (any modulus) at infinitely many
  scales.
* Does NOT touch Case 2 (both teams' dust unbounded in every chart): there the
  campaign's remaining hypotheses (GAP-N6a sub-pool, GAP-AFFORD′) stand.

## 5. Machine sanity checks (scripts in this directory)

* chartcheck.py: in ORIGINAL coordinates, AP-freeness on W(M') plus the three
  transported units is UNSAT for (c,q,M') = (33,2,48), (65,4,24), (133,8,16),
  (17,1,40), (18,1,32) — consistent with Lemma 1 (and with thm:c3core).
* chartcheck2.py: chart form of Lopez et al. Theorem I (anchors a, a+q; window a+q·[M,2M+6]; eight
  anchor relations) is UNSAT for ten (a,q,M) triples with q up to 8 — consistent with Lemma 1′.
* windowcheck.py: the window arithmetic of Theorem 2 (existence of M' ≡ 0 mod 8, containment in the
  dust-free class section of B(m), M' ≥ 16, window above the attackers) brute-forced on 27,000
  random instances (q up to 64), 0 failures.
