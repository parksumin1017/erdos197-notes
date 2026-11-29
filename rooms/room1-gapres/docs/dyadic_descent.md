# Dyadic descent: alive pairs must have gaps divisible by a power of two that grows like N

*Partial, unrefereed, machine-assisted (Claude, for the repository owner). Conditional on the certified
ODD-KILL cones of `hlat_note.md`.*

## Statement

Let 𝒞 be the set of ratio points (x, y) = (q/N, g/N) lying at distance ≥ δ = 0.005 inside cells on which
ODD-KILL is proved for windows of **both** parities, for all window lengths ≥ N₀(cell).

**Theorem (dyadic descent).** Let (q, p) be an attacker pair on the window [1, N] with gap g = 2ᵏ·o, where o
is odd. Suppose (q/N, g/N) ∈ 𝒞 and N/2ᵏ ≥ max(N₀, 2/δ) + 2. Then ThFG(q, p; N) is inconsistent; the pair
is dead.

*Proof.* Set (q₀, p₀, N₀′) = (q, p, N). For j < k the gap 2^{k−j}·o is even, so q_j ≡ p_j (mod 2), and Lemma
PURE (Kasel, notes/77 §3.1) gives a subsystem isomorphic to ThFG(q_{j+1}, p_{j+1}; N_{j+1}) with
q_{j+1} = (q_j − ε_j)/2, p_{j+1} = (p_j − ε_j)/2 and N_{j+1} ∈ {⌊N_j/2⌋, (N_j + 1)/2}. After k steps the gap
is o, which is odd, and N_k ≥ N/2ᵏ − 1. Each step changes q_j/N_j and g_j/N_j by at most 1/N_{j+1}, so the
total drift is ≤ Σ_j 1/N_j ≤ 2/N_k ≤ δ. Hence (q_k/N_k, o/N_k) lies in a cell where ODD-KILL is proved, at
a window length N_k ≥ N₀ of whichever parity occurs, and ThFG(q_k, p_k; N_k) is inconsistent. By the
isomorphisms this is an inconsistent subsystem of ThFG(q, p; N). ∎

**Corollary.** On 𝒞, every alive pair satisfies 2^{v₂(g)} > N/(N₀ + 2). In particular, for windows tending to
infinity, the gaps of alive pairs in 𝒞 are divisible by powers of two that grow linearly in N. Since
g ≤ 0.47N, the odd part o = g/2^{v₂(g)} is < 0.47(N₀ + 2), so only finitely many "dyadic rays"
g = o·2ᵏ survive.

This strictly contains H-LAT on 𝒞 (the case k ≤ 2: alive ⇒ 8 | g) and goes much further. Every fixed gap,
for example the resonance lines g ∈ {40, 48, 56}, is dead for all large N at every ratio point of 𝒞.

## Explicit constants

N₀(cell) follows from the certified threshold S: a point of the cone must have every large-ray coefficient
≥ S, so u ≥ (#large rays)·S·(ray length) and N = 16u + c. Over the 200 proved cells, the median is
N₀ ≈ 2.9·10⁴, the 90% quantile 9.6·10⁴ and the maximum 2.7·10⁵. These are conservative; the representation
condition is far stronger than what the comparisons actually need.

## Comparison with concrete data (SAT, all pairs with 8 | g, p ≤ M + 15)

| M | N | alive gaps (count of alive pairs) | max N/2^{v₂(g)} over alive pairs |
|---|---|---|---|
| 48 | 111 | 8 (8), 16 (17), 24 (8), 32 (32), 40 (1), 48 (16), 56 (8) | ≈ 13.9 (g = 8, 24, 40, 56) |
| 64 | 143 | 16 (2), 32 (33), 48 (17), 64 (16) | ≈ 8.9 (g = 16, 48) |
| 96 | 207 | 16 (1), 32 (33), 48 (1), 64 (48), 96 (16) | ≈ 12.9 (g = 16, 48) |

Gaps with small 2-adic part disappear as M grows: 8, 24, 40 and 56 are alive at M = 48 and gone at M = 64;
at M = 96 the alive gaps are dominated by 32, 64 and 96.
Every alive pair has a small final window N/2^{v₂(g)} (≤ 14). This is the shape the theorem predicts, with a
much smaller effective constant than our certified N₀.

**Conjecture (sharp dyadic law).** There is an absolute constant c (≈ 15) such that every alive pair satisfies
N/2^{v₂(g)} < c.

## Where alive pairs with small 2-adic part could still live

They can live only outside 𝒞: in the holes of the coverage map, which include the band x ≈ 0.34–0.44 near
y ≈ 0 for odd N (Kasel's "scaled zone" q ≳ 2M/3 lies at x ≈ 1/3), in the high wing, or in the E1 columns.
Closing those holes would prove the dyadic law everywhere and reduce the alive set to the finitely many
dyadic rays.

## Update (2026-11-29 morning): the scaled-zone band is closed

The band x = q/N ∈ [0.34, 0.44], y = g/N ∈ [0, 0.03] (Kasel's "scaled zone" q ≳ 2M/3 near small gaps) was the
main hole of the coverage. It is now **fully covered for both window parities**: 120/120 grid points, all 256
residue classes each.

How it was closed:
* Narrow cells. x-width 0.012–0.022 with overlap; the free g-cell is split into a free part y ∈ [0, 0.004 or
  0.006] and a non-free part above it.
* A diagnosis. The job runner's 8 s per-run limit was rejecting proofs that need about 15 s near x ≈ 0.43.
  With a 60–90 s limit they all go through.
* A geometry bug in the hole filler (adjacent y-cells left 0.001-wide gaps) was found and fixed.

Concretely, all odd small-gap pairs in the band are dead at M = 48 (72 pairs) and at M = 80 (114 pairs), so
these were prover limitations, not exceptions.

Consequence: the dyadic-descent theorem now applies in the scaled zone. For large N, an alive pair there must
have 2^{v₂(g)} > N/(N₀ + 2). In particular, the resonance lines g ∈ {40, 48, 56} that Kasel lists in the
scaled zone are dead for all large N at every ratio point of the band.

Global numbers after this step: ODD-KILL 91.0 % (odd N) and 85.5 % (even N); **H-LAT / dyadic-descent region
84.7 %** of the open region (all residues per point).

Certification of the hardest band cell (x ∈ [0.430, 0.442], free g ≤ 0.004N, odd N): 6 sample residues,
certificates of about 0.27–0.44 million justifications each, **6/6 verified** by the independent checker,
checker thresholds S ∈ [9/16, 15/8]. The remaining band cells are not yet certified; batch certification of
cells this large takes minutes per residue in the Python checker.

## Update: the two g > q strips closed (both parities)

Two prover changes:

* **Priority point selection** (`ladder3.SMART`). The old clean-up kept a point only if it lay eventually
  above the previous point in a fixed list, which in wide cones dropped exactly the points that take part in
  anchor relations. The new selection keeps the anchor-related points first, then every other seed point whose
  order against every kept point is decided strictly on the whole cone. Soundness is unchanged: it only
  chooses which named points enter the clause set, and every clause still carries its justification.
* **Half-step g seeds**. Seeds are α·N + β·q + γ·g with γ ∈ {−1, −½, 0, ½, 1, 3/2, 2} (previously integers only).

With both on, cells of width 0.04 prove in about 1–2 s per residue, so the strips are tiled with wide cells
instead of many narrow ones (`tilefill.py`).

* Box x ∈ [0.05, 0.17], y ∈ [0.10, 0.29], odd N: 174 hole points, 18 tiles, 3,326 runs, **0 failures**.
* Same box, even N: 210 hole points, 20 tiles, 4,481 runs, **0 failures**.

After merging, `holecount.py` reports 0 hole points in the box for both parities. Spot checks show the same
seeds also prove the high-wing corner (x ≲ 0.06, y ≈ 0.39–0.44) and the (0.34–0.37, 0.10–0.13) pocket;
whole-domain tiling of the remaining holes is running.

## Update: full coverage of the target domain, checked exactly

Domain D = { 0.001 < q/N < 0.47, 0 ≤ g/N < 0.47 − q/N } minus Kasel's COR (7q + 10g ≤ 2N).

* Whole-domain tiling with 0.03 tiles (`tilefill.py`). Odd N: 69 hole points, 17 tiles. Even N: 236 hole
  points, 40 tiles. Every tile proved all of its residues, apart from one tile at the domain edge that was
  re-proved on subtiles.
* A grid check is only a necessary condition, so it is replaced by **`exactcover.py`**. For each residue, the
  edges of the proved open rectangles cut the plane into elementary pieces (open rectangles, open edge segments,
  vertices). Coverage is constant on each piece, and every piece whose bounding box meets D must be covered.
  This exact check found seams the grid had missed. They were lines where two cells abut exactly (for example
  x = 0.428 and x = 0.441 among the small-g band cells) and slivers 0.0005–0.006 wide. They were closed with
  overlapping patch cells (`patchfill.py`): 7 patches for odd N, 13 for even N, **0 failures**.
* Result: **`exactcover.py`: 0 uncovered pieces for all 256 residues, for odd N and for even N.** On the grid
  summary (`hlatcover.py`), ODD-KILL 100 % / 100 %, so the H-LAT region (both parities) is 100 % of D (was 84.7 %).
* Soundness check of the new point selection: clauses emitted by the smart prover are evaluated on genuine
  orders of five alive pairs at M = 48 (two in the high wing): 130,188 evaluable clauses, **0 violated**
  (`modelcheck_smart.log`).

What this does and does not give:

* On D, every odd-gap pair is dead and every alive pair has 8 | g, for N at least each cell's validity
  threshold. Hence the dyadic-descent theorem applies on all of D.
* Not covered here: q < 0.001 N and p = q + g ≥ 0.47 N; small N below the per-cell thresholds; and the
  cells added in this step are not yet certified with DRUP certificates (earlier batches: 964/968 verified,
  0 rejected). These are the remaining obligations before this can be cited as a theorem.

## Update: thresholds, the bounded-N mode, and small N

**Certificate batch (stopped by decision).** 1,683 of the 25,352 new (cell, residue) proofs were regenerated with
certificates and checked: 1,683 OK, 0 rejected. The RUP step now runs in `rupc` (a C port of `rup_check.py`,
same algorithm). Cross-validation against the Python checker: 36/36 agreeing on corrupted certificates and
400/400 on random CNFs with mutated proofs (94 accept, 306 reject).

**The asymptotic thresholds are large.** The apex threshold S of a cell proof means N ≥ 2–5 × 10⁴ at the cell
centre and 1.8–3.4 × 10⁵ near its edges. A per-form ("sharp") computation removes the edge blow-up, but it
still leaves N ≈ 3 × 10³–2 × 10⁴. So "D covered 100 %" means: for N beyond roughly 10⁴.

**Bounded-N mode (`boundedregion.py`).** On the region {t ∈ cone, u(t) ≥ u₁}, a linear form is ≥ 0 iff its
linear part is ≥ 0 on every ray and it is ≥ 0 at the vertices with u = u₁. The prover uses this exact test, so
one proof covers **every N ≥ N₁** (u₁ = 25: N ≥ 400 for even N, N ≥ 415 for odd N), with no asymptotic
threshold. Supporting checks:

* The independent checker has the same semantics. It accepts these certificates and rejects a certificate whose
  claimed bound was lowered.
* Model check on genuine alive orders at M = 48: 0 violations.
* Sampled certificates in the tiling run: 332/332 OK.
* With 0.08 tiles, 15/16 random (cell, residue) samples prove.

**D\* tiling in bounded mode (in progress).** D* = {x ≥ 0, x + y < 0.54} minus COR. The cap 0.54 is needed
because A = M + 15 gives p/N up to 1/2 + 15/N. The x = 0 column uses free-q cells.

* After 11 of 48 tiles per parity: about 6,500 proofs per parity.
* Every failure so far lies in the wedge x ≤ 0.15, y ≥ 0.325 (q small, g large: the high wing at moderate N).
  There even 0.025 cells prove only about half of the residues.

**Small N, exhaustive SAT (`smalln.py`, incremental per window).**

* Odd windows N = 15..139 and even windows N = 4..140: 79,717 odd-gap pairs outside COR.
* **Alive odd-gap pairs exist for N ≤ 27 (odd family) and N ≤ 42 (even family).** Each of them has p ≥ 0.76 N,
  and each was brute-force verified as a genuine order. So ODD-KILL is false in tiny windows.
* No alive odd-gap pair occurs for N = 29..139 (odd) or N = 44..140 (even).

**What is open after this step.**

* N ∈ [141, 400) in general.
* The high-wing wedge for moderate N (the bounded mode does not prove it yet; SAT is too expensive there).
* The remaining bounded-mode tiles.
