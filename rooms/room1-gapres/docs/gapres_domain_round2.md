# GAP-RES domain, round 2: the strips D misses, uniform N₀, H-LAT check, scope

Notation as in STATUS §3: x = q/N, y = g/N, p = q + g. A = M + 15, so p/N ≤ 1/2 + 15/N (even family) or
1/2 + 7.5/N (odd family).

## 1. What the full GAP-RES domain is asymptotically

notes/84 §0: F(N, A) has attackers 0 ≤ q < p ≤ A. In ratio coordinates, the limit domain is the closed triangle
T = {x ≥ 0, y ≥ 0, x + y ≤ 1/2}. COR (Theorem S1, every N) removes 7x + 10y ≤ 2.

D = {0.001 < x, x + y < 0.47} minus COR misses two strips:

* (a) the column 0 ≤ x ≤ 0.001, which contains q = 0 and every constant q;
* (b) the band 0.47 ≤ x + y ≤ 1/2.

## 2. Is ODD-KILL expected on the strips? (notes/84 §3)

notes/84 §3 lists what remains of ODD-KILL at the audited scales:

1. the deep corner q > (N − 24 − g)/3;
2. the E1 attacker columns 2p > N − 7;
3. the high wing 5g − q > N;
4. the odd STALL corner q ≥ M − 8.

Kasel's §3 says every pair in 1–3 is "odd-dead". He calls them uncovered only because his closure walk
fragment has no certificates there. The STALL pairs (4) are closure-alive but SAT-dead at all 8 audited scales.

So in this band ODD-KILL is expected to be TRUE asymptotically. In ratio coordinates:

* E1 = {x + y > 1/2 − 3.5/N}, a band of width O(1/N) under the line x + y = 1/2;
* STALL corner = a neighbourhood of (1/2, 0), since g ≤ A − q ≤ 23.

Relation to R8 (small-N alive odd-gap pairs, all with p ≥ 0.76N):

* Those pairs exist only because, for tiny N, A = M + 15 lets p/N reach far above 1/2 (0.83–0.86 at N = 40–42).
  There 2a + p ≤ N leaves only a handful of fan units (a ≤ (N − p)/2 ≤ 4).
* In ratio terms they sit in the overhang 1/2 < x + y ≤ A/N. That overhang shrinks like 15/N, and from N = 44 on
  (even) / N = 29 on (odd) there are no alive odd-gap pairs at all in the checked range up to N ≈ 140.
* The asymptotic band (b) is the limit of the E1 region, not of these tiny-window survivors.
* SAT data at M = 48, 56: every odd-gap pair with 0.43 N ≤ p ≤ 0.65 N is dead, which is well beyond A.

## 3. Covering the strips (asymptotic mode)

Tiles, in `asymfill.py`:

* strip (b): diagonal tiles of width 0.03 along x + y ∈ [0.462, 0.51];
* the STALL corner: free-g tiles x ∈ [0.45, 0.515], g < 0.011N;
* strip (a): free-q tiles 0 ≤ q < 0.003N stacked in y ∈ [0.18, 0.545].

Every proof is a parametric (asymptotic) proof. One in 40 also gets a certificate checked by the independent
checker.

STALL corner: in asymptotic mode, free-g cells at x ∈ [0.47, 0.515] prove 21 of 24 sampled residues outright.
The rest fall to splitting. This prover is not a closure prover: it is SAT on the ladder abstraction, with
transitivity, flood/zigzag and the quarter lemma. So Kasel's "closure-alive" obstruction does not apply, and the
stop criterion was not triggered.

Results: see STATUS R11 (filled in at the end of the run).

## 4. H-LAT: do the halved pairs stay inside the ODD-KILL region?

Lemma PURE (notes/77 §3.1, notes/84 §4) maps a class-ε pure subsystem of (q, p; N) isomorphically onto the fan
system of

    q̂ = (q − ε)/2,  p̂ = (p − ε)/2,  ĝ = g/2,  N̂ ∈ {⌊N/2⌋, (N + 1)/2}.

To show "alive ⇒ 8 | g" one halves j = v₂(g) ∈ {1, 2} times, then applies ODD-KILL to the odd-gap image (j = 0 is
ODD-KILL itself). So at most two halvings are needed. The "three levels" in notes/84 §0 count the levels
j = 0, 1, 2.

Ratio drift. Let x̂ = q̂/N̂ and ŷ = ĝ/N̂. Since N̂ ≥ (N − 1)/2:

    |x̂ − x| ≤ (2 + x)/(N − 1),   |ŷ − y| ≤ 2y/(N − 1).

After two halvings, at window N/4 or more, the total drift is at most about 7/N in each coordinate. And
p̂/N̂ ≤ p/N + O(1/N).

Kasel needs the low zone 3q + g ≤ N − 100, 2p ≤ N − 32 because his region law R(N) carries absolute constants
(3q + g ≤ N − 24, 2p ≤ N − 7). Those budgets halve with the window, so they must start large.

Our ODD-KILL region is a ratio region covered by open cells. What we need instead is:

* (L) a Lebesgue margin δ > 0: every point within ratio distance δ of the target set K lies in some covering cell
  at distance ≥ δ from that cell's boundary;
* N/4 ≥ N₀(δ).

Precise statement. Let K be compact and suppose the δ-neighbourhood of K, intersected with T and with the
complement of COR, is covered with uniform threshold N₀. Then for N ≥ max(4 N₀ + 3, 14/δ), every alive pair
with ratio in K has 8 | g.

A halved pair that lands in COR is dead by Theorem S1, which holds for all N. A halved pair that lands in the
overhang x + y ∈ (1/2, 1/2 + O(1/N)] is covered as long as the cover extends past the line x + y = 1/2. The strip
tiles reach 0.51; the coverage check demands 0.505.

Consequences for what is proved now:

* With D only: H-LAT holds on {points of D at ratio distance > 7/N + δ from the lines x = 0.001 and
  x + y = 0.47}. The COR side needs no collar. The bound is N ≥ 4 N₀ + 3.
* Once the strips (a), (b) are covered with a margin, H-LAT holds on all of T minus COR for N ≥ max(4N₀ + 3, 14/δ).
  A smaller low zone is NOT needed.
* What the asymptotic argument does not give: any statement for N < 4 N₀.

## 5. Uniform N₀ (method; computation status in STATUS R12)

A cell proof with threshold S holds at t iff t − S · Σ(non-free rays) ∈ cone(rays). All rays have u-coordinate
s = 200, so cone(rays) = {u (1, 2x, 2y) : (x, y) ∈ cell}. The condition at a ratio point becomes u ≥ u₀(x, y),
where (a, b, c, d) are the effective rounded cell bounds:

* 4 non-free rays: u₀ = 2Ss · max((b − a)/min(x − a, b − x), (d − c)/min(y − c, d − y));
* free g:          u₀ = max(Ss (b − a)/min(x − a, b − x), 2Ss d/(d − y));
* free q:          u₀ = max(2Ss b/(b − x), Ss (d − c)/min(y − c, d − y)).

Each u₀ is convex on the open cell, so its maximum over a convex polygon sits at a vertex. N = 16u + 2r_M + 15
(odd) or 16u + 2r_M (even), so N ≥ 16 u₀ + 29 suffices.

`n0calc.py` takes, for each residue:

* the elementary pieces cut by all cell edges, clipped to the domain polygon;
* for each piece, the best cell containing the piece's bounding box strictly inside (value = max over the box
  corners, an upper bound);
* otherwise, a bisection of the piece.

The output is a rigorous upper bound on the uniform N₀, given every (cell, residue) threshold S.

Obstacle found: 34,800 proofs added in the strip / whole-domain / patch runs were stored without S
(state entry '?'). Their S must be recomputed by re-running the prover (`ssweep.py`, about 10 core-hours).
Until then, n0calc can bound N₀ only on the part covered by S-known cells.

## 6. Scope inside GAP-N6a (notes/50 §2a row, notes/77 §7)

See STATUS §7 for the table.
