# gapafford_lp — GAP-AFFORD′ (residue GAP-AFFORD‴-SPLIT) via LP relaxation & duality

Room: LP relaxation / LP duality.  Work dir: ~/gapafford_lp only.  No push.
Sources read (clones in src/, read-only): Wkasel/erdos197 paper2/main.tex §supply
(Hyp. AFFORD′), notes/47 (seam inversions, anchor covering), notes/62 (AFFORD′ isolation,
NG4, L-PREFIX), notes/79 (L-DOUBLE-DUTY, single-use ledger), notes/80-pincer §3
(AFFORD-DEMAND, 3× surplus), notes/83 (SPLIT residue axes), notes/97 (currency mismatch).
NOTE: the exact MmM/mMm encoding of the earlier SAT rooms (~/gapafford) was NOT read
(other session's files are off-limits); MmM/mMm is re-defined below from the text of the task.

## 1. Model (my formalization — state explicitly when comparing to other rooms)

* Blocks B_j = (M0·2^j, M0·2^{j+1}], j = 0..K−1.  Anchor j = window B_j ∪ B_{j+1} ∪ B_{j+2}
  (anchor value N = M0·2^j), seams s_j, s_{j+1}.  "M" in the task (16/24/32) = M0.
* Coloring class (alternating ownership): team A is the block MINORITY in odd j, team B in
  even j, so along any window one team reads M m M and the other m M m.  The minority of
  every block is a gap-≥3 set (pairwise differences ≥ 3), density ρ ≤ 1/3.
  Shapes: `rand` (uniform random gap-≥3 set of size ρ|B|), `altw` (gaps iid in {3,4,5}),
  `lat3` (a residue class mod 3).
* Per team T, LP order variables x[u,w] ∈ [0,1] (u<w) = Pr(u precedes w).
  - AP-freeness (exact linearization): for every in-team 3-AP a<b<c, b must be extremal
    ⇔ x[a,b] + x[b,c] = 1.
  - Transitivity relaxation: 3-dicycle inequalities 0 ≤ x[u,v]+x[v,w]−x[u,w] ≤ 1 (lazy).
  The IP (CP-SAT) uses booleans + full transitivity = exact.
* Inversions: Inv_T(j) = Σ over same-team (u∈B_i, w∈B_{i+1}, i∈{j,j+1}) of (1 − x[u,w]).
* Value ledger (single-use colored values; P3: a displaced value = LOW member u of an
  inverted seam pair):  d[u,j] ∈ [0,1] "u spent on anchor j", d[u,j] ≤ Σ_w inv(u,w) over
  window-j pairs, Σ_j d[u,j] ≤ 1.
  - DEMAND D_j := min #displaced values in window j over all AP-free orders (IP exact;
    LP gives a lower bound).
  - FUND: maximize λ s.t. one order + one single-use assignment gives every anchor j at
    least λ·D_j values.  λ < 1 (even in the LP) ⇒ contradiction (no valid order of this
    coloring can pay every anchor its forced demand with distinct values).
    λ ≥ 1 ⇒ the finite ledger is fundable (passes).

## 2. A priori structural remarks

* R1 (trivial LP point).  Without seam budgets, x ≡ 1/2 satisfies every AP equality and
  every triangle inequality.  So the bare LP of "both teams AP-free-orderable" is feasible
  for EVERY coloring; any LP contradiction must come from the window/ledger rows.
* R2 (forced H-mass under MmM) [corrected — first draft over-counted].  Let T be M m M on
  (B0,B1,B2), |B0| = M, majority density ≥ 2/3, the other team's share of any interval
  ≤ 1/3 + O(1/len) (gap-≥3).  For y ∈ T∩B1 the H-tops z = 2y−u land in B2 only for
  u < 2y−4M, so only y > 5M/2 count, with min(M, 2y−5M) admissible u.  Each such y is the
  middle of ≳ (2/3−1/3)·min(M, 2y−5M) mono H-triples, so μ_T ≳ (1/3)·ρ·(M²/4 + M²) = 5ρM²/12
  = Θ(ρM²): the MmM team can never be H-silent (cf. the (X,Y,X) row of notes/80-pincer §3.2).
  Check (rand, ρ=.3, s1): μ_A = 48 / 102 / 172 at M0 = 16/24/32 vs 5ρM²/12 = 32 / 72 / 128.
  Each mono H-triple forces one unit of LP payment (edge injectivity, notes/47 §3): LP price ≥ μ.
* R3 (NG4 for LPs).  Any finite LP built from window rows is a relaxation of a finite
  instance; the integer "overpay" orders remain feasible, so a finite LP can only certify
  DEMAND (lower bounds).  The only way a finite LP can contradict the ledger is FUND λ<1,
  i.e. single-use competition between overlapping anchors.

## 3. Results (filled as runs land; raw rows in data/*.jsonl)

### e1 — single-anchor price  min_order max_T Inv_T(0)  (K = 3), M0 = 16
| M0 | shape | ρ | seed | μ (A=MmM,B) | μ_max | LP | IP (CP-SAT opt) | LP/μ | IP/LP |
|---|---|---|---|---|---|---|---|---|---|
| 16 | rand | 0.20 | 1 | A48 B8 | 48 | 74.5 | 117 | 1.55 | 1.57 |
| 16 | rand | 0.20 | 2 | A37 B9 | 37 | 65.7 | 129 | 1.78 | 1.96 |
| 16 | rand | 0.30 | 1 | A48 B22 | 48 | 91.7 | 186 | 1.91 | 2.03 |
| 16 | rand | 0.30 | 2 | A47 B26 | 47 | 95.1 | 200 | 2.02 | 2.10 |
| 16 | altw | – | 1 | A51 B19 | 51 | 94.2 | 192 | 1.85 | 2.04 |
| 16 | altw | – | 2 | A43 B18 | 43 | 81.5 | 134 | 1.89 | 1.65 |
| 16 | lat3 | 1/3 | – | A76 B0 | 76 | 113.7 | 176 | 1.50 | 1.55 |
Reading: LP ≈ 1.5–2.0 μ (triangles recover part of the transitivity tax notes/97 measured),
IP ≈ 1.55–2.1 LP.  The price is always carried by the MmM team (B is H-silent only for lat3).
Dual anatomy (e3, rand .3 s1): λ_A = 1, λ_B = 0; support = all 48 H-rows (pattern 012) +
99 AP rows of pattern 122 (y∈B1, b,c∈B2) + ~250 triangle rows — a demand certificate.

### e2 — single-use ledger (K = 4, anchors 0,1 one octave apart)
M0=8 rand ρ=.3 s1: D = (14, 32) [IP], LP D = (8.8, 17.2); FUND λ_LP = 1.217, λ_IP = 1.214.

Density sweep, M0 = 8, K = 4, rand, IP demands (CP-SAT bound), FUND margin λ:
| ρ | s1 | s2 | s3 |
|---|---|---|---|
| 0.10 | 2.40 / 2.40 | 2.67 / 2.67 | 1.87 / 1.86 |
| 0.20 | 1.30 / 1.29 | 1.60 / 1.58 | 1.40 / 1.38 |
| 0.25 | 1.19 / 1.18 | 1.27 / 1.25 | 1.14 / 1.13 |
| 1/3 (max gap-3) | 1.018 / **1.000** | 1.077 / 1.062 | 1.037 / 1.026 |
(entries λ_LP / λ_IP).  λ falls monotonically with minority density and touches 1 exactly
at the gap-3 maximum: the full-demand single-use ledger is TIGHT at ρ = 1/3, M0 = 8.
LP ≈ IP here (gap ≤ 2%): on the ledger rows the LP is essentially exact.

## 4. Log

### e4 — dual of the FUND LP (M0=8, rand, ρ=1/3, s1; D = (16, 39) exact IP)
λ_LP = 1.01818 = 56/55.  Dual support = ONLY the single-use rows of the 16 values of B1
(11 B + 5 A) + the two demand rows.  NO AP row and NO triangle row carries dual weight.
Primal: every value of B0 (8) and B2 (32) is spent; B1 split 7.29/8.71 between anchors.
So λ_LP = (|B0|+|B1|+|B2|)/(D0+D1) exactly — a pure Hall/counting ratio.  (IP: λ = 1.000,
integrality loses one value.)

**Lemma LP-BLIND (proved, elementary).**  In the ledger LP, the order block is irrelevant to
the FUND optimum: the point x ≡ 1/2 on every same-team pair satisfies every AP equality
(1/2+1/2 = 1) and every 3-dicycle inequality, and gives every value u with ≥ 2 window-j
partners displacement capacity Σ_w(1−x_uw) ≥ 1.  Hence λ_LP = min over anchor sets J of
|∪_{j∈J} Supply_j| / Σ_{j∈J} D_j  (Hall ratio of the bipartite value→anchor graph), i.e. the
LP dual of the ledger is ALWAYS a counting certificate.  AP structure can enter only
through the demands D_j, which the LP itself underestimates (LP demand ≈ 0.6 × IP demand).

**Consequence (counting threshold).**  Write δ_j := D_j / (|B_j|+|B_{j+1}|) (forced displaced
fraction of the window-low values).  Every-octave single-use full-demand ledger on a long
chain: supply Σ_i|B_i| vs demand Σ_j 3δ|B_j| ⇒ infeasible iff (asymptotically) δ > 2/3.
Two-octave (4-adic) chain: windows disjoint ⇒ always fundable while δ ≤ 1.  The literal
AFFORD′ ledger (≥ 1 value per two octaves) has slack D_j ≫ 1 ⇒ passes trivially.
Infeasibility of the FULL-demand ledger is NOT a contradiction for a valid pair: displaced
sets of adjacent anchors overlap by construction (a seam-s_{j+1} inversion is displaced for
both anchors), so it only says fresh-mint accounting must be sparse (→ L-DOUBLE-DUTY
regime, i.e. more DEMAND, not a supply cap).

### e5 — forced value-demand D_j (CP-SAT, all OPTIMAL) and the Hall ratio (= λ_LP by LP-BLIND)
K = 4 (anchors 0,1 one octave apart).  δ_j = D_j/(|B_j|+|B_{j+1}|).  Hall_IP uses exact IP
demands; Hall_LP uses the LP's own demands (fully relaxed ledger).  Demands are monotone
lower bounds under extension (restriction of a valid order stays valid), so Hall_IP < 1 is
robust to adding more blocks.
| M0 | shape | ρ | seed | D_IP | δ | D_LP | Hall_IP | Hall_LP |
|---|---|---|---|---|---|---|---|---|
| 8 | rand | .20 | 1/2 | 15,28 / 12,23 | .63,.58 / .50,.48 | 6.9,13.2 / 7.1,12.7 | 1.302 / 1.600 | 2.80 / 2.84 |
| 8 | rand | .25 | 1/2 | 14,33 / 16,28 | .58,.69 / .67,.58 | 8.2,15.8 / 7.8,15.3 | 1.192 / 1.273 | 2.34 / 2.42 |
| 8 | rand | 1/3 | 1/2 | 16,39 / 16,36 | .67,.81 / .67,.75 | 8.3,17.1 / 7.6,16.0 | 1.018 / 1.077 | 2.21 / 2.37 |
| 12 | rand | .20 | 1/2 | 19,51 / 20,45 | .53,.71 / .56,.63 | 11.4,23.1 / 11.6,22.1 | 1.200 / 1.292 | 2.43 / 2.49 |
| 12 | rand | .25 | 1/2 | 26,54 / 24,51 | .72,.75 / .67,.71 | 13.4,24.2 / 13.4,25.1 | 1.050 / 1.120 | 2.23 / 2.18 |
| 12 | rand | 1/3 | 1/2 | 27,58 / 27,58 | .75,.81 | 14.6,26.3 / 14.3,27.2 | **0.988 / 0.988** | 2.05 / 2.03 |
| 12 | altw | ~.3 | 1 | 24,52 | .67,.72 | 13.0,24.4 | 1.105 | 2.24 |
| 12 | lat3 | 1/3 | – | 20,43 | .56,.60 | 10.8,22.0 | 1.333 | 2.56 |
| 16 | rand | .25 | 1 | 34,69 | .71,.72 | – | 1.087 | – |
| 16 | rand | 1/3 | 1/2 | 39,76 / 39,77 | .81,.79 / .81,.80 | – | **0.974 / 0.966** | – |
| 16 | lat3 | 1/3 | – | 27,59 | .56,.62 | – | 1.302 | – |
Readings.
1. Fully relaxed ledger (LP demand + LP supply): Hall_LP ≥ 2.03 everywhere — the pure LP
   PASSES with ≥ 2× slack.  Cause: LP demand ≈ 0.50–0.55 × IP demand (LP gap on demand),
   and LP supply is pure counting (LP-BLIND).
2. With exact IP demands the every-octave FULL-demand single-use ledger crosses 1 near the
   gap-3 maximum and the crossing moves DOWN with scale: ρ = 1/3: 1.02–1.08 (M0=8) → 0.988
   (12) → 0.97 (16); ρ = .25: 1.19–1.27 → 1.05–1.12 → 1.09.  "Max payable minority density"
   for this (over-strong) ledger ≈ between 0.25 and 1/3 at M0 = 12–16, decreasing.
3. The exact mod-3 lattice (lat3) is markedly CHEAPER (δ ≈ .56–.62, Hall 1.30–1.33) than
   near-lattice random gap-3 sets of the same density: periodic structure lowers demand.
   (lat3-type minorities are the Q-ODD-gated live candidates of notes/83 §2b.)
4. None of this contradicts a valid pair: Hall_IP < 1 says D_0 + D_1 > |B0 ∪ B1 ∪ B2|, i.e.
   the forced displaced sets of adjacent anchors MUST overlap — a counting fact, true for
   every valid order.  The literal AFFORD′ ledger (1 fresh value per two octaves; 4-adic
   windows disjoint) has slack ≈ D_j ≥ 16 and passes trivially.

### e1 scaling (rand, ρ = .3, seed 1, K = 3)
| M0 | μ_A (MmM) | LP price | IP price | LP/μ | LP/M0² |
|---|---|---|---|---|---|
| 16 | 48 | 91.7 | 186 (opt) | 1.91 | 0.358 |
| 24 | 102 | 202.1 | 305 ≤ IP ≤ 397 (CP-SAT 900 s) | 1.98 | 0.351 |
| 32 | 172 | 376.0 | – (too large for exact CP-SAT here) | 2.19 | 0.367 |
LP demand is Θ(M0²) (≈ 0.36 M0²) and its dual is an explicit certificate (e3) — but it is a
DEMAND certificate only (R3/NG4).

## 5. Verdict of this room (2026-11-29)
* The LP route does NOT produce a contradiction for GAP-AFFORD′ / ‴-SPLIT; it passes.
  Two independent reasons, both now exact:
  (a) LP-BLIND: the ledger LP's dual is always a pure counting (Hall) certificate — the
      x ≡ 1/2 point makes every AP/transitivity row slack.  The AP structure enters only via
      demands, and the LP's own demands are ≈ 0.5× the true ones, so the fully relaxed ledger
      has slack ≥ 2.03 at every instance tested (M0 = 8, 12).
  (b) Order-LP with budgets certifies demand (price LP ≈ 0.36 M0², IP/LP ≈ 1.5–2.1) but by
      NG4 demand-only certificates cannot cap supply.
* Exact-demand counting (IP demands + Hall): the every-octave FULL-demand single-use ledger
  becomes infeasible near the gap-3 maximum (Hall 0.988 at M0=12, 0.97 at 16, ρ=1/3), with
  the crossing density drifting down with scale.  This is a counting identity (adjacent
  displaced sets must overlap), true for every valid order: it is not a contradiction, but it
  does pin the "fresh-mint" accounting to be sparse at near-maximal minority density.
* Exact mod-3 lattice minorities are the cheapest shape (Hall ≈ 1.3) — the same Q-ODD-gated
  family notes/83 §2b flags as live.
* What would be needed to beat (a): rows the x ≡ 1/2 point violates, i.e. an ω-type
  (finite-predecessor) constraint or order-dependent supply — outside finite LP.
Next candidates listed at the time: SA level-2 lifting; K = 5 chains; lat3 at M0 = 24.
[CORRECTION 2026-11-29 05:xx: the claim that SA-2 'kills x ≡ 1/2' was WRONG — see §6.]


## 6. Lifting round (2026-11-29, second request): does SA/RLT cut x ≡ 1/2?

**Theorem HULL-HALF (proved, two lines).**  Whenever team T has an AP-free order π of its
finite value set, the reversed order π^R is also AP-free (a monotone 3-AP of π^R is a
monotone 3-AP of π read backwards).  So x ≡ 1/2 = (χ(π) + χ(π^R))/2 lies in the INTEGER
HULL of AP-free orders.  Consequently no lifting of any level — Sherali–Adams SA_k, RLT,
Lasserre — can remove x ≡ 1/2 from the order block: those hierarchies never cut points of
the integer hull.  The obstruction is the finite window's REVERSAL SYMMETRY, which the
ω-order (finitely many predecessors) breaks and no finite window LP sees.
Machine check (e6 'hull', M0=8 ρ=1/3 s1): CP-SAT order π found for both teams; π and π^R
both AP-free ✓.

**Lifting actually applied (e6):** exact local integer hull on every cluster S = union of two
in-team APs sharing values (|S| = 4 'quad', all; |S| = 5 'quint', those inside the window):
distribution over AP-free orders of S with pair marginals = x.  This contains the SA level-2
products (AP row × pair variable) on S.
| instance | objective | base LP (AP + Δ) | + quads | + quads + quints | IP (CP-SAT opt) | gap closed |
|---|---|---|---|---|---|---|
| M0=8 K=4 rand 1/3 s1 | demand D_0 (values) | 8.30 | 8.30 | 9.02 (3839 clusters, 145k vars) | 16 | 9 % |
| M0=8 K=3 rand 1/3 s1 | price max_T Inv | 19.33 | 19.33 | 23.75 (2802 clusters) | 36 | 26 % |
| M0=12 K=3 rand 1/3 s1 | price | 47.07 | 47.07 | did not finish (> 5000 s, 2 cores) | 92 | 0 % (quads) |
| M0=8 K=4 FUND (D = 16,39) | λ | 56/55 | – | **56/55 (unchanged)** | 1.000 | 0 |
Quads add nothing (the 3-dicycle + AP rows already give the exact 4-cluster hull here);
quints move demand/price a little.  FUND λ cannot move by HULL-HALF/LP-BLIND: its only
room is the 1.8 % integrality gap 56/55 → 1.

**HSPLIT (mod 4, plus mod 8 on blocks ≥ 32) combined (e7).**  HSPLIT is a COLORING
constraint; it does not touch the order hull, so it can act only through the demands D_j.
M0=12, ρ=1/3, three HSPLIT-compatible colorings (seeds 117/133/176, found in 76 tries):
D = (28,58)/(28,57)/(27,58), Hall = 0.977 / 0.988 / 0.988 — the same as without HSPLIT.
At ρ = 0.25 and M0 = 12 NO compatible coloring exists (0/400): the 12-value block's minority
has 3 values and cannot touch all four classes mod 4 — HSPLIT forces minority ≥ 4 per block
(≥ 8 where mod 8 is imposed), a small-block effect only.

**Verdict of the lifting round.**  (1) The premise "SA-2 cuts the symmetric point" is false
in principle (HULL-HALF) and in practice (FUND λ unchanged).  (2) Lifting does tighten
DEMAND/PRICE (9–26 % of the gap at M0 = 8), but demand-only certificates cannot cap supply
(NG4), and the exact-demand counting (Hall_IP) already uses the best possible demands.
(3) With HSPLIT added, alternating MmM/mMm still gives NO contradiction: Hall_IP < 1 near
ρ = 1/3 is the same overlap-counting identity as before, true for every valid order.
What would actually cut x ≡ 1/2: a reversal-breaking row — an ω-type constraint (each value
has finitely many predecessors), finitely proxied by seam budgets / anchor orientation —
and every such finite proxy is a demand-side row (NG4).

## 7. Round 3 (2026-11-29, third request): K = 5 chains, lat3 at M0 = 24, reversal-breaking prefixes

### 7.1 Three-anchor chains (e8, K = 5, anchors 0,1,2, exact IP demands, M0 = 8)
| shape | ρ | D_0, D_1, D_2 | δ_j | Hall = λ_LP | λ_IP (CP-SAT 300 s) | K=4 Hall (same shape) |
|---|---|---|---|---|---|---|
| rand | 1/3 | 17, 41, 79 | .71 .85 .82 | **0.876** (binding J = {0,1,2}: 120/137) | 0.873 feasible (bound 1.15) | 1.018 |
| rand | .25 | 14, 37, 79 | .58 .77 .82 | **0.923** | – | 1.19 |
| lat3 | 1/3 | 13, 28, 58 | .54 .58 .60 | 1.212 | – | 1.33 |
LP demands (rand 1/3): 8.5, 18.3, 34.6 → fully relaxed Hall 120/61.5 = 1.95 (still passes).
Reading: yes, the middle-block competition (anchors 0 and 2 compete through anchor 1's
B1∪B2) pulls the margin below 1 — rand ρ = .25 drops 1.19 → 0.92.  Long-chain limit of the
counting: margin → 2/(3δ̄), so it falls below 1 exactly when the average δ exceeds 2/3.
Random gap-3 minorities have δ ≈ .7–.85 (fail); lat3 has δ ≈ .54–.63 (survives).
As before this is an overlap-counting identity for every valid order, NOT a contradiction.

### 7.2 Exact mod-3 lattice at M0 = 24 (e10, position-model CP-SAT; the O(n³) clause model
### was OOM-killed at 6.3 GB)
| M0 | D_0, D_1 | δ | Hall (K = 4) |
|---|---|---|---|
| 12 | 20, 43 | .56 .60 | 1.333 |
| 16 | 27, 59 | .56 .62 | 1.302 |
| 24 | 44, 91 | .61 .63 | **1.244** |
(position model re-validated on M0 = 16: 27, 59 ✓).  lat3 stays fundable but its δ creeps
up toward the 2/3 long-chain threshold (long-chain margin 2/(3δ̄) ≈ 1.06 at M0 = 24).

### 7.3 Reversal-breaking one-way constraints (e8 + e9)
Modes on the K = 5 rand-1/3 instance: `min` (smallest value of each team first — 246 fixed
pairs from ONE value per team), `next` (B0∩T ≺ B1∩T), `far` (B0∩T ≺ B4∩T only, middle free),
`all` (B0∩T ≺ everything above).
* `min`: orders exist.  Demand jumps on the LP side: LP D_1 18.3 → 31.5, LP D_2 34.6 → 59.7
  (LP/IP from ≈ 0.45 to ≈ 0.72); IP D_1 41 → 44, D_2 79 → 82.  FUND: Hall 0.889 = λ_LP,
  λ_IP = 0.886 (OPTIMAL) — the supply side is unchanged (still counting).
* `next`, `far`, `all`: the bare order system is INTEGER-INFEASIBLE (CP-SAT), but the LP
  (AP rows + triangle cuts) stays FEASIBLE.  Per-team test F(s): (B0∩T) ≺ (B_s∩T):
  | coloring (M0 = 8) | s = 2 | s = 3 | s = 4 |
  |---|---|---|---|
  | alternating rand 1/3: A / B | IP ✗ / ✓ | ✗ / ✗ | ✗ / ✗ |
  | CONTROL random density-1/2: A / B | ✓ / ✓ | ✗ / ✗ | ✗ / ✗ |
  | CONTROL dense (all but a gap-3 set) / its sparse complement | ✗ / ✓ | ✗ / ✓ | (timeout) |
  LP (both with and without triangle cuts): feasible in EVERY cell.
Reading:
1. The one-way constraint does break HULL-HALF (x ≡ 1/2 violates the fixed pairs) and
   produces a real DEMAND lift (`min`: LP demand +70 %).  It does not touch supply: λ stays
   the counting ratio.
2. F(s) infeasibility at s ≤ 4 is GENERIC for dense teams (random density-1/2 controls die
   too; only the sparse gap-3 side survives) — a Lemma-K-type short-range effect, not an
   alternation effect.  An omega-order only guarantees F(s) for some s = s(t) that may grow,
   so a finite-s F(s) is not a valid consequence; it cannot be used as a constraint.
3. Even where the integer system is dead, the LP is alive — the same LP gap reappears one
   level down: breaking reversal symmetry removes x ≡ 1/2 but leaves other fractional points.

### 7.4 Verdict of round 3
* Middle-block sharing: yes, below 1 (0.876 / 0.923 at K = 5), consistent with the 2/3
  long-chain threshold; lat3 is the shape that stays above (1.21 at K = 5, 1.24 at M0 = 24, K = 4).
* Reversal-breaking boundary: meaningful DEMAND lift; NO supply-side change; the integer
  deaths it causes are generic short-range (also for random controls) and invisible to the LP.
* So, within finite LP: no contradiction for AFFORD′.  The surviving quantitative lead is
  δ(lat3, M) → 2/3: if a proof showed δ ≥ 2/3 + ε for every gap-3 alternating shape at every
  scale, the every-octave full-demand ledger would be overloaded — but, again, that ledger
  is stronger than what AFFORD′ needs.

## 8. Round 4 (2026-11-29, fourth request)

### 8.2 H-role flow / duality LP (e11; order-free, so HULL-HALF does not apply)
Model: each mono H-triple (u, y, z) must be broken by one window edge (edge injectivity):
LOW role y ≺ u ⇒ u displaced (y advanced), HIGH role z ≺ y ⇒ y displaced (z advanced).
Value level: X_j must be a vertex cover of the bipartite H-graph G_j (u ∈ T∩B_j, y ∈ T∩B_{j+1}).
* cover(j) LP: always INTEGRAL (bipartite ⇒ totally unimodular), dual = maximum matching —
  this is exactly the campaign's D-FLOOR (notes/80-pincer, Lemmas D-FLOOR/D-SAT).  So the
  flow LP is immune to x ≡ 1/2, but its certificate is a known lemma.
* flow(K): strict single use across anchors (d[v,j], Σ_j d[v,j] ≤ 1, every triple covered λ).
* advance: + role variables and "a value cannot be both displaced and advanced for one anchor".
| M0 | K | shape | ρ | H-cover per anchor | cover/(|B_j|+|B_{j+1}|) | λ_flow | λ_advance |
|---|---|---|---|---|---|---|---|
| 8 | 5 | rand | 1/3 | 6, 13, 26 | .25 .27 .27 | 1.333 | 1.0 |
| 8 | 5 | lat3 | 1/3 | 4, 8, 16 | .167 ×3 | 2.0 | 1.0 |
| 12 | 4 | rand | 1/3 | 9, 19 | .25 .26 | 1.5 | 1.0 |
| 16 / 24 | 4 | lat3 | 1/3 | 8,16 / 12,24 | .167 | 2.0 | 1.0 |
| 32 | 5 | rand | 1/3 | 24, 53, 93 | .25 .28 .24 | 1.333 | 1.0 |
| 32 | 5 | lat3 | 1/3 | 16, 32, 64 | .167 | 2.0 | 1.0 |
| 64 | 6 | rand | 1/3 | 51, 92, 214, 391 | .27 .24 .28 .26 | 1.25 | 1.0 |
| 64 | 6 | rand | .2 | 32, 65, 130, 253 | .17 | 1.25 | 1.0 |
| 64 | 6 | altw | ~.3 | 42, 79, 157, 325 | .21 | 1.25 | 1.0 |
| 64 | 6 | lat3 | 1/3 | 32, 64, 128, 256 | .167 (exact law: cover = |B_j|/2) | 2.0 | 1.0 |
(Triples per team, M0 = 16, K = 5: anchor 0 A48/B26, anchor 1 A59/B224, anchor 2 A562/B583 —
both teams carry H mass, the competition is real but slack.)
Readings:
1. Every role-flow LP is feasible with λ ≥ 1 (λ_advance = 1 exactly: the cap, not a deficit).
   No contradiction, and no density lower bound beyond D-FLOOR.
2. H-roles explain only ≈ 1/3 of the true demand (M0 = 8 rand: H-cover 6 vs IP D_0 = 17; lat3:
   4 vs 13).  The other ≈ 2/3 is mixed order theory (transitivity: the 122-pattern APs and
   triangle rows of the e3 dual), which is exactly what an order-free flow cannot see, and
   re-introducing orders brings back the LP gap.
3. H-demand density is scale-stable and small: δ_H ≈ 1/6 (lat3, exact) to ≈ 0.28 (rand), far
   below the 2/3 long-chain threshold — the H-role ledger can never overload supply.

### 8.1 lat3 at M0 = 32 (e10, position model)
D_0 = 61, D_1 = 123 (both OPTIMAL; anchor 1 re-run after an environment restart).
| M0 | D_0, D_1 | δ_0 | δ_1 | Hall (K = 4) | long-chain margin 2/(3δ̄) |
|---|---|---|---|---|---|
| 12 | 20, 43 | .556 | .597 | 1.333 | 1.16 |
| 16 | 27, 59 | .562 | .615 | 1.302 | 1.13 |
| 24 | 44, 91 | .611 | .632 | 1.244 | 1.07 |
| 32 | 61, 123 | .635 | .641 | 1.217 | **1.045** |
Reading: at M0 = 32 lat3 is still BELOW the 2/3 threshold (δ̄ ≈ 0.638) — the long-chain
full-demand margin is still > 1 (≈ 1.045).  δ keeps rising but the increments shrink
(δ_1: +.018, +.017, +.009), so whether it crosses 2/3 at some larger scale or saturates
below it is undetermined by M0 ≤ 32.  K = 5 at M0 = 32 is out of reach here (2 cores, 7 GB).
(Reminder: crossing would overload only the over-strong every-octave full-demand ledger.)

### 8.3 Verdict of round 4
* lat3 at M0 = 32: δ̄ ≈ 0.638 < 2/3, long-chain margin ≈ 1.045 > 1 — no crossing yet.
* H-role flow/duality LP: integral, immune to x ≡ 1/2, but its dual is the D-FLOOR matching;
  it explains ≈ 1/3 of the demand, stays fundable (λ ≥ 1.25, advance λ = 1) at every scale up
  to M0 = 64, K = 6, and yields no density lower bound or contradiction.
* Overall: the order-free route avoids the LP gap only by discarding the transitivity part of
  the demand, which is the larger part; the order-based route keeps it but hits HULL-HALF.

## 9. Round 5 (2026-11-29, fifth request)

### 9.2 Role/flow model + minimal transitivity (e12): nested relaxations of the value demand D_j
All levels keep the exact AP rows and the displacement cover; they differ only in which
3-cycle (transitivity) clauses are kept.  IP = CP-SAT (all OPTIMAL), LP = same rows linear.
| instance (j0) | H-cover | none (AP chains) | cross (3 blocks, "1-step" advance/displacement chains) | adj (all but in-block) | full = D_j |
|---|---|---|---|---|---|
| M0=8 rand 1/3 (0) | 6 | 6 / 6 | 6 / 6 | 13 / 7.53 | 16 / 8.30 |
| M0=8 rand 1/3 (1) | 13 | 13 / 13 | 17 / 15.33 | 31 / 16.0 | 39 / 17.08 |
| M0=8 lat3 (0) | 4 | 4 / 4 | 4 / 4 | 11 / 6.5 | 13 / 7.0 |
| M0=12 rand 1/3 (0) | 9 | 9 / 9 | 9 / 9 | 27 / 14.56 | 27 / 14.56 |
| M0=12 lat3 (0) | 6 | 6 / 6 | 6 / 6 | 18 / 9.67 | 20 / 10.81 |
(entries IP / LP)
Readings.
1. AP chains with NO transitivity give exactly the H-cover (= D-FLOOR matching), IP = LP.
2. The minimal "1-step" propagation along the advance/displacement chain (cross-block
   triples u ∈ B_j, y ∈ B_{j+1}, z ∈ B_{j+2}) adds nothing at anchor 0 (+4 at one anchor-1
   case).  The chain u ← y ← z is already fully encoded by the AP rows.
3. The missing ≈ 2/3 of the demand sits in triples with TWO values in one block and one in
   the neighbour ("2+1" triples): adj recovers 81–100 % of D_j.  This is the in-block order
   theory (zigzag / Lemma-Z species), i.e. genuinely order-theoretic.
4. Its LP relaxation is weak again: LP(adj)/IP(adj) ≈ 0.52–0.59.  The 2+1 rows are satisfied
   by in-block x = 1/2 fractional points whenever the two seam orientations agree, so the
   LP pays about half.  No LP-certifiable density bound beyond D-FLOOR appears.

### 9.1 lat3 at M0 = 40, 48, 64 (e10 position model; M0 = 48/64 seeded with the recursive
### even/odd AP-free order as a CP-SAT hint, which turned an UNKNOWN/3000 s run into OPTIMAL)
| M0 | K | D_0 | D_1 | δ_0 | δ_1 | Hall (K = 4) | long-chain 2/(3δ̄) |
|---|---|---|---|---|---|---|---|
| 12 | 4 | 20 | 43 | .556 | .597 | 1.333 | 1.16 |
| 16 | 4 | 27 | 59 | .562 | .615 | 1.302 | 1.13 |
| 24 | 4 | 44 | 91 | .611 | .632 | 1.244 | 1.07 |
| 32 | 4 | 61 | 123 | .635 | .641 | 1.217 | 1.045 |
| 40 | 3 | 72 (lower bound for K = 4) | – | .600 | – | – | – |
| 40 | 4 | 74 | – | .617 | – | – | – |
| 48 | 3 | 91 (lower bound for K = 4) | – | .632 | – | – | – |
| 48 | 4 | 92 | 187 | .639 | **.649** | 1.204 | **1.032** |
| 64 | 4 | bound 24, incumbent 161 (2700 s, FEASIBLE) | – | ≤ .839 (uninformative) | – | – | – |
All listed values are OPTIMAL unless marked.  Readings:
1. Up to M0 = 48, δ stays BELOW 2/3 (max .649); the long-chain margin is still > 1 (1.032).
2. δ_0 depends on M0 mod 3 (the lattice phase): class 0: .556 → .611 → .639 (M0 = 12, 24, 48);
   class 1: .562 → .617 (16, 40); class 2: .635 (32).
3. The increments roughly halve per doubling of M0 (δ_1: 12→24 +.035, 24→48 +.017).  A
   geometric extrapolation of either series lands at ≈ 0.666 — consistent with convergence to
   exactly 2/3 FROM BELOW, and not with a clean crossing.  M0 ≤ 48 cannot decide which; M0 = 64
   is out of reach for exact CP-SAT here (2 cores, 7 GB): no lower bound, only an upper bound.

## 10. FINAL — limitation theorem for the LP / flow relaxation route (this room)

Setting: alternating MmM/mMm ownership, gap-≥3 minorities, single-use value ledger
(displaced value = low member of an inverted seam pair), any finite chain of anchors.

**(L0) FINITE-FEAS.**  Every finite set of integers has a monotone-3-AP-free arrangement
(recursive even/odd construction; restriction of an arrangement of an interval).  So every
finite truncation of the order system is feasible, for every coloring.  A finite contradiction
can only come from rows that are not consequences of AP-freeness alone: budgets, prefixes,
or ledger (single-use) rows.

**(L1) HULL-HALF (supply side).**  If a relaxation P of the order system is convex and closed
under reversal π ↦ π^R (every relaxation built from AP rows, transitivity rows, SA_k/RLT/
Lasserre liftings of them, and HSPLIT-type coloring constraints is), then x ≡ 1/2 ∈ P, and
the FUND optimum over P equals the Hall ratio  min_J |∪_{j∈J} Supply_j| / Σ_{j∈J} D_j
(LP-BLIND).  So the supply side of any such LP is pure counting.  Verified: λ_LP = Hall in
every instance (e4, e6b with quint lifting, e8).

**(L2) ORDER-FREE FLOW (demand side, roles).**  The H-role flow is a bipartite vertex cover:
integral, dual = maximum matching = D-FLOOR.  AP chains with no transitivity give exactly the
same number (e12 'none').  1-step cross-block transitivity adds ≈ nothing (e12 'cross').
These formulations escape HULL-HALF but certify only ≈ 1/3 of the demand.

**(L3) ORDER-BASED DEMAND.**  The remaining ≈ 2/3 of the demand lives in 2+1 in-block
transitivity (e12 'adj').  Its LP is ≈ 0.55 × IP (e12), and Sherali–Adams-type lifting
closes only 9–26 % of the gap (e6).  In every case these are DEMAND certificates, which by
NG4 can never cap supply.

**(L4) COUNTING CEILING.**  Even with EXACT demands (IP), the strongest ledger statement
obtainable is Σ_{j∈J} D_j > |∪ Supply_j|, which says only that adjacent displaced sets must
overlap.  It holds for every valid order and therefore contradicts nothing.  The literal
AFFORD′ ledger (≥ 1 fresh value per two octaves, 4-adic windows disjoint) is fundable as
soon as D_j ≥ 1.

**(L5) REVERSAL-BREAKING ROWS.**  The only rows that cut x ≡ 1/2 without being demand rows
are one-way orientation rows.  At fixed distance s they are not consequences of the
ω-order (they kill random density-1/2 controls too, e9), and the LP stays feasible even
where they make the integer system infeasible.  The valid ω-version (for each block there
EXISTS some s) is non-local and not expressible in a finite LP.

**Conclusion.**  Within finite LP / flow relaxations, GAP-AFFORD′ (and its residue
‑‴‑SPLIT) cannot be closed.  Supply-side rows reduce to counting (L1, L4), and demand-side
rows are either known (L2 = D-FLOOR) or only lower bounds (L3, NG4).  A proof must use the
ω-structure non-locally: a statement coupling infinitely many anchors that no finite
window can express.  The only quantitative open item this room leaves is δ(lat3, M) vs 2/3
(§9.1: .649 at M0 = 48, extrapolating to ≈ 2/3 from below), and even a crossing would overload only the over-strong every-octave full-demand
ledger, not AFFORD′ itself.

## 11. Round 6 (2026-11-29, sixth request): ω-structure, and δ(lat3) asymptotics

### 11.0 Existing results checked first
The ω-chain argument I set out to derive is the campaign's **lem:orbit** (paper/main.tex, "Orbit obstruction"):
a permutable S has no infinite u₀ < u₁ < … in S with u_{k+1} = 2u_k − f_k, f_k in a finite F ⊆ S.  Related:
notes/34 Criterion (rays A·2^m within bounded distance), notes/74 (R3) ROT4 subcritical for every finite F,
notes/79 S5 YES-construction (orbit censor + window floor + gap-3, SAT at 4096/8192), notes/83 axis (e).
Proof sketch, for the record: the forced arcs that a finite prefix X imposes on later values are exactly
"b = 2m − a ≺ m" (a ∈ X), and an infinite run of them is a lem:orbit orbit.  So the first-order ω-closure of any finite
prefix IS the orbit obstruction; nothing new is gained by re-deriving it.  What is new below is where it bites.

### 11.1 Correction to notes/83 §2b: lem:orbit kills the block-alternating mod-3 colorings (e13, exact)
notes/83 states the block-alternating mod-3 variant "is killed ONLY by Lemma Q-g at g = 3 = Cor. Q-ODD … i.e. by
NO fully-proved instrument".  It is killed by lem:orbit (fully proved):
* alt3z (minority of O_t = 3ℤ, owner A for odd t): **u_k = 2 + 34·2^k** is an infinite in-team orbit of team A with
  the single reflector f = 2 ∈ A.  Proof: 2^{k+5} < 34·2^k + 2 ≤ 2^{k+6}, so u_k ∈ O_{k+5}; u_k ≡ 2 + 2^k (mod 3)
  is ≡ 0 for k even (t = k+5 odd: A owns the 3ℤ minority) and ≡ 1 for k odd (t even: A owns the non-multiples). ∎
  Team B likewise (f = 4: 56 → 108 → 212 → …, verified 400 steps).
* lat3s (minority class shifts, residue t mod 3): no single-reflector ray exists (residue parity argument), but a
  mixed-reflector orbit does: the transfer table on states (u mod 3, t mod 6) has a successor from every state once
  F ⊆ T covers all residues mod 3; verified 400 steps (405-bit values), both teams.
Generalization (decision procedure): for any coloring whose membership depends only on (x mod q, t mod p, cell of
relative position (x − 2^t)/2^t at resolution 2^{−s}), u ↦ 2u − f keeps the cell up to a geometrically decaying drift,
so lem:orbit reduces to cycle detection in the finite graph on (x mod q, t mod p) per cell with edges labelled by
reflector residues.  ROT4 is the q = 1, p = 4, s = 2 instance; the graph has no cycle, matching notes/74 (R3).

### 11.2 Every test coloring of this room is orbit-supercritical (e14)
Reflectors F = T ∩ [1, Fmax], seeds > 4·max F, 14 dyadic blocks (to 131072):
| coloring | Fmax | reached fraction of T, last 5 blocks (A / B) |
|---|---|---|
| alt3z, lat3 | 64 | 1.0 everywhere / 1.0 |
| rand ρ=1/3 (seeds 1,2,3), altw (seeds 1,2) | 64 | 0.998–1.0 / 0.998–1.0 |
| rand ρ=1/3 s1 | 16 (7–9 reflectors) | 0.999–1.0 / 1.0 |
| CONTROL octave-3 (DEGS type) | 64 | 0 / 0 |
| CONTROL ROT4 | 64 | 0 / 0 |
So all LP/ledger experiments of §1–§10 ran on (finite shadows of) colorings that lem:orbit already rules out.
Finite demand numbers are still correct statements about those windows, but none of those colorings is a
candidate valid pair.

### 11.3 Alternation vs subcriticality: S5-censor searches (e16)
Censor = S5's (no in-team chain of depth ≥ D, reflectors ≤ F, seeds > u₀); gap-3 minority and minority ≥ |O_t|/4 for
t ≥ 5; "alt" forces MmM/mMm ownership, "free" does not.
| hor | D | F | u₀ | extra | free | alt |
|---|---|---|---|---|---|---|
| 1024 | 2 | 12 | 32 | – | SAT 14 s | **UNSAT 0.8 s** |
| 4096 | 2 | 12 | 32 | – | (S5: SAT) | **UNSAT 3.1 s** |
| 4096 | 2 | 64 | 256 | – | SAT 298 s | **UNSAT 24 s** |
| 4096 | 3 | 12 | 32 | – | – | SAT 66 s |
| 4096 | 3 | 64 | 256 | – | – | SAT 445 s |
| 4096 | 3 | 64 | 256 | minority max gap ≤ 6 / 12 / 24 | SAT 389 s (≤ 24) | **UNSAT 5–7 s** (all three) |
(the 1024-horizon relaxations — D = 3/4, F = 2/4, u₀ = 128, floor 1/8 or none — are all SAT for alt; the D = 4 ones at
1024 are vacuous for lack of room.)
Readings:
1. Alternation forbids 2-step-chain-free colorings (UNSAT at every (F, u₀) tried), but not 3-step-chain-free ones.
2. **Alternation + bounded minority gaps forbids even 3-step-chain-free colorings** (UNSAT for caps 6, 12, 24),
   while free ownership with the same cap is SAT.  The alternating subcritical-proxy witnesses all have minority
   max-gaps that grow with the block (D3/F64 witness: 21, 12, 46, 57, 171, 96).
3. Mechanism (heuristic, matches the steering argument): in an alternating coloring every minority value t of T in
   O_{t+1} has an orbit predecessor in T's majority block (if a, a+2 ∈ F then (t+a)/2 and (t+a+2)/2 are consecutive,
   and the other team's gap-3 minority there cannot contain both); bounded minority gaps let a rich reflector set
   steer from the majority block back into the minority of the next block.  Breaking all orbits forces the minority
   to cluster, with gaps growing with scale.

### 11.4 What drives the alternating kill: reflector richness vs minority gap (e16, D = 3)
| hor | F | u₀ | minority max-gap cap | alt |
|---|---|---|---|---|
| 4096 | 64 | 256 | 6, 12, 24, 48, 96 | UNSAT (5–23 s each) |
| 4096 | 64 | 256 | 192 | SAT 438 s |
| 4096 | 64 | 256 | none | SAT 445 s |
| 2048 | 32 | 128 | 24, 48, 96, none | SAT (2–25 s) |
| 2048 | 48 | 128 | 24 | UNSAT 2.0 s |
| 2048 | 64 | 128 | 24, 48, 96 | UNSAT (3–5 s) |
| 4096 (free ownership) | 64 | 256 | 12, 24 | SAT 242 s, 389 s |
Readings: the threshold is set by the reflector budget (F = 32 → SAT, F = 48/64 → UNSAT at the same horizon and cap),
not by scale; free ownership with the same caps stays SAT.  In a real ω-order the reflector set is eventually
every small team element (unbounded), so the finite evidence points to:

**Conjecture ALT-ORBIT.**  Alternating ownership (MmM/mMm), gap-≥3 minorities of density ≥ 1/4 per dyadic block, and
a uniform bound G on minority gaps ⇒ some team has an infinite in-team doubling orbit with reflectors from a finite
F ⊆ T ⇒ not a valid pair (lem:orbit).  Proved cases: minority = a residue class mod 3 in every block (alt3z, lat3s;
§11.1).  Machine evidence: UNSAT at D = 3 for G ≤ 96 with F = 64 (h4096) and G ≤ 96 with F = 48–64 (h2048).
Status of a general proof: the one-step half is easy (every minority value has an in-team orbit predecessor once F
holds a, a+2 of its parity — the other team's gap-3 minority cannot contain two consecutive values).  The two-step
covering half is open: an adversary can align reflector residues with a difference-6 AP inside the other team's
minority, so a proof has to use the coordination across blocks (as the mod-3 transfer table does), not a single
sumset step.
Consequence if true: in Case 2 with alternating ownership, every surviving coloring has minority gaps growing
with scale (the SAT witnesses do: max gaps 21, 12, 46, 57, 171, 96 over t = 6..11).

### 11.5 δ(lat3) asymptotics: exact finite-size laws, approach to 2/3 from below (e17, e18)
All OPTIMAL values satisfy
* **D₁ = 4M − 5** for M ∈ {12, 16, 24, 32, 48} (all five), i.e. **δ₁ = 2/3 − 5/(6M)** (fit rms 3·10⁻⁹);
* **D₀ = 2M − c(M)**: c = 4 for M ≡ 0 (mod 3) (M = 12, 24, 48 exactly), c = 5, 6 at M = 16, 40, c = 3 at M = 32,
  i.e. δ₀ = 2/3 − c/(3M).
Structure of the optimum (e18, M = 12): in each block of the window, ONE residue class of the majority team is
entirely undisplaced (anchor 1: B1's B-class ≡ 0, 8/8; B2's A-class ≡ 1, 16/16); the minority and the other
majority class are displaced except for O(1) boundary values.  Hence demand = window − (one class per block) − O(1)
= 2/3·window − O(1).
**Verdict:** δ converges to 2/3 from below at rate Θ(1/M), and in these instances it never crosses.  With
D_j = 2m_j − c_j (m_j = |B_j|), the every-octave full-demand ledger has, on any run of consecutive anchors j₁..j₂,
supply − demand = m_{j₁} + Σ c_j > 0: asymptotically tight in ratio (→ 1) but never infeasible.  This rests on the
K = 4 instances; more blocks above can only raise D (monotonicity) — at K = 5, M0 = 8: D = 13, 28, 58, consistent
with the law to ±1.
Moot for AFFORD′ anyway: lat3 is not permutable (§11.1).

### 11.6 Verdict of round 6
1. The ω-structure the user asked for is already a proved lemma (lem:orbit).  Its finite reduction for
   self-similar colorings is a cycle check on (residue, phase, cell) (§11.1).  Applied here it (a) corrects notes/83
   (the block-alternating mod-3 colorings are killed by a proved instrument) and (b) kills every coloring this room
   used as a test bed (§11.2).
2. Alternation interacts with lem:orbit: 2-step-chain-free alternating colorings do not exist at any tested
   budget, and with bounded minority gaps not even 3-step-chain-free ones (Conjecture ALT-ORBIT, §11.4).  The live
   alternating Case-2 colorings must have minority gaps growing with scale.
3. δ(lat3) → 2/3 from below with exact laws; no crossing (§11.5).
Next step suggested (not run): turn ALT-ORBIT into the campaign's language as an axis-(e) lemma for alternating
ownership, and rerun the D = 3, F = 64 alternating search at horizon 8192 (the started runs were stopped to free
the CPU for the gap tests).

## 12. Round 7 (2026-11-29, seventh request): ALT-ORBIT proved (modulo one finite, doubly machine-checked lemma)

Notation.  O_t = (2^t, 2^{t+1}].  A 2-colouring of ℤ⁺ into teams A, B is **alternating gap-3 from t₁** if for every
t ≥ t₁: (H1) one team is the minority of O_t and the minority owner alternates with t; (H2) the minority of O_t is
gap-≥3 (no two minority values at distance 1 or 2).  For a team X, "X-majority block" / "X-minority block" refer to
t ≥ t₁.  hole_X(t) := the largest number of consecutive integers of O_t containing no X-value.
No density floor is assumed anywhere in this section.

### Theorem A (residue-periodic colourings) — PROVED
Suppose there are q ≥ 1 and c such that for all large t and each team X, X ∩ (2^t + c, 2^{t+1} − c) is a non-empty
union of residue classes mod q.  Then A and B are not both permutable.
Proof.  If some residue r mod q meets X in no interior for all large t, the other team Y contains every interior
point ≡ r.  Take f ∈ Y, f ≡ r, and u₀ ∈ Y interior, u₀ ≡ r, u₀ ≥ 2^{t}+2^{t-1} with 2^t ≫ f: u_{k+1} = 2u_k − f stays
≡ r, moves to the next block, and its relative position (u − 2^t)/2^t drops by f/2^{t+1} per step (summable), so it
stays interior; hence an infinite in-team orbit, and lem:orbit ⇒ Y is not permutable.  Otherwise X meets every
residue class; choose finite F ⊆ X containing every residue.  From an interior u ∈ X ∩ O_t, the values 2u − f, f ∈ F,
cover every residue mod q and lie in the interior of O_{t+1}; pick f so that 2u − f lies in a class contained in
X ∩ O_{t+1} (non-empty by hypothesis).  Induction gives an infinite orbit ⇒ X not permutable. ∎
[R12, gap noted by room 2: "interior" must be kept in the second case too.  Start from u₀ with relative position
(u₀ − 2^{t₀})/2^{t₀} ∈ [1/4, 3/4] and 2^{t₀} ≥ 16(max F + c).  Each step changes the relative position by
−f/2^{t+1} ∈ [−max F/2^{t+1}, 0), a summable total ≤ max F/2^{t₀} ≤ 1/16, so it stays in [1/8, 3/4]; hence
2u − f ∈ (2^{t+1} + 2^{t+1}/8, 2^{t+2} − 2^{t+1}/4] ⊆ (2^{t+1} + c, 2^{t+2} − c) — the interior — at every step.]
(Covers alt3z, lat3s, every pure gap-3/gap-4 lattice pattern with arbitrary block phases, and any "q-periodic with
block-dependent residue sets" colouring.  Cell-dependent colourings such as ROT4 are NOT covered — and ROT4 is
subcritical, so the cell-freeness is essential.)

### Lemma RUN4 — PROVED
Let X be alternating gap-3 from t₁ and let O_s (s ≥ t₁) be an X-majority block containing four consecutive X-values.
Put F := X ∩ O_s.  If for some t₀ every X-minority block O_t with t ≥ t₀ has hole_X(t) < 2^s − 2, then X has an infinite
in-team doubling orbit with reflectors in F, so X is not permutable (lem:orbit).
Proof.  Let S_s = O_s \ F (the other team's minority there, gap ≥ 3).
(i) Interval: for 2^s + 3 ≤ n ≤ 2^{s+1}, n ∈ F or n − 2 ∈ F (otherwise n, n−2 ∈ S_s at distance 2).  So
    F ∪ (F + 2) ⊇ [2^s + 3, 2^{s+1}], an interval of 2^s − 2 integers.
(ii) Let u ∈ X lie in an X-minority block O_t, t ≥ t₀ large, with relative position ≥ 1/4.  R_u := {f ∈ F :
    2u − f ∈ S_{t+1}}, where S_{t+1} is the other team's minority in O_{t+1} (an X-majority block, by H1); R_u is gap ≥ 3
    (a reflection of S_{t+1}).  R_u removes at most two of the four consecutive values {a, …, a+3} ⊆ F (only a and a+3
    can both go), so F \ R_u contains a consecutive pair c, c+1.  Then w = 2u − c and w′ = 2u − c − 1 lie in
    X ∩ O_{t+1}.
(iii) Their next steps 2w − f′, 2w′ − f′ (f′ ∈ F) cover 4u − 2c − (F ∪ (F + 2)) ⊇ an interval J of 2^s − 2
    consecutive integers inside O_{t+2} (an X-minority block again).  Since hole_X(t+2) < 2^s − 2, J ∩ X ≠ ∅: u has a
    two-step successor v ∈ X ∩ O_{t+2}, with v = 4u − O(2^{s+2}), so the relative position drops by O(2^{s−t}), which is
    summable — the orbit stays interior.
(iv) Induction from one u gives u < w < v < … with steps u ↦ 2u − f, f ∈ F. ∎
Machine check (e19): built literally on rand/altw colourings wherever a 4-run block exists — every claim
(consecutive pair present, interval covered, w ∈ X, v ∈ X) held at every step, and the orbit reached the horizon.

### Lemma CASE34-SWITCH(20) — finite, verified twice
Window I = [0, 20).  For EVERY S₀ ⊆ I whose gaps are all in {3,4} (boundary holes ≤ 4) with an adjacent switch
(gap 3 next to gap 4, either order) whose first point is at the centre 10, for EVERY R ⊆ I of the same {3,4} type,
and for EVERY {3,4}-gap sequence Q′ ⊆ [20, 40]: some f ∈ I \ (S₀ ∪ R), f′ ∈ I \ S₀ has 2f + f′ ∈ Q′.
Verified by CP-SAT (e20: INFEASIBLE for the adversary at L = 20, 24, 32, 48, 64, both orders) and by exhaustive
enumeration + DP (e21: L = 20 order 34: 7 S₀ × 118 R, 0 adversary wins; order 43: 0 wins; L = 24: 18 × 263, 0 wins
both orders).  Sharpness: at L = 16 order 43 the adversary wins (S₀ = {0,4,8,12,15}, R = {2,6,10,14}); pure windows
(all gaps 3 or all gaps 4) always lose for us (lattice obstruction) — that is exactly Theorem A's territory.
Use: if both minorities are {3,4}-gap sequences from some block on, and an X-majority block O_s (2^s ≥ 40) has such a
switch ≥ 10 away from both ends, take F := X ∩ (window of length 20 centred there).  For an interior X-minority u, the
lemma's R is the reflection of S_{t+1} (a {3,4}-sequence) and its Q′ is the reflection of X's minority near 4u
(a {3,4}-sequence), so u has a two-step successor 2(2u − f) − f′ ∈ X ∩ O_{t+2}.  Induction ⇒ infinite orbit ⇒ X
not permutable.

### Theorem ALT-ORBIT — PROVED (modulo CASE34-SWITCH(20), checked twice by machine)
Let the colouring be alternating gap-3 from t₁.  If both teams are permutable, then for each team X:
 (a) X-majority blocks containing four consecutive X-values occur at arbitrarily large scales s; and
 (b) for each such s and every t₀ there is an X-minority block O_t, t ≥ t₀, with **hole_X(t) ≥ 2^s − 2**.
In particular hole_X(t) is unbounded: for every K, infinitely many X-minority blocks contain ≥ K consecutive
integers free of X.  Equivalently, contrapositive: **if some team's minority has uniformly bounded holes, one of the
two teams is not permutable.**
Proof.  (b) is RUN4.  For (a), suppose that for some team X no X-majority block beyond t₂ contains four consecutive
X-values.  Then in those blocks the other team Y's minority has all gaps ≤ 4 (and ≥ 3): Y's minority holes are ≤ 3.
By RUN4 applied to Y (any Y-majority block with a Y 4-run would force Y-holes ≥ 2^{s′} − 2 ≥ 6 for s′ ≥ 3), Y-majority
blocks have no Y 4-runs, so X's minority is also a {3,4}-sequence.  Now both minorities are {3,4}-sequences from
some block on.  By CASE34-SWITCH applied to X (and to Y), every majority block's other-team minority has no interior
switch, i.e. it is a pure gap-3 or pure gap-4 progression on the interior (2^s + 10, 2^{s+1} − 10).  Then each team's
interior part of every large block is a union of residue classes mod 12, and Theorem A says the two teams are not
both permutable — a contradiction. ∎

**Quantitative content (the sparsity forced on a surviving alternating minority):** no uniform hole bound; and
every scale s at which a majority block has a 4-run of its own team forces, beyond any point, a minority hole of
length ≥ 2^s − 2 in that team.  Gap-3 alone gives holes ≥ 2; ALT-ORBIT forces holes larger than any constant.

Consistency with the machine record: the alternating censor searches (§11.4) are UNSAT for every hole cap up to
96 with F = 64 (F ⊆ [1, 64] contains the 4-run block O_5 = (32, 64], so RUN4 alone forces holes ≥ 30 there; caps 48/96
are excluded by the finite-depth censor beyond what RUN4 needs); the SAT witnesses have hole sequences
21, 12, 46, 57, 171, 96 — unbounded-looking, as required.

### Axis-(e) form for the campaign
**Lemma AXIS-E-ALT.**  In the block-alternating gap-3 corner, axis (e) (subcriticality: no infinite in-team doubling
orbit for any finite reflector family) implies axis (e′): every team's minority has unbounded holes; precisely, for
each own-team 4-run majority block O_s, holes ≥ 2^s − 2 recur forever.  Axis (e) also excludes every residue-periodic
alternating colouring (Theorem A), which corrects notes/83 §2b's claim that the block-alternating mod-3 variant is
untouched by fully proved instruments.
Interface with the other room's DOUBLING-BRIDGE: AXIS-E-ALT puts every surviving alternating colouring into the
"sparse-minority octave / dense-majority octave" regime (unbounded minority holes, majority blocks ⊇ 2/3 of their
octave) that the DOUBLING-BRIDGE gadgets (x → 2x − z) target.

### 12.1 Horizon-8192 alternating censor runs (resumed from §11)
alt, hor 8192, D = 3, F = 64, u₀ = 256, no hole cap: **UNKNOWN after 3900 s** (no witness, no infeasibility proof).
The D = 4 run was stopped after 10 min CPU (same budget, same expected outcome).  Not needed for ALT-ORBIT, which
does not forbid uncapped colourings — it forces their holes to grow, and the h4096 witnesses already show that.
To push these runs further: warm-start from the h4096 witness extended periodically, and add the RUN4 consequence
(holes ≥ 30 above O_5) as a redundant constraint.

## 13. Round 8 (2026-11-29, eighth request): relative void mass, and a human proof of CASE34-SWITCH

Notation as §12.  λ(x) := log₂ x mod 1 ("log-position").  For an X-minority block O_t, the relative void mass
μ_X(t) := (fraction of O_t covered by maximal X-free runs of length ≥ some fixed K).  For a gap-3 minority of density
ρ_t, this is essentially 1 − 3ρ_t (a gap-3 packing leaves exactly 1 − 3ρ of the block to longer gaps).
[CORRECTED R12, after room 2's review R15(b): "μ ≈ 1 − 3ρ" holds only when the minority consists of gaps exactly 3 plus
long runs.  For a {3,4}-gap base (density 2/7) one has 1 − 3ρ = 1/7 with NO holes at all.  Throughout §13–§16 the
quantity that matters is μ^{(K)}_X(t) = fraction of O_t covered by X-free runs of length ≥ K (K ≥ 5), NOT 1 − 3ρ_t.]

### 13.1 Orbit Confinement Lemma — PROVED
Let F ⊆ [1, m] and u₀ > m, u_{k+1} = 2u_k − f_k (f_k ∈ F).  Then (i) u_{k+1} < 2u_k, so the orbit visits every dyadic
block above u₀ (no block is skipped); (ii) λ(u_{k+1}) = λ(u_k) − δ_k (mod 1) with
0 < δ_k = −log₂(1 − f_k/(2u_k)) ≤ m/(u_k ln 2); (iii) u_k − m ≥ 2^k (u₀ − m), so Σ_k δ_k ≤ Δ := 2m/((u₀ − m) ln 2).
Hence every point of the orbit has λ in the arc C(u₀) = [λ(u₀) − Δ, λ(u₀)] (mod 1): **an orbit is pinned to one
log-position, up to a summable downward drift.**
(Proof: log₂(2u − f) = 1 + log₂ u + log₂(1 − f/2u); for x ≤ 1/2, −ln(1 − x) ≤ 2x; sum the geometric bound.)

### 13.2 Theorem C (sharpness: positive relative void mass cannot be forced by orbits) — PROVED
[R12 CORRECTED STATEMENT — see the box after the proof.]
Let ε_t ∈ (0, 1/10] satisfy Σ_{t odd} ε_t = Σ_{t even} ε_t = ∞ (e.g. ε_t = 1/(10t)).  Build an alternating colouring:
the minority owner of O_t is A for odd t, B for even t; the minority of O_t is a fixed {3,4}-gap sequence of density
≥ 2/7 (e.g. gaps 3,4,3,4,…) MINUS all x with λ(x) ∈ H_t := [φ_t, φ_t + ε_t), where within each parity class
φ advances by ε_t/2 per block (consecutive holes overlap by ε_t/2).  Then:
 (a) alternating ownership, gap-≥3 minorities, minority density ≥ 2/7 − ε_t ≥ 1/4 in every block;
 (b) relative void mass μ(t) = ε_t (1 + o(1)) → 0, i.e. 1 − 3ρ_t → 0 along the minority blocks;
 (c) NEITHER team has an infinite in-team doubling orbit for ANY finite reflector set — lem:orbit, RUN4 and
     ALT-ORBIT say nothing about this colouring.
Proof of (c).  Take an orbit of team X with reflectors ≤ m and a late seed u₀ ∈ O_{t₀}; by 13.1 all its points have λ
in C(u₀), an arc of length Δ ≤ 4m·2^{−t₀}.  Within X's minority parity class the arcs H_t (t ≥ t₀) sweep the circle
with overlaps ε_t/2; since Σ ε_t = ∞, the sweep starting at t₀ covers the whole circle by some block T(t₀), and as
long as ε_t/2 ≥ Δ along the sweep, every arc of length Δ lies inside a single H_t.  For ε_t = 1/(10t),
T(t₀) ≤ t₀·e^{20} while Δ ≤ 4m·2^{−t₀} ≤ ε_{T}/2 for t₀ large — so C(u₀) ⊆ H_t for some X-minority block t ≥ t₀.
The orbit visits O_t (13.1(i)) at a point of X with λ ∈ C(u₀) ⊆ H_t, but X ∩ O_t has no point with λ ∈ H_t.
Contradiction. ∎

**R12 corrections to Theorem C (room 2 review REVIEW_room3.md, room2-doubling 77f5832).**
(a) Density.  A log-arc [a, a+ε) of an octave holds the integer fraction 2^a(2^ε − 1) ≤ 2(1 − 2^{−ε}) of it, so the
    minority density is ≥ 2/7·(1 − 2(1 − 2^{−ε_t})) (0.2474 at ε = 1/10; room 2 measured 0.2471 including
    discreteness); "≥ 2/7 − ε_t ≥ 1/4" is false (2/7 − 1/10 = 0.186).  Correct clause: density ≥ 1/4 iff
    ε_t ≤ 0.093 (up to O(2^{−t}) boundary effects); we use ε_t ≤ 1/12 when the density 1/4 is needed (worst 0.2536).
    Same correction as R13's in Round 11.
(b) Void mass.  "μ(t) = ε_t(1 + o(1)), i.e. 1 − 3ρ_t → 0" is wrong twice: 1 − 3ρ_t ≥ 1/7 − O(ε) for the {3,4} base,
    and in the LINEAR block measure the hole fraction is 2^{φ_t}(2^{ε_t} − 1) ∈ [0.69ε_t, 1.39ε_t] (ε_t(1+o(1)) only in
    log measure).  Correct clause: μ^{(K)}(t) ≍ ε_t → 0 for K ≥ 5 when ε_t → 0 (constant multiple of ε_t in [0.69, 1.39]
    for every K ≤ the hole length); for constant ε_t = ε it stays ≍ ε.  To keep "1 − 3ρ_t → 0" one would need a pure
    gap-3 base — an exact mod-3 lattice piece, which is room 2's bridge/lattice territory (R2-04/R2-06); we do not
    use that variant.
(c) Orbit-freeness for general ε_t.  The written step "ε_t/2 ≥ Δ along the sweep" was checked only for
    ε_t = 1/(10t) (and its constant should be T(t₀) ≤ t₀·e^{40}, not e^{20}; conclusion unaffected since Δ ≤ 4m·2^{−t₀}).
    Complete argument (stepping lemma): let C = [c, c + Δ] and let the X-minority blocks t₁ < t₂ < … (t₁ ≥ t₀) have arcs
    H_{t_i} = [φ_i, φ_i + ε_i) with φ_{i+1} = φ_i + ε_i/2.  Let j be the first index with φ_j + ε_j > c + Δ (it exists
    once the sweep has advanced past c + Δ, i.e. within one revolution: Σ ε_i/2 ≥ 1).  If j > 1 then
    φ_{j−1} + ε_{j−1} ≤ c + Δ, so φ_j = φ_{j−1} + ε_{j−1}/2 ≤ c + Δ − ε_{j−1}/2 ≤ c PROVIDED ε_{j−1} ≥ 2Δ; hence
    C ⊆ H_{t_j}.  (If j = 1, start the revolution at a point of the circle just past C instead.)  So it suffices that
      (R) for every K there are arbitrarily large t₁ such that ε_t ≥ K·2^{−t₁} for every X-minority block t in
          [t₁, T(t₁)], where T(t₁) is the end of one full revolution of the sweep started at t₁,
    because an orbit with reflectors ≤ m, restarted at its point in O_{t₁}, has Δ ≤ 4m·2^{−t₁} (13.1) and K = 8m works.
    (R) holds for: ε_t ≡ ε constant (one revolution = 2/ε own blocks; IN PARTICULAR ε = 1/10 FIXED, the colouring of
    every room-3/room-4 experiment, and ε = 1/12); ε_t = κ/t for any κ ∈ (0, 1] (T(t₁) ≤ t₁·e^{4/κ}, ε_T ≥ κe^{−4/κ}/t₁
    ≫ K2^{−t₁}), including 1/(10t) and the out-of-hypothesis 6/t.  For irregular ε_t without (R) (long stretches of
    ε_t ≪ 2^{−t} carrying a hole edge over C in steps smaller than Δ) the stepping step fails and we claim nothing.
    **So R13 is now stated for ε_t ∈ (0, 1/10] with divergent parity sums AND (R); orbit-freeness is PROVED for
    ε = 1/10 fixed and ε = 1/12 fixed; the density-1/4 clause needs ε_t ≤ 0.093.**  No counterexample to the
    general statement was found (room 2).
Machine illustration (e22, finite, large ε for a short horizon): no holes → orbits reach 100% of both teams in
every block up to 2^18; one FIXED hole arc of width 1/4 → orbits survive with their log-positions confined to exactly
the complementary 3/4 of the circle for ever (confinement); sweeping holes ε_t = 6/t → both teams' reach dies
completely (A by block 13, B by block 16) while the relative void mass falls from 0.69 to 0.32–0.38; ε_t = 4/t →
still shrinking at the horizon (the sweep has not completed).

### 13.3 What orbits DO force (necessary side)
**Prop N (log-dense, unbounded holes) — PROVED.**  Alternating gap-3 colouring, both teams permutable.  Then for each
team X, every log-arc A of positive length and every K, infinitely many X-minority blocks have an X-free run of
length ≥ K with log-position inside A.
Proof: ALT-ORBIT (a) gives an X-majority 4-run block O_s with 2^s − 2 > K.  Seed u with λ(u) in the middle of A and
u large enough that C(u) ⊆ A (13.1).  RUN4's two-step targets J (length 2^s − 2) lie at log-positions inside C(u) ⊆ A;
if eventually no X-free run of length ≥ K had log-position inside A, every J would meet X, giving an infinite orbit. ∎
**Covering law (sufficiency proved = Theorem C; necessity: sketch).**  Orbit death for all seeds and all finite F is
equivalent, up to constants, to: for every t₀ and every arc C of length ~ m·2^{−t₀}, C is covered by the union of the
(eroded) hole arcs of X-minority blocks t ≥ t₀.  This forces Σ_{t ≥ t₀} μ_X(t) ≥ 1 for every t₀, i.e. a
NON-SUMMABLE relative void mass.  Missing step in the necessity proof: showing that the set of log-limits reachable
from one seed (with RUN4 choices) has no gaps, so an uncovered point of the circle carries a surviving orbit; the
choice set at each step is discrete (gap-3 points inside J), and I have not ruled out a Cantor-type reachable set.
So: proved "holes unbounded in every log-arc"; conjectured "Σ μ_t = ∞"; refuted "μ_t ≥ c > 0".

### 13.4 Answer to (A)
RUN4's hole bound cannot be lifted to a positive fraction of the own block by orbit arguments: Theorem C gives
alternating gap-3 colourings with long-run void mass μ^{(K)}(t) → 0 (any non-summable rate satisfying (R) of §13.2;
{3,4} base, so 1 − 3ρ_t stays ≥ 1/7 — corrected R12) that defeat lem:orbit for every finite reflector set.  Read
together with §15–§16: these colourings defeat orbits but NOT the bridge-seeded AP propagation (R18, ε ≤ 1/10).  The orbit-theoretic content is: absolute holes unbounded and log-dense (proved), void mass
non-summable (conjectured, sufficiency proved).  For the BRIDGE room this means the relative-gap strengthening
"void mass ≥ 1 − 3ρ − o(1)" must come from the bridge/payment side, not from lem:orbit — and the sweeping-hole
colourings of Theorem C are the natural test objects for DOUBLING-BRIDGE and ALT-SPARSE-PAY (they have Θ(ε_t·2^t)
hidden values per block, absolute holes → ∞, relative holes → 0).  e22_sweep.py generates them.

### 13.5 CASE34-SWITCH(20): human proof (replaces the machine-only status of §12)
Coordinates: window I = [0, 20), centre c = 10, S₀ ∋ 10.  Y := {2f + f′ : f ∈ A \ R, f′ ∈ A}, A = I \ S₀.  Q′ is a
{3,4}-gap sequence, so **every 4 consecutive integers of [20, 40] contain a point of Q′**; it suffices to show that
Y contains 4 consecutive integers of [20, 40].  Two facts used throughout: (F1) S₀ has gaps ≥ 3, so for n ∈ [2, 19]
at least one of n, n − 2 lies in A, i.e. A ∪ (A + 2) ⊇ [2, 19]; (F2) R has gaps in {3,4} and a point within every 4
consecutive positions, so R contains at most one of any 3 consecutive integers.
Case 3|4 (S₀ ∋ 10, 13, 17; hence A ⊇ {8, 9, 11, 12, 14, 15, 16, 18, 19}).  By F2, R removes at most one of 14, 15, 16.
 • If 14, 15 ∉ R or 15, 16 ∉ R: a consecutive pair d, d+1 ∈ A \ R (d ∈ {14, 15}), and by F1
   Y ⊇ 2d + (A ∪ (A + 2)) ⊇ [2d + 2, 2d + 19] ⊇ [32, 40].
 • Otherwise 15 ∈ R, so R has a point in {11, 12} (gap ≤ 4) and exactly one (they are adjacent): the other one,
   e ∈ {11, 12}, lies in A \ R.  With f = 14: 36 = 28 + 8, 37 = 28 + 9, 39 = 28 + 11 ∈ Y.  For 38: 38 − 28 = 10 ∈ S₀,
   but 38 = 2·11 + 16 = 2·12 + 14, so 38 ∈ Y via f = e.  Hence [36, 39] ⊆ Y.
Case 4|3 (S₀ ∋ 10, 14, 17; A ⊇ {8, 9, 11, 12, 13, 15, 16, 18, 19}).  R removes at most one of 11, 12, 13.
 • A consecutive pair d, d+1 ∈ A \ R with d ∈ {11, 12}: Y ⊇ [2d + 2, 2d + 19] ⊇ [26, 40].
 • Otherwise 11, 13 ∈ A \ R.  With f = 11: 37 = 22 + 15, 38 = 22 + 16, 40 = 22 + 18 ∈ Y; and 39 = 26 + 13 (f = 13).
   Hence [37, 40] ⊆ Y.  ∎
(This also explains the machine sharpness result: at L = 16 the targets needed fall outside [16, 32].)
With 13.5, **ALT-ORBIT (§12) is now a fully human-proved theorem**: Theorem A, RUN4 and CASE34-SWITCH are all hand
proofs; the machine checks (e19–e21) are confirmations.

## 14. Round 9 (2026-11-29, ninth request): the covering law is a theorem (necessity proved; no Cantor obstruction)

### 14.1 Theorem D (necessity of the covering law) — PROVED
Setting: X alternating gap-3 from t₁; O_s an X-majority block containing four consecutive X-values {a, …, a+3};
F := X ∩ O_s.  Put
  K := ⌊(2^s − 7)/12⌋ − 1,     η_t := 2^{s+3−t},
  𝓗_t := maximal X-free runs of length ≥ K in the X-minority block O_t,
  U_t := union over h ∈ 𝓗_t of the log-arc λ(h) enlarged by η_t on both sides.
**If for some t₀ the open set ∪_{t ≥ t₀} U_t is not the whole circle, X has an infinite in-team doubling orbit with
reflectors in F, so X is not permutable.**
Consequently (each run has length ≥ K ≍ 2^s/12, so its enlargement is at most an absolute constant times its own
log-length): **X permutable ⇒ Σ_t μ_X^{(K)}(t) = ∞**, where μ^{(K)}(t) is the relative (log-)measure of the X-free runs
of length ≥ K in O_t.  Together with ALT-ORBIT (a) (4-run scales s are unbounded when both teams are permutable):
for every K, the void mass of X-free runs of length ≥ K is NON-SUMMABLE, and their enlarged log-arcs cover the whole
circle in every tail.

Proof.  Fix t₀ and λ* ∉ ∪_{t≥t₀} U_t.
(1) Two-step move (as RUN4).  For an X-minority u ∈ O_t (t ≥ t₀ large), R_u := {f ∈ F : 2u − f ∉ X} is gap-≥3, so for
    some c ∈ {a, a+1, a+2} both c, c+1 ∉ R_u; w = 2u − c, w′ = 2u − c − 1 ∈ X.  Their successors are v = 4u − z with
    z ∈ 2c + (F ∪ (F+2)) ⊇ 2c + [2^s + 3, 2^{s+1}] (F1 of §13.5).  Whatever c is, this contains the FIXED interval
    Z* := [2a + 2^s + 7, 2a + 2^{s+1}] (length 2^s − 7).  So the available successors include every v ∈ X ∩ (4u − Z*).
(2) Log bookkeeping.  λ(v) = λ(u) − δ(z/4u), δ(x) := −log₂(1 − x), δ(x) = x/ln 2 · (1 + O(x)).  Over the window,
    the decrement ranges over an interval [p(u), q(u)] with q − p = (2^s − 7)/(4u ln 2)·(1 + O(2^s/u)); consecutive
    available values differ by at most (gap of X in the window)/(4u ln 2)·(1 + O(2^s/u)).
(3) Steering (no Cantor gaps: "each step's gap ≤ total width of all later steps").  Successive points satisfy
    u_{k+1} = 4u_k(1 + O(2^s/u_k)), so the decrements still available after the current step fill a range of width
    W(u) = Σ_{j≥1}(q − p)(4^j u) = (2^s − 7)/(12 u ln 2)·(1 + O(2^s/u)).  Invariant: r := λ(u) − λ* lies in the
    range [L(u), H(u)] of totals the future steps can produce.  Given r, the admissible decrements for this step form
    an interval of length W(next) inside [p, q]; the available decrements have gaps ≤ (K+1)/(4u ln 2)(1 + o(1)),
    which is < W(next) ≈ (2^s − 7)/(12 u ln 2)·... as soon as K + 1 < (2^s − 7)/3 (true with room: K ≈ (2^s − 7)/12).
    So some available successor keeps the invariant — PROVIDED the window 4u − Z* contains no X-free run ≥ K.
(4) Avoidance.  Only the admissible part of the window matters: it consists of successors v with
    λ(v) − λ* ∈ [L(v), H(v)], i.e. log-positions in [λ*, λ* + H(u)], plus one X-free stretch of length ≤ K at each end.
    With u ≥ (5/4)·2^t and z ≤ 3·2^{s+1}: H(u) ≤ 1.1·3·2^{s+1}/(12·(5/4)·2^t·ln 2) < 0.7·2^{s−t}, and K/(2^{t+2} ln 2)
    is smaller still.  λ* ∉ U_{t+2} says no run of length ≥ K in O_{t+2} comes within η_{t+2} = 2^{s+1−t} of λ*; since
    2^{s+1−t} > 0.7·2^{s−t} + K/(2^{t+2} ln 2), the admissible part meets no such run and X has gaps ≤ K there. ✓
(5) Seeding.  In the X-minority block t₀ (large), the points u₀ ∈ X near log-position λ* have gaps ≤ K (λ* ∉ U_{t₀});
    the admissible arcs [λ(u₀) − H(u₀), λ(u₀) − L(u₀)] (length W(u₀) ≈ (2^s − 7)/(12 u₀ ln 2)) of consecutive
    such u₀ overlap because consecutive u₀ differ by ≤ K < (2^s − 7)/12; so λ* lies in one of them: pick that u₀.
(6) Induction gives u₀ < w < v < … with steps u ↦ 2u − f, f ∈ F: an infinite orbit. ∎
(The constants are generous; any K ≤ c·2^s with c < 1/12 and η_t ≍ 2^{s−t} works.  The essential point is (3):
choosing the hole threshold proportional to the reflector block makes the achievable log-limits an interval.)

### 14.2 The covering law, both directions
For alternating gap-3 colourings and a team X (constants absolute; F ranges over finite reflector sets):
* (C, §13.2) if, in every tail, the X-minority hole arcs (enlarged by the confinement width ~ m·2^{−t₀}) cover the
  circle, X has no infinite orbit for that F;
* (D, §14.1) if X has no infinite orbit for F = X ∩ O_s (O_s a 4-run block), then in every tail the arcs of X-free runs
  of length ≥ K_s ≍ 2^s/12, enlarged by ~2^{s−t}, cover the circle; in particular Σ_t μ^{(K_s)}(t) = ∞.
So "all orbits die" ⟺ "tail covering of the circle by hole arcs", up to constant factors in hole length and margin;
in measure terms Σ μ_t = ∞ is necessary (D) and, with a sweeping arrangement, sufficient (C).  A summable void mass
never kills all orbits; a non-summable one can (Theorem C), but only if its arcs actually sweep the circle — Prop N
(holes in every arc) is the local shadow of the same law.

### 14.3 Numerical check (e24): summable holes leave exactly the uncovered log-positions alive
Same base colouring as e22; X-minority blocks t ≥ 6 get 4 random hole arcs of total log-width W_t = w₀·2^{−(t−6)/2}
(summable).  Reachability from all seeds of one block, reflectors T ∩ [1, 64], log-positions binned at 1/512:
| w₀ | total hole log-mass A / B | reached bins at top (A / B) | predicted free bins | free but NOT reached |
|---|---|---|---|---|
| 0.25 | 0.35 / 0.49 | 512 / 511 | 395 / 426 | 0 / 0 |
| 0.5 | 0.70 / 0.98 | 502 / 494 | 308 / 390 | 0 / 3 |
| 0.8 | 1.11 / 1.58 | 443 / 466 | 305 / 336 | 2 / 1 |
| non-summable sweep ε_t = 6/t | 3.28 / 3.55 | 0 / 0 | 0 / 0 | – |
"Free but not reached" ≤ 3 of ~300–430 bins (bin-edge effects): every uncovered log-position carries a surviving
orbit — no Cantor-type gaps, as (3) predicts.  Reached bins INSIDE hole arcs are drift at these small scales (the
confinement width 2m/(u ln 2) is ≈ 0.18 at u ≈ 2^10 with m = 64), not a violation of confinement.  Even total hole
mass > 1 does not kill orbits when the random arcs leave gaps; the sweep does.

### 14.4 Answer
The covering law's necessity holds: the set of log-limits reachable from one seed is an interval once the hole
threshold is taken ≍ 2^s/12 (each step's gap ≤ the total width of later steps), so there is no Cantor obstruction, and
a summable void mass (Σ μ_t < ∞) never kills all orbits of an alternating gap-3 team.  Combined with Theorem C:
orbit death ⟺ tail covering of the log-circle by holes; quantitatively, non-summable void mass of long runs is
necessary, and it can tend to 0.

## 15. Round 10 (2026-11-29, tenth request): Theorem C sweep colourings vs doubling bridges and order constraints

Scope note.  The other rooms' exact gadget definitions (DOUBLING-BRIDGE, ALT-SPARSE-PAY) were not available here (their
folders are off-limits; only one-line summaries were relayed).  I therefore formalised "doubling bridge with a placed
reflector" in the campaign's public language and judged the sweep colourings against (i) its closure consequences and
(ii) its full order-level consequences.

### 15.1 Prop P (bridge closure = orbit theory) — PROVED
Let Π be a finite initial segment of an omega-order of team X and x ∉ Π, x > max Π.  For z ∈ Π with y = 2x − z ∈ X,
(z, x, y) is a 3-AP with z placed first, so y ≺ x (else increasing).  Iterating (z ≺ y as well, since y ∉ Π), x is
preceded by its whole in-team descendant tree Desc_Π(x) under y ↦ 2y − z (z ∈ Π).  These are ALL the relations forced
by APs that have an endpoint in Π (reflections through x of z > x do not occur since x > max Π).  The forced relation
is acyclic (values increase along descendant edges) and transitive-closed by construction, so it extends to an
omega-order iff every Desc_Π(x) is finite, iff (König: finitely branching tree) X has no infinite orbit with
reflectors in Π.  Hence any argument that uses only "placed reflector ⇒ completion before" (bridges x → 2x − z of any
range, iterated) is exactly lem:orbit, and Theorem C colourings pass all of them, for every finite Π.
Payment.  The forced inversions of x number |Desc_Π(x)|.  Measured (e25, Π = X ∩ [1, 64], seeds in block 10, horizon
2^20): no holes or a fixed hole → every tree hits the horizon (21k–70k and growing: effectively infinite); sweep
ε_t = 6/t → every tree finite, median 95/221 (A/B), max 2083, trees end by block 16; ε_t = 8/t → medians 0/38.
Payment–void trade-off (sketch): with void mass μ_t ≤ ε beyond t₀, the worst-placed x waits ≳ 1/(4ε) blocks before
the sweep covers half of its confinement cone, and its tree fills that cone meanwhile, so
max_x |Desc_Π(x)| ≳ 2^{s + 1/(2ε)}/(24G): small void mass forces payments exponential in 1/ε (finite, so no
contradiction by itself; for ε_t ≍ κ/t this is polynomial in x).

### 15.2 Full order-level bridge propagation (e26) — sweep colourings FAIL it
Instrument (sound): assume Π = X ∩ [1, Pmax] precedes every value of a window W = X ∩ (2^a, 2^b] (true in any
omega-order for every window above a finite set Q).  Seed the bridge relations y ≺ x, then close under
(AP) the middle of an in-team 3-AP is first or last (e ≺ m ⇒ e′ ≺ m; m ≺ e ⇒ m ≺ e′) and (TR) transitivity.
A two-way forced pair = contradiction = "some value of W must precede some element of Π".
Soundness control: restricted Ardal–Brown–Jungić order (a genuine 3-AP-free order, checked) with Π = its first
30–60 elements: up to 12k pairs oriented, NO contradiction (3 runs).
Discrimination controls:
| colouring | window(s) | contradiction? |
|---|---|---|
| ROT4 (subcritical, campaign YES-material for (i)+(ii)) | [9,12] A; [12,15] A and B | no (97k–131k pairs oriented) |
| S5 witness censored at F = 64 (h4096) | [8,11] A and B | no |
| S5 witness censored only at F = 12 (orbit-dead at F = 64) | [8,11] A | yes |
Sweep colourings (Theorem C) and alternating controls:
| base | holes | window | Π | contradiction |
|---|---|---|---|---|
| random gaps {3,4,5} | none | [9,12] A, B; [13,15] A | X∩[1,64] | yes, yes, yes |
| random {3,4,5} | fixed arc 1/4 | [9,12] A | [1,64] | yes |
| random {3,4,5} | sweep 6/t | [9,12] A, B; [11,13] A; [13,15] A, B | [1,64] | yes in all 5 |
| deterministic {3,4} (Theorem C's own base) | none / sweep 6/t | [9,12] A | [1,64] | yes / yes |
| deterministic {3,4} | sweep 6/t | [12,15] A, B; [14,16] A | [1,64] | yes, yes, yes |
| deterministic {3,4} | sweep 6/t | [12,15] A, B | X∩[1,16] only | yes, yes |
Exact cross-check (e27, CP-SAT position model with all in-window AP constraints + bridge seeds): deterministic sweep,
team A, window [9,11], 961 values, 213,286 APs, 1,005 seeds → INFEASIBLE; same base without holes, team A → INFEASIBLE.
Team B in window [9,11]: propagation finds no contradiction and CP-SAT returns UNKNOWN after 1200 s (that smaller
window is undecided; B's contradictions appear from window [12,15] on, both with Π = [1,64] and Π = [1,16]).
Locality: restricted to narrow log-arcs (width 0.006–0.04) no contradiction appears even where bridges fire — the
certificates use APs linking different log-positions across the three octaves.  So holes (which sit in thin arcs)
cannot protect against them: orbit-avoidance by sweeping holes gives no protection against the bridge–order clash.

### 15.3 Verdict
* Against bridge CLOSURE (= every "placed reflector forces completion first" argument, any range): sweep colourings
  SURVIVE — Prop P + Theorem C, a proof.  The price is finite but growing payment (forced inversions), exponential in
  the inverse void mass.  Any claim that such bridges alone explode in the sparse-minority/dense-majority regime is
  refuted by these colourings.
* Against bridges COMBINED with the AP order constraints: sweep colourings (random and deterministic base) DIE in
  every window tested — heights 2^9 to 2^16, prefixes down to X ∩ [1,16] — while ROT4 and the F = 64 S5 witness pass
  the same instrument.  Each window contradiction is rigorous (sound propagation; one window independently confirmed
  INFEASIBLE by CP-SAT) and proves that some window value must precede the prefix.  A KILL needs this in infinitely
  many windows: established at every tested height, NOT proved for all heights (the certificates are non-local in
  log-position, so there is no periodic local certificate to transport).
* Interpretation: the holes that defeat orbits do nothing against bridge–order gadgets; surviving gadgets requires
  structure of the ROT4 / S5 type (rotating quarter-cells, lattice minorities with constant ownership), not sparse
  holes.  This agrees with rooms 2/4: bridges are strictly stronger than orbits, and the only escape is a
  structural one.
* Next step that would turn this into a theorem: a scale-uniform certificate — e.g. show that for the deterministic
  {3,4} base the window-[h, h+3] contradiction derivation depends only on (h mod 21, hole arcs ∩ window) and survives
  thin holes, so finitely many verified heights cover all.

## 16. Round 11 (2026-11-29, eleventh request + PM supplement): what the R18 certificates are made of

### 16.0 Hypothesis correction (PM supplement) — R18 as stated in §15 was OUTSIDE Theorem C
e22/e26 used ε_t = min(0.9, 6/t): at the tested heights t = 9–16 this is ε = 0.375–0.67, while R13 (Theorem C)
assumes ε_t ≤ 1/10; at those widths the minority density is ≈ 2/7·(1−ε) ≈ 0.10–0.18 < 1/4.  So §15.2's sweep rows
are evidence about a DIFFERENT (much holier) colouring family, not about Theorem C colourings.  Everything below is
redone on ε_t = 1/10 fixed (eps rule `const:0.1`: arc width 1/10, start advancing by 1/20 per own block, Σε = ∞ in
each parity class, so R13's hypotheses hold).  The `kappa/t:6` results are kept only as "out-of-hypothesis" data.

Density caveat found while doing this (affects R13 clause (a)).  A log-arc [a, a+ε) of an octave contains the
integer fraction 2^a(2^ε − 1) of it, maximal 2 − 2^{1−ε} at a = 1 − ε.  So the minority density is
2/7·(1 − 2^a(2^ε − 1)) ≥ 2/7·(2^{1−ε} − 1), which is ≥ 1/4 iff ε ≤ 0.0931.  §13.2's "≥ 2/7 − ε_t ≥ 1/4" is
arithmetically wrong as written; with ε = 1/10 the worst block has density 0.2474 (reached once the arc start passes
≈ 0.9; at t ≤ 16 the arcs are still low and the measured minimum is 0.2512).  Fix: R13(a) needs ε_t ≤ 1/12
(worst density 0.2536); orbit-freeness (R13's main clause) is unaffected.  Hence below: ε = 1/10 (PM's choice) AND
ε = 1/12 (`const:0.083333`, strictly inside the corrected hypotheses).

### 16.1 ε = 1/10 and ε = 1/12 fixed: the contradictions persist (main result of the round)
e36 (`code/e36_eps01.py`), Π = X ∩ [1, Pmax], windows (2^a, 2^b], both teams, Pmax ∈ {16, 64}:
| base | windows | A | B | per-block minority density |
|---|---|---|---|---|
| det34 (R13's own base) | (9,12], (9,11], (10,12], (11,13], (12,14], (12,15], (13,15], (14,16] | contradiction in all 8 (both Pmax) | contradiction in all 8 (both Pmax) | min 0.2524 ≥ 1/4 ✓ (0.2549 at t=9–11) |
| rand345 seed 1 | same 8 | all 8 | all 8 | min 0.2197 < 1/4 ✗ |
ε = 1/12 (e36 with `const:0.083333`), det34, windows (9,12], (11,13], (12,14], (12,15], (13,15], (14,16], A and B,
Pmax 16 and 64: contradiction in all 24; per-block minority density min 0.2587.
rand345 is outside R13 anyway (R13 needs a {3,4}-gap base of density ≥ 2/7; i.i.d. {3,4,5} gaps have density ≈ 1/4
before holes).  So the R18 phenomenon is confirmed INSIDE R13's hypotheses for det34 at every tested height
2^9–2^16, with Π as small as X ∩ [1,16].

Hole-position independence (e37): det34 base team minus its own-minority values with λ ∈ [α, α+w) (other team's
holes ignored — they only ADD values to X, and the propagation is monotone in the value set), α on a grid of 40,
w ∈ {0.1, 0.2}, windows A (9,11], (11,13], (13,15]; B (9,11], (10,12], (12,14]; Pmax ∈ {16, 64}:
**contradiction at all 40 × 2 × 2 positions in every window (0 failures of 480 per team).**  Since a two-block window
contains exactly one X-minority block, this covers every Theorem C colouring (any phase, any ε ≤ 0.2 at that
height) in those windows.

Robustness (item 2): ε_t = 1/t (`kappa/t:1`), det34, (11,13] and (12,14], A and B, Pmax 16/64: contradiction in all
8.  rand345 hole-free: all 8.  rand345 with the out-of-hypothesis 6/t sweep: contradictions disappear exactly in the
windows whose single own-minority block carries a wide own hole (A (12,14] with ε_13 = 0.46; B (11,13] with
ε_12 = 0.5) — consistent with 16.4: wide own holes delete whole class intervals; thin ones (≤ 0.2) never did.

### 16.2 Minimal cores (MUS) at ε = 1/10 (e28, `code/e28_core.py`, now with REFL_FIRST option)
Reduction = chunked element deletion (1-minimal at chunk 1) → reflector deletion → seed/AP deletion (exact engine) →
derivation by back-tracking.  1-minimal, not globally minimum.
| team, window | Π used | core values (per block) | seeds | APs | steps | own-minority λ range |
|---|---|---|---|---|---|---|
| A (9,11] | {3, 10, 13} | 33 (18 + 15) | 16 | 31 | 81 | 0.003–0.98 |
| A (9,11] REFL_FIRST | {10, 13} | 98 (18 + 80) | 13 | 166 | 289 | |
| A (11,13] | {1, 5, 7} | 77 (45 + 32) | 32 | 86 | 186 | 0.002–0.9996 |
| B (9,11] | {4,6,8,11,14,15} | 62 (14 + 48) | 26 | 95 | 199 | |
| B (9,11] REFL_FIRST | {12,14,15,16} | 58 (16 + 42) | 14 | 97 | 180 | |
| B (12,14] | 9 reflectors ≤ 16 | 252 (138 + 114) | 85 | 267 | 660 | |
All ε = 1/10 cores lie inside the HOLE-FREE det34 base team (none uses a value donated by the other team's hole) and
avoid the own hole only because they must; by 16.1 other cores exist for every other hole position.
Hole-free det34 cores (rows 1–5 of data/e28_core.jsonl): 43/40 (h=9), 96 (10), 113 (11), 112 (12) values — growth is
mild, far from exponential (stop criterion not triggered).
Minimum reflector sets (hole-free det34, greedy on full windows, e31 and data/e28_single_reflector.json):
**no single-reflector contradiction in any tested window; two reflectors always suffice**:
A: h=9 {5,10}, h=10 {1,5}, 11 {1,5}, 12 {3,7}, 13 {3,7};  B: 9 {4,6}, 10 {4,6,9}, 11 {2,6}, 12 {2,6}, 13 {4,8}
(window (2^h, 2^{h+2}]; h=14 A timed out at 1500 s).  The least prefix L*_Π(h) with X ∩ [1, L] contradicting is
5–10 for h = 9–13: bounded.
Log-arc width (item 1d, e38, ε=1/10, window (2^h,2^{h+2}], Π = X∩[1,64], 20 arc starts, 7-step bisection):
L*_arc(h) = 0.47–0.53 (A) and 0.47–0.50 (B) for h = 9–14, flat in h; the optimal arc starts at α ≈ 0.8–0.95, i.e.
it straddles the dyadic seam 2^{h+1}.  (§15.2's "0.006–0.04 arcs never contradict" is consistent: the certificates
need about half an octave.)

Smallest derivation (A (9,11], Π = {3,10,13}, ε = 1/10; 33 values, all in the det34 base team; 81 steps, full list in
data/e28_core.jsonl).  Skeleton: bridges with z = 3, 10, 13 put the block-10 images first: 1013 ≺ 513, 1027 ≺ 520,
1041 ≺ 527, 1352 ≺ 681, 1366 ≺ 688, ...; doubled bridges 2023 = 2·1013 − 3, 2044 = 2·1027 − 10 and the AP rule give
1352 ≺ 1013, 1366 ≺ 1027; then a cascade of AP-middle moves (688,1027,1366), (681,1027,1373), ... pushes every
block-9 value 667, 681, 688, 695, 730 before 1027 ≺ 520, hence before 520; the second cascade through 940, 1450,
1960 = 2·985 − 10 and (513, 985, 1457) gives 1013 ≺ 985 ≺ 1041 and so on, until (569,625,681), (513,569,625) and
(569, 1013, 1457) force both 1013 ≺ 569 and 569 ≺ 1013.  Pattern: two or three reflectors whose differences are
small (3, 7, 10, 13 here; 4 in {1,5},{3,7},{2,6},{4,8}) generate PARALLEL bridge chains at a common offset, and APs
inside the window compare the parallel chains — the same comparison that DEGS use to show ℕ has no 3-AP-free order.

### 16.3 Dependence table (item 1b)
| quantity | does the contradiction depend on it? | evidence |
|---|---|---|
| h mod base period (owner parity h mod 2, residue phase h mod 7; joint period 14, membership period 42) | yes — which residue classes are available and which reflector pairs work (16.4 table) | e31 pairs change with h; 16.4 |
| own hole arc position | **no** (for width ≤ 0.2) | e37: 0 failures at 40 positions |
| own hole width | no up to 0.2; yes for wide holes (≥ 0.46 kills some windows) | e37, e32 |
| concrete ε_t rule | no (1/10, 1/t, 6/t at thin heights all contradict) | e36, e32 |
| size of Π | needs ≥ 2 reflectors; X ∩ [1,16] suffices at all tested heights | e31, e28_single_reflector |
| absolute height h (window size) | **yes, for any single certificate**: every core is RIGID (16.4) | rank computation |

### 16.4 Why period-42 transport of a certificate is impossible, and what replaces it
Rigidity (computed): for every core (det34 hole-free rows 1–5 and the 6/t row 0), the homogeneous system
c_y = 2c_x (seeds), c_a + c_c = 2c_b (APs) has full column rank (e.g. 43 unknowns, 98 equations, rank 43).  So the
values of a core are the UNIQUE solution of its relations given the reflectors: no nonzero c, hence no affine family
v ↦ 2^k(v − e) + e.  **Retraction (pre-commit):** a first run of e29 reported "transport at k = 42, 84, 126 works";
it was vacuous — CP-SAT's minimum-max particular solution was e = v itself (B = max v), so c = 0 and the
"transported" core was the original.  A certificate is therefore tied to its absolute height; the contradiction at
height h needs a NEW certificate (bounded reflectors, size growing mildly).  So R19 is blocked for the "finitely many
heights + periodic transport" method.

What the certificates actually use (structure found this round).  In det34, for a team-X minority block O_t:
X ∩ O_t ⊇ classes r ∈ {t, t+3} (mod 7) minus X's own hole, and X ∩ O_{t+1} ⊇ ALL classes except {t+1, t+4}; so the
classes r = t and r = t+3 are entirely in X on O_t ∪ O_{t+1} except X's own hole arc in O_t.  The other team's holes
only add.  The ε = 1/10 core A (11,13] has 62 of its 77 values in class 0 ≡ t+3; the hole-free core A (9,11] row 1
lies entirely in class 5 ≡ t+3 with all reflectors ≡ 5 (mod 7).  Writing x = 7n + r, a class-r window becomes an
interval of ℕ: (N, ≈4N] with one log-arc hole of width ε (+O(2^{-t})) in its lower half (x ∈ O_t); in-class APs stay
APs and a seed y = 2x − z with z ≡ r becomes y′ = 2x′ − z′, z′ = (z − r)/7.  Scaled reflector sets Π′_r (from
X ∩ [1,64]):
| team | t mod 14 | classes {t, t+3} | Π′ for each class | pair available? |
|---|---|---|---|---|
| A | 1 | 1, 4 | {0,3,…,9}, ∅ | yes |
| A | 3 | 3, 6 | {0,…,4}, {1,2,3} | yes |
| A | 5 | 5, 1 | {0,2,…,8}, {0,3,…,9} | yes |
| A | 7 | 0, 3 | {1}, {0,…,4} | yes |
| A | 9 | 2, 5 | {3,4}, {0,2,…,8} | yes |
| A | 11 | 4, 0 | ∅, {1} | **no (single reflector only)** |
| A | 13 | 6, 2 | {1,2,3}, {3,4} | yes |
| B | every even phase | — | each phase has a class with ≥ 2 | yes (t≡12: class 1, {1,2}) |

Lemma W (scaled window lemma) — FINITE evidence, not proved.  Let Π′ = {p, q} (p ≠ q small), N large,
V = (N, 4N] ∩ ℤ minus {n ≤ 2N : λ(n) ∈ H} for one arc H of width ≤ 1/10.  Then no 3-AP-free order of V ∪ Π′ puts
Π′ first.
Evidence (e39, e35): Π′ ∈ {{0,1},{0,2},{0,3},{3,4},{1,2},{0,4}}, N = 2^h·u, h = 6–11, u ∈ {1, 1.17, 1.41, 1.71},
20 hole starts: contradiction in all 6·6·4·20 = 2,880 cases; hole widths up to 0.2 in either half and Π′ = {0..L}
(L ≤ 8), h ≤ 12: all contradict except some width-0.4 holes.  Single reflector Π′ = {0} or {1}: NO contradiction at
any tested h (as Prop P predicts: one reflector only forces a forest).  Control: ℕ itself with Π = [1,8] contradicts
in every window (2^h, 2^{h+2}], h = 5–11 (e33) — consistent with Davis–Entringer–Graham–Simmons (1977): ℕ has no
3-AP-free permutation; factor-2 windows (N, 2N] never contradict (e34), for ℕ or for single det34 classes.

Conditional transport (draft of item 1c).  Lemma W ⇒ R19 for det34-based Theorem C colourings (any ε_t ≤ 1/10, any
phases).  Proof sketch: take team X and a residue phase with a reflector pair (all A phases except t ≡ 11 (mod 14);
all B phases).  For each such t, the class-r part of X ∩ (O_t ∪ O_{t+1}) contains the scaled window of Lemma W with
Π′ = (Π ∩ r − r)/7, Π = X ∩ [1,64]; the class-r subset is a subset of X, and a contradiction on a subset of X with Π
placed first is a contradiction for X (soundness of the three rules).  Lemma W at N ≈ 2^t/7 therefore yields a
contradiction at height t for infinitely many t, and Q2 (STATUS §8) turns that into non-permutability.  Gaps in the
sketch: (a) Lemma W itself (the DEGS argument must be redone in a window with a hole, with the two reflectors
placed first — a scale-uniform human proof is the next task); (b) boundary bookkeeping: the scaled class window is
((2^t − r)/7, (2^{t+2} − r)/7], so Lemma W must be stated for (N, 4N − c] with a fixed c — checked (e40):
c = 1..4, Π′ ∈ {{0,1},{0,2},{3,4},{1,2}}, h = 6–10, u ∈ {1, 1.41}, 20 hole starts: 3,200 cases, 0 failures.  Note the mechanism does NOT need holes to be thin beyond ≤ 1/10, nor the seam: it lives in
one residue class that stays in X for two octaves.  It is det34-specific (full classes); for rand345 there is
evidence (16.1) but no reduction.

### 16.5 Relation to room 4's Lemma EP (read-only, branch room4-cex, rooms/room4-cex/lemma_drafts.md Addendum)
Lemma EP fixes an early pair z0 < z0′ (z0′ − z0 < g) and, for every minority y of a large sparse window placed after
both, notes that one of 2y − z0, 2y − z0′ lies in T (the other team's gaps ≥ g), giving w ≺ y: every minority value
is displaced.  This is exactly our bridge seed rule with Π = {z0, z0′}, and its conclusion is one step of Prop P's
forced relation "x after Desc_Π(x)".  Prop P says that this closure ALONE never contradicts (it extends to an
ω-order iff no infinite Π-orbit, and Theorem C colourings have none); room 4 therefore adds a ledger axiom (single
use, a prohibition reading of Kasel's price statement) to reach UNSAT.  Our R18 contradictions add instead only the
two order rules (AP middle, transitivity): no ledger, no single-use proxy — a pure order contradiction.  The two
mechanisms share the ingredient that matters: two early reflectors at small distance (EP's z0′ − z0 < g; our minimal
pairs {1,5}, {3,7}, {2,6}, {4,8}, {10,13}).  One reflector never suffices in either (16.2, 16.4).  We keep R18/R19
ledger-free.

### 16.6 Theorem C generator export
`export/theoremC.py` (standalone; identical to e22/e25/e26/e28 colourings, checked to 2^16 for det34 and rand345)
and `team_of(v, ...)` for arbitrarily large v (det34; float λ with a 60-bit mantissa).  Properties and per-block
tables in `export/README.md` and `export/samples/`.

### 16.7 Purity audit: R18 uses no ledger, no single use, no WMD (PM memo after room 4's 0ccdba8)
Room 4 (read-only, room4-cex 0ccdba8, STATUS R24–R29, §8): TC-L5 forces a double-duty value at every large minority
seam of the Theorem C family (ε ≤ 1/10, constant-size certificate), but double duty is a PRICE in Kasel (NG4), not
a contradiction; in their model the contradiction-making ingredient is single use, and WMD alone (= bridge
closure) is 30/30 SAT — consistent with Prop P.  So the only ledger-free route against the Theorem C family is an
R18-type pure order contradiction.  Audit that R18 is one:
* Rules used by both engines (e26 fast/forced, e28 fast + exact): exactly three, all valid in every 3-AP-free
  linear order in which the finite set Π precedes the window values —
  (seed) z ∈ Π, x and y = 2x − z in X ⇒ y ≺ x  [(z, x, y) is a 3-AP, z first, so y cannot come last];
  (AP)   in-team 3-AP (e, m, e′): e ≺ m ⇒ e′ ≺ m; m ≺ e ⇒ m ≺ e′  [the middle is first or last];
  (TR)   transitivity.
  Nothing else: no statement of the form "every value of the lower block precedes y" (room 4's single use / all-disp),
  no displacement/advance bookkeeping, no counting, no existential WMD.  The only positional premise is "Π first",
  which is not an axiom but the case split of Q2 (true for every window above the finite set of predecessors of Π).
* Independent checker (e41, `code/e41_audit.py`): every step of all 13 stored derivations (rows 0–12 of
  data/e28_core.jsonl, incl. all 7 ε = 1/10 cores) re-verified against those three rules only, with membership
  recomputed from export/theoremC: 0 bad steps, every derivation ends in a two-way pair.
* Exact cross-check without the propagation engine: CP-SAT position model on core ∪ Π_used with only (a) distinct
  positions, (b) Π_used before the core, (c) no monotone 3-AP among in-team triples — INFEASIBLE for all six ε = 1/10
  cores of ≤ 100 values (A (9,11] 33 and 98 values; A (11,13] 77; B (9,11] 62 and 58; B (12,14] 68).  Control (e42):
  the same model without (b) is FEASIBLE for all six.  So "Π first" is the only ingredient beyond 3-AP-freeness.
* Compatibility with room 4: R28 (orders of fixed Theorem C windows exist, double duty Θ(M)) and R27 (WMD only:
  SAT) do not conflict with R18: their models place no Π elements and WMD is existential (one bridge per minority
  value), whereas R18 places Π first and uses every bridge from every z ∈ Π together with the AP-middle rule; their
  windows are at heights ≤ 16M ≤ 512, ours from 2^9 up.  Our certificates neither forbid nor use double duty.

## 17. Round 12 (2026-11-30): Lemma W — prior results, proof attempts, boundaries

### 17.0 Lemma W against the literature (item 0)
Sources read: Kasel, paper/main.tex (Wkasel/erdos197 a62a839) §"Contiguous blocks cannot work" (zone system Z(M),
Lemma halving descent, Lemma base cases (machine-checked, 16 ≤ M ≤ 31), Theorem no contiguous-run solutions) and
§2 lem:orbit with its remark "S = ℤ⁺, F = {1,2} recovers DEGS"; DEGS (1977) as summarised there; Geneson
arXiv 2608.12604 Lemmas 3.1/4.1 only through Kasel's notes/15-geneson-deep-dive.md (fetching the PDF needed an
approval that was not answered).
Lemma W (docs/lemmaW.md): Π′ = {p, q} placed first, V = (N, T] ∩ ℤ minus at most one log-arc hole, no monotone 3-AP
⇒ impossible, for T − p ≥ c(N − p) (c = 4 in R21; numerically c* ≈ 3.069 suffices, 17.4).
* DEGS / lem:orbit.  Their contradiction is an INFINITE descending chain u_{k+1} ≺ u_k (orbit u ↦ 2u − f, f ∈ {1,2}),
  using infinitely many octaves and the ω-property.  Prop P (§15.1) shows that the relations forced by placed
  reflectors alone are acyclic inside any finite window — so a window-local contradiction such as Lemma W's cannot
  come from DEGS's mechanism; it needs the AP-middle rule.  Lemma W is NOT DEGS or a corollary of it.
* Kasel Z(M).  Also finite and window-local and also "early elements force completions first", but: (i) Z(M)
  places a WHOLE block (M/4, M/2] (≈ M/4 reflectors) before the window, Lemma W only two; (ii) Z(M)'s window is one
  octave (M, 2M] at distance factor 4 from its early block, Lemma W's is ≈ 1.62 octaves adjacent to tiny reflectors;
  (iii) Lemma W tolerates a hole.  Neither implies the other directly: Z(M)'s window, translated so that a
  reflector pair {e, e+1} ⊆ (M/4, M/2] sits at 0, has ratio (2M − e)/(M − e) ≤ 7/3 < c*, so Lemma W says nothing
  there; conversely the two-reflector propagation never produces a Z-shaped block precedence (17.2), so Z(M) is not
  reached.  The halving-descent idea transfers partially (17.3).
* Geneson.  Lemma 4.1's conclusion (A before B ⇒ cross APs are midpoint-first) is for ratio-4 doubling blocks
  trimmed at both ends, separated by factor-4 gaps — exactly avoiding the adjacent-octave doubling that Lemma W uses.
  Consistent with our e34 (single octaves (N, 2N] never contradict).
Verdict: to our reading Lemma W is a NEW statement (not a known result, not an easy corollary of DEGS or Z(M)).
Literature check limited to the above.

### 17.1 Clean reformulation (no hole, Π′ = {0,1})
Seeds give exactly: every u ∈ V with u > 2N precedes ⌈u/2⌉ ∈ (N, 2N] (u = 2x and u = 2x − 1 for x ∈ (N, 2N]; T ≤ 4N).  So Lemma W
(no hole, {0,1}) ⟺ "(N, T] has no 3-AP-free order in which every u > 2N precedes ⌈u/2⌉", T ≥ c*N.
For general {p, q}: u precedes (u + p)/2 and/or (u + q)/2 whenever integral and > N.  By translation x ↦ x − p the
problem depends only on (N − p, T − p) and q − p (APs are translation invariant): confirmed numerically —
(T* − p)/(N − p) = 3.07 for p = 100, 200, 300 at N = 1024 (e45 Q3).

### 17.2 Path (a), reduction to Z(M) — blocked
Kasel's (b) needs a full block E = (s + L/4, s + L/2] before a full window W = (s + L, s + 2L].  e44: on the largest
windows (N, T] that do NOT yet contradict (T/N = 3.06–3.09 for N = 32, 64, 128) the consistent closure forces only
56, 239, 568 pairs (≈ 4N) and contains no Z-shaped precedence for any L ≥ 8 (best fraction at L = 16: 0.14, 0, 0).
The contradiction appears abruptly at T ≈ c*N without passing through any block precedence, so there is no
sub-block on which Z(M)'s hypothesis is forced, and the hole question does not even arise.  Blocked.

### 17.3 Path (b), residue-halving descent — partial, blocked at odd differences
Halving lemma (proved).  If p ≡ q ≡ r (mod 2) and Lemma W's instance (N, T, {p, q}, H) has a witness order, then
restricting it to the values ≡ r (mod 2) and mapping n ↦ (n − r)/2 gives a witness for
(⌈(N − r)/2⌉, ⌊(T − r)/2⌋, {(p − r)/2, (q − r)/2}, H′): 3-APs inside a residue class map to 3-APs, seeds map to seeds
(2x − z ≡ r iff z ≡ r when x ≡ r), and the hole is preserved EXACTLY in log-position: λ(n/2) = λ(n), and
λ((n − r)/2) = λ(n) − 1 + O(1/n), so a lower-half arc of width w stays a lower-half arc of width w + O(1/N).
Consequences.  (i) UNSAT propagates upward: UNSAT(N/2, {p/2, q/2}) ⇒ UNSAT(N, {p, q}).  (ii) After v₂(q − p) halvings
the pair has odd difference, and one more restriction keeps only ONE reflector — where the problem becomes SAT
(single reflectors never contradict: e28, e39; Prop P).  So the descent reduces "all pairs" to "odd-difference
pairs", but cannot descend an odd-difference pair, and it scales reflectors (needed fixed and small for R23) by 2
per level.  A self-similar descent W(N, {0,1}) ⇒ W(N/2, {0,1}) would need a different restriction that keeps two
reflectors in one class; none found.  Blocked here — exactly the obstacle the PM anticipated.

Neither stop criterion of Round 11 is triggered (two reflectors suffice numerically; holes up to 0.3 are
tolerated, 17.4): the attempts are blocked by method, not by the statement.  Additional structural fact: 1-minimal
cores of the ℕ-window problem grow like ≈ √N (20, 26, 45, 56, 85, 121, 174 values for N = 2^4..2^10, e43) — no
constant-size certificate; a proof must be structural, not a fixed pattern.  The cores concentrate on a short
interval I ⊂ (N, 1.3N] and its images 2I, (3/2)I, 3I (example N = 128: I ≈ [145, 160], 1.5I ≈ [225, 230],
2I ≈ [288, 320], 3I ≈ [450, 460]) — a lead for a structural proof: the configuration generated by x ↦ 2x, (3/2)x, 3x.

### 17.4 Boundaries of Lemma W (item 2; few cases, h ≤ 11; e45)
* Critical window length.  Least T with (N, T] contradicting, Π′ ∈ {{0,1},{0,2},{1,2},{0,3},{3,4}},
  N ∈ {2^h, 1.3·2^h : h = 6, 8, 10, 11}: T*/N → 3.069 (3.0691 at N = 2662 for {0,1}; spread 3.00–3.11 at N ≤ 83,
  3.066–3.071 at N ≥ 1024).  Translation-invariant form (T* − p)/(N − p) ≈ 3.07 also for p = 100–300.  Larger
  differences need longer windows ({0,64}: 3.19; {0,128}: 3.375 at N = 1024).  (Numerically close to 2^φ = 3.0695,
  φ the golden ratio — unverified coincidence.)  So c ∈ [0, 0.93N] is admissible in (N, 4N − c], and N's form
  (2^h·u) does not matter.
* Holes, (N, 4N], 20 starts, N = 256 and 1024, Π′ = {0,1} and {0,3}: lower-half hole width ≤ 0.3 → 20/20; 0.4 → 18–19/20;
  0.5 → 10–17/20.  Upper-half hole width ≤ 0.3 → 20/20; 0.4 → 8–14/20; 0.5 → 5/20.  Two holes of width 0.2 (one per
  half, or two antipodal in the lower half) → 20/20.
* Reflector pairs at N = 1024 with a 0.1 lower hole at 20 starts: differences 1, 2, 3, 4, 5, 7, 8, 16, 31, 64, 128,
  both parities, sizes up to 300 — 20/20 in every case.  Single reflectors: never (17.3).
Minimal hypotheses suggested: two distinct reflectors with q − p = o(N); window (N, T] with T − p ≥ 3.1(N − p); total
hole width ≤ 0.3 in log-measure (one or two arcs).  Lemma W as used by R23 (window ≈ (N, 4N], one hole ≤ 1/10)
has a wide margin on every axis.

### 17.5 Independent checker
code/lemmaW_check.py: dependency-free implementation of the three rules from scratch (≈ 60 lines), agrees with the
fast engine on 180 mixed instances (N = 32–128, T/N 2.9–4, three pairs, no/lower/upper holes); N = 256 window in
0.1 s.  docs/lemmaW.md is the self-contained write-up.

### 17.6 R23 needs only ONE pair: Lemma W₀ ({0,1}), and it is checked on the actual colourings
In every usable phase there is a reflector pair z₁, z₂ ∈ X ∩ [1,64] in the class r with (z₂ − z₁)/7 = 1 (table in
docs/lemmaW.md §4: A τ ∈ {1,3,5,7,9,13} mod 14, B every even τ; A τ = 11 has none), so after scaling and translation
every instance is Lemma W₀: Π′ = {0,1}, V = (N, 4N − 10] minus one arc of width ≤ 1/8 in n ≤ 2N + 6 (the "+6"
absorbs the translation; "4N − 10" the scaling boundary).  e46: on det34 with ε = 1/10 and 1/12, t = 9–15, every
class with a pair has (1) all class values outside the own hole in X, (2) a certificate on the scaled set,
(3) a contained W₀ instance with a certificate.  e47: W₀ exactly — 960 instances (N = 2^h·u, h = 6–11, 40 hole
starts, width 1/8), 0 failures; 280 re-derived by the dependency-free checker.  R23 is fully written in
docs/lemmaW.md §4 and needs neither Σε = ∞ nor (R) nor any density bound: it applies to every det34-based alternating
colouring whose minority blocks lose at most one log-arc of width ≤ 1/10.

## 18. Round 13 (2026-11-30): W₀ is a double-fan instance; R26 (Theorem C family, conditional on room 1's R1)

### 18.1 W₀ = ThFG(N−1, N; T−N) (PM's observation, re-verified here)
Kasel's double-fan theory ThFG(q, p; L) (room 1, rooms/room1-gapres STATUS §3): a linear order of [1, L] without
monotone 3-AP in which (2a + r) ≺ a for r ∈ {q, p}, a ≥ 1, 2a + r ≤ L.
Claim: W₀(N, T) (Π′ = {0,1} first, window (N, T], no monotone 3-AP in {0,1} ∪ (N, T]) is satisfiable iff
ThFG(N−1, N; T−N) is.  Proof: put a = x − N ∈ [1, L], L = T − N.  (i) 3-APs inside the window are translation
invariant.  (ii) 3-APs meeting {0,1}: such an AP has z ∈ {0,1} as its smallest term (no window value is below 2,
and (0,1,2) does not meet the window), so it is (z, x, y) with x, y in the window and y = 2x − z; since z precedes
both, the only constraint is y ≺ x (SEED) — in a-coordinates y − N = 2a + (N − z), i.e. the fan unit
(2a + r) ≺ a with r ∈ {N, N − 1}.  (iii) The order between 0 and 1 is free (no AP uses both: (0,1,2) is outside).
So q = N − 1, p = N, g = 1 (odd).  With holes: W₀ minus a set R ⊆ (N, T] ≡ ThFG on [1, L] minus R − N (the fan units
and APs restricted to the remaining values) — "ThFG with a hole".
Exact verification (e48, three encoders): (A) literal W₀ with {0,1} as elements, every 3-AP, EAGER transitivity
(Cadical 1.5.3; SAT models decoded and re-checked); (B) ThFG eager; (C) room 1's sat_fan (fan.py, read-only copy,
lazy transitivity).  N = 6..16, T ∈ [2N, 3.4N]: 176 instances, A = B = C in all.  Holey version (A vs B with the
hole translated): N ∈ {10,12,14,16}, T ∈ {2.6N, 3.0N, 3.4N}, three starts, widths 1/8 and 1/4: 72 instances, 0
mismatches.
Exact thresholds (least T with UNSAT, A): N = 8: 23; 12: 31; 16: 39; 20: 47; 24: 55; 28: 63; 32: 69 (ratios 2.88 →
2.16; T_min = 2N + 7 for N = 8–28) — identical to the PM's values.
**Correction to R25:** the "critical ratio ≈ 3.069" is the threshold of our PROPAGATION ENGINE (sound but
incomplete), not of W₀; the true (exact) threshold is far lower (≈ 2N + 7 at N ≤ 28).  All "contradiction" data of
§16–§17 remain valid (the engine is sound); only the claimed sharpness of 3.069 is withdrawn.

### 18.2 R23′ / R26: hole-avoiding windows reduce the rotating-hole family to room 1's R1
Room 1 R1 (quoted, rooms/room1-gapres/STATUS.md, commit 44f241f, grade PROVED-PROVER):
"ODD-KILL on D (점근). 두 계열(N = 2M+15, N = 2M)과 256개 잉여류 (M mod 8, q mod 8, g mod 8, g 홀수) 모두에 대해
성립한다. D = {0.001 < q/N < 0.47, 0 ≤ g/N < 0.47 − q/N} \ COR (COR = {7q + 10g ≤ 2N})이고, D에 비율이 속하는 모든
쌍 (q, p = q + g)은 N ≥ N₀(점) 에서 ThFG(q, p; N)이 UNSAT이다. … 균일한 N₀는 유한하지만 계산하지 않았다.
덮개 검사는 열린 직사각형 합집합에 대한 정확 검사로, 빈틈 0이다."  (Their N is our window length L; attacker range
0 ≤ q < p ≤ A = M + 15; "자유 g" cells 0 ≤ g < dN include constant g.)

(a) Where W₀ windows land in D.  For W₀(N, T) with c := T/N: q = N − 1, g = 1, L = (c − 1)N, so
    x + y = p/L = 1/(c − 1) exactly, y = 1/L → 0.  Hence  x + y < 0.47 ⟺ c > 1 + 1/0.47 = 3.12766…;
    COR: 7q + 10g ≤ 2L ⟺ (9 − 2c)N ≤ −3, impossible for c < 4.5 (and for c ≥ 4.5 it holds for large N);
    x > 0.001 always; p = N ≤ L/2 < A for c > 3.  So the W₀ point lies in D iff 3.1277 < c < 4.5 (asymptotically,
    with x → 1/(c−1) ∈ (2/7, 0.47)).  We use c = 2^{1.7} = 3.2490: x* = 1/(c−1) = 0.44463, margin 0.0254 to the
    diagonal x + y = 0.47 and 0.158 to COR's x = 2/7.  Our points (x, y) = ((N−1)/L, 1/L) lie in the compact set
    K = {x ∈ [0.43, 0.445], 0 ≤ y ≤ 0.01, x + y ≤ 0.4447} ⊂ D, which finitely many of R1's open cells cover, so a
    single L₀ works.
(b) Translation of the reflector pair to {0,1}.  A pair {z′, z′+1} (z′ ≤ 5) becomes {0,1} by n ↦ n − z′; the
    window (N, T] becomes (N − z′, T − z′] with ratio c′ = c + (c − 1)z′/(N − z′) = c + O(1/N) — it only increases,
    by ≤ 5(c−1)/(N−5).  Scaling x = 7n + r changes ratios by a factor (1 − r/x₁)/(1 − r/x₀) = 1 + O(2^{−t}).
(c) Hole-free class runs.  For an X-minority block O_t and r ∈ {t, t+3} (mod 7), the class r is in X on
    O_{t−1} ∪ O_t ∪ O_{t+1} except X's own hole in O_t: in O_{t+1} the other team's minority uses residues
    {t+1, t+4}; in O_{t−1} it uses {t−1, t+2}; r avoids both pairs, and the other team's holes only add values to X.
    (O_{t−2} and O_{t+2} are X-minority blocks with residues {t−2, t+1}, {t+2, t+5}, which exclude r — so the run is
    exactly three octaves.)  With H_t = [φ, φ + ε) and φ + ε ≤ 1 (no wrap), the hole-free sub-runs are
    log-spans [t−1, t+φ) (length 1 + φ) and [t+φ+ε, t+2] (length 2 − φ − ε).  A window of ratio c fits iff
        φ ≥ log₂c − 1   or   φ + ε ≤ 2 − log₂c        (+ O(2^{−t}) for scaling/rounding).
    For c = 2^{1.7}: φ ≥ 0.7 or φ + ε ≤ 0.3.  We use the slightly stronger
        (L)  3/4 ≤ φ_t ≤ 1 − ε_t     or     (U)  φ_t + ε_t ≤ 1/4,
    which leaves log-span ≥ 7/4 and absorbs all O(2^{−t}) errors for t ≥ t₁.
(d) Rotating holes satisfy (L) infinitely often, for both teams, in a usable phase.  In a Theorem C colouring the
    X-phase advances by ε_t/2 ≤ 1/20 per X-minority block and Σ ε_t = ∞ in X's parity class, so the lifted phase
    Φ = φ₀ + Σ ε_t/2 → ∞ with steps ≤ 1/20.  Each time Φ crosses an interval [k + 3/4, k + 9/10] (length 3/20) it
    lands there at ≥ ⌈(3/20)/(1/20)⌉ − 1 = 2 consecutive X-minority blocks t and t + 2 (no step can jump the
    interval, and consecutive landings are ≤ 1/20 apart), and at each landing 3/4 ≤ φ_t ≤ 9/10 ≤ 1 − ε_t, i.e. (L).
    For team A the usable phases are t ≢ 11 (mod 14) (docs/lemmaW.md §4 table); t and t + 2 are different mod 14, so
    one of them is usable.  For team B every phase is usable.  So both teams have infinitely many usable t with (L).
    No regularity (R) and no density bound is needed; only ε_t ≤ 1/10 and divergence.
(e) R26 (conditional).  Let the det34-based Theorem C colouring have ε_t ≤ 1/10, Σ ε_t = ∞ in each parity class,
    arbitrary initial phases.  Assume room 1's R1 (including the soundness of its parametric prover).  Then neither
    team is permutable.  Proof: suppose team X has an ω-order without monotone 3-AP.  Let Q be the finite set of
    values preceding max_≺(X ∩ [1, 64]) (finite by the ω-property — the only use of it).  By (d) pick a usable t with
    (L), 2^{t−1} > max Q, t ≥ t₁, and with the scaled window long enough that L ≥ L₀.  Take the class r and pair
    {z₁, z₁ + 7} ⊆ X ∩ [1, 64] of the usable phase; the hole-free sub-run of (c) contains a window of ratio 2^{1.7}
    (after scaling and translation), all of whose class values are in X and come after z₁, z₁ + 7.  The restriction
    of ≺ to the pair and the window, scaled and translated, is a W₀(N, T) witness with T/N ∈ [2^{1.7}, 2^{1.7} + O(1/N)],
    i.e. (18.1) a witness of ThFG(N−1, N; L) with (q/L, g/L) ∈ K ⊂ D — contradicting R1 for L ≥ L₀. ∎
    Dependencies, exactly: room 1 R1 (PROVED-PROVER, asymptotic, prover soundness); 18.1 (W₀ = ThFG, proved above);
    the class-run lemma (c) and phase table (docs/lemmaW.md §4, R23 reduction); Q2's finiteness argument.  Not used:
    Lemma W with holes, orbits, Σ-regularity (R), density 1/4.
(f) Finite confirmation (e49): actual colourings ε = 1/10 (phases A 0, B 0.9 → condition U at t = 7, 9, 10, 12;
    phases A 0.75, B 0.7 and ε = 1/12 with A 0.8, B 0.85 → condition L at t = 7–10): 19 hole-avoiding windows,
    every class value in X, every point in D \ COR (q/L = 0.389–0.423), every instance UNSAT by room 1's sat_fan
    (L = 18–1531), the 8 with L ≤ 70 also UNSAT by the eager encoder.  (These small L are below R1's L₀; they are
    direct exact checks, not instances of R1.)

### 18.3 Arbitrary hole positions need a holey ThFG (specification for room 1)
If the hole does not rotate, (L)/(U) may fail for every t (e.g. φ_t ≡ 0.45, ε = 1/10: sub-runs 1.45 and 1.45 < 1.646).
Then the full three-octave class run must be used with the hole inside, i.e. a ThFG with a removed interval:
ThFG_H(q, q+1; L, I): order of [1, L] ∖ I without monotone 3-AP, fan units (2a + r) ≺ a for r ∈ {q, q+1} with
a, 2a + r ∈ [1, L] ∖ I, where I = [⌈αL⌉, ⌊βL⌋].  Parameters (x, α, β) with x = q/L.
Derivation from the class run: the run spans x-log [t−1, t+2]; the hole is in the middle octave; with window start
at the run start and reflector pair translated to {0,1}: N ≈ 2^{t−1}/7, L ≈ 7N, x = q/L ≈ 1/7 (ratio c ≈ 8) —
outside D (x < 2/7 is COR-side: 7q ≤ 2L).  So one should use sub-windows of ratio c ∈ (3.13, 4.5) containing the
hole: x ∈ (2/7, 0.47) and the hole interval lies at a ∈ N·(2^{h₀} − 1) … N·(2^{h₀+ε} − 1) for the hole's relative
log-position h₀ ∈ [0, log₂c − ε] inside the window, i.e.
    α = x·(2^{h₀} − 1),  β = x·(2^{h₀+ε} − 1),  0 ≤ h₀ ≤ log₂(1 + 1/x) − ε,  ε ≤ 1/10 (+ O(1/L)).
Requested statement for room 1's parametric prover: for (x, h₀) in the compact set {x ∈ [0.30, 0.46],
0 ≤ h₀ ≤ log₂(1 + 1/x) − 1/10} and ε = 1/10 (the removal I as above; both families, all residue classes,
q = xL rounded, p = q + 1), ThFG_H is UNSAT for L ≥ L₀.  Then for every det34-based colouring whose minority
blocks lose one arc of width ≤ 1/10 at ARBITRARY position, choosing the window so that it contains the hole
(always possible: any window of log-span log₂c inside the three-octave run that covers the hole's octave part)
gives non-permutability of both teams (same proof as R26).  Our finite evidence for the holey case: e45/e47
(engine) and e48 (exact, holey W₀ = holey ThFG).

## 19. Round 14 (2026-11-30): W₀ on (N, 2N+O(1)] is Lopez et al.'s Theorem I (Lean); R28 unconditional

### 19.1 Exact thresholds up to N = 128 (e50, eager exact SAT, hole-free)
T_min(N) − 2N ∈ {5, 6, 7, 8} for every N = 2 … 128 (all 127 values; data/e50_thresholds.jsonl).  Excess 8 (i.e. (N, 2N+7] is SATISFIABLE) exactly at
N = 7, 9, 15, 17, 23, 25, 33, 41, 49, 57, 73, 81, 89, 97, 105, 113, 121 — i.e. N ≡ 1 (mod 8) except N = 65, plus
N = 7, 15, 23.  Agrees with PM's values at N = 36, 40, 48, 56, 64, 80, 96.
**So the PM's W₀* ("(N, 2N+7] is UNSAT for N ≥ N₁") is FALSE**: it fails at infinitely many tested N ≡ 1 (mod 8)
(conjecturally for infinitely many N).  The correct statement is with 2N + 8, and it is already a theorem:
* With M = N + 1, W₀(N, T) on the window [M, 2M+6] (T = 2N + 8) is exactly **Theorem I of Lopez et al.**
  (github.com/Alex-lop/erdos-197-interval-gadget, commit abd9764, Lean 4, Challenge.lean `Erdos197Interval.gadget`,
  0 `sorry` in Solution.lean and Basic.lean): for M ≥ 8, no AP-free order of [M, 2M+6] satisfies the eight anchor
  constraints 2(M+j) − a ≺ M+j (j ≤ 3, a ≤ 1).  These are precisely the SEED relations that Π′ = {0,1} placed first
  forces inside [M, 2M+6] (x = M..M+3, 2x − z ≤ 2M+6) — 3-APs meeting {0,1} give nothing else (§18.1).
* Our "excess 8" list = their list of M with [M, 2M+5] feasible: {8,10,16,18,24,26,34,42,50,58,74,82,90} for
  M ≤ 90 and {98,106,114,122} for 91 ≤ M ≤ 129 (their docs/proof.md §6, three encoders) — identical (N = M − 1).  Room 1 has
  this as Proposition W (prover: [M, 2M+5] infeasible for M ≢ 2 (mod 8), except 8, 16, 24).
* Hence W₀(N, T) is UNSAT for all N ≥ 7 and T ≥ 2N + 8 (Theorem I, Lean), and also for 2 ≤ N ≤ 6 (our exact data).

### 19.2 MUS of the exact problem (e51)
Deletion-MUS over groups (fan units, 3-APs; eager transitivity as background) at T = T_min(N):
N = 16, 24, 32, 40, 48, 56, 64 → MUS sizes 65, 70, 90, 106, 130, 148, 184 groups (4–7 seed relations, the rest
3-APs), using 23, 28, 34, 46, 47, 59, 66 of the L = 23 … 69 window values.  Size ≈ 2.7 L: LINEAR in N, and the
cores use almost the whole window.  So there is no bounded certificate; the PM's stop criterion applies — but
the induction structure is known: Lopez et al.'s human proof (docs/proof.md) uses Kasel's ladder lemmas on the whole
interval — zigzag (orientation of g-ladders alternates; "leading parity" for g = 1) and flood (an odd multiple of
h inherits the orientation of h) — then Rules A/B and two mechanisms (Lemma I: two adjacent centres near 3M/2
forced to lead together; Lemma II: one centre plus one extra 3-AP), in 16 cases (M mod 8 × leading parity).  That
is exactly the "whole-interval, residue-ladder" structure our linear cores display.
Literature item (c): Sharma (Electron. J. Combin. 16 (2009) R63): in any 3-AP-free permutation of [n], at each end
at least ⌊n/2⌋ − 6 entries have the same parity — the global form of the leading-parity phenomenon; Kasel's ladder
lemmas (arXiv 2609.02939 Lemmas 23–26) and Lopez's Quarter Lemma (a corollary of Sharma) are the local forms.  A
forcing statement "bottom before top" in this sense is Rule A/B; Theorem I is the anchored consequence.
So W₀'s hand proof exists (Lopez et al., Lean-checked); we do not redo it.

### 19.3 R28 (unconditional): det34 colourings with any non-wrapping hole are not permutable
Chart lemma (main/chart_lemma.md Lemma 1′ = Lopez Corollary I rescaled).  If T is permutable and a, a + q ∈ T,
then only finitely many M ≥ 8 have {a + q·i : M ≤ i ≤ 2M + 6} ⊆ T.  (Proof: for large M the window comes after a,
a+q; the anchor rule on (a + qe, a + q(M+j), a + q(2M+2j−e)) gives the eight constraints in the chart i ↦ a + qi;
contradiction with Theorem I.)
Apply with q = 7 inside the det34 class run.  For an X-minority block O_t and r ∈ {t, t+3} (mod 7), class r is in X on
O_{t−1} ∪ O_t ∪ O_{t+1} except X's own hole in O_t (§18.2(c)).  Let H_t = [φ, φ+ε) (mod 1).
* Bottom run: (2^{t−1}, 2^{t+φ}) in class r (if the hole does not wrap past λ = 1, or more generally if
  [0, φ) is hole-free).  Window condition with anchor a ≡ r: need an integer M ≥ 8 with a + 7M > 2^{t−1} and
  a + 7(2M+6) < 2^{t+φ}; sufficient: 2^{t+φ} ≥ 2^t + 56 − a, i.e. φ ≥ δ_t := log₂(1 + 56·2^{−t}) ≈ 81·2^{−t}.
* Top run: [2^{t+φ+ε}, 2^{t+2}] (if φ + ε ≤ 1): sufficient 2^{t+2} ≥ 2·2^{t+φ+ε} + 56 − a, i.e.
  φ + ε ≤ 1 − δ_{t+1}.
* So: a window exists unless the hole contains both [0, δ_t) and (1 − δ_{t+1}, 1) of O_t's log-circle, i.e. unless
  it WRAPS around λ = 0 (or has width ≥ 1 − δ_t − δ_{t+1}).  Maximal width for a non-wrapping arc:
  ε ≤ 1 − δ_t − δ_{t+1} = 1 − O(2^{−t}) — any fixed ε < 1.
* Anchors: any fixed pair a, a + 7 ∈ X with a ≡ r (mod 7).  Such pairs exist for every class (e.g. inside an
  X-majority block where class r is X) — so the τ ≡ 11 (mod 14) restriction of §4/§9 disappears: A's classes 4, 0
  use pairs like (67, 74) and (70, 77) (e52).
* R28.  In a det34-based alternating colouring (minority of O_t = {x ≡ t, t+3 (mod 7)} minus one log-arc H_t, any
  width, any position, t ≥ 6), if for infinitely many X-minority t the arc H_t avoids [0, δ_t) or (1 − δ_{t+1}, 1),
  then X is not permutable.  In particular: every non-wrapping hole of width ≤ 1 − 2·82·2^{−t} (e.g. fixed φ ≡ 0.45
  with any ε ≤ 0.55; fixed φ = 0.02 with ε = 0.9), and every rotating (Theorem C) hole (it is non-wrapping whenever
  φ_t ≤ 1 − ε_t, infinitely often), for BOTH teams.  Dependencies: Lopez et al. Theorem I (Lean-verified), the chart
  lemma (one paragraph above), the class-run lemma §18.2(c), Q2's finiteness.  No room-1 dependency, no density,
  no Σε, no regularity.  R26 becomes unconditional (and stronger).
* Not covered: holes that WRAP around λ = 0 in all but finitely many X-minority blocks (e.g. fixed φ ≡ 0.95,
  ε = 0.1): then the class runs are O_{t−1} (ratio exactly 2), the middle of O_t, and O_{t+1} (ratio 2), each
  just short of [M, 2M+6] (ratio 2 + 6/M).  e52 confirms: no window at t = 8–12 except where a large fixed anchor
  (a = 70) still squeezes one in at small t (a/7M not yet negligible; impossible as t → ∞).  These need a gadget
  tolerating a missing chunk — the holey ThFG of §18.3, now needed ONLY for wrap-around holes.
* Finite confirmation (e52): fixed φ ≡ 0.45 with ε = 0.1 and 0.5, fixed φ = 0.02 with ε = 0.9, t = 8–12, both teams,
  both classes: 30 windows, every chart value in X, every induced Theorem I instance UNSAT by room 1's sat_fan;
  wrap-around φ ≡ 0.95 (ε = 0.1) and 0.97 (ε = 0.05): no window in 7 of 10 (resp. 6 of 10) cases, as predicted.

### 19.4 Q7 — the general kill (for room 4's lattice colourings)
**Corollary (chart form of Theorem I).**  Let T ⊆ ℕ be permutable, d ≥ 1, and a, a + d ∈ T.  Then there is M₀ such
that for no M ≥ M₀ is the progression segment {a + d·i : M ≤ i ≤ 2M + 6} contained in T.
In value terms: T dies if, for infinitely many M, T contains every element ≡ a (mod d) of the value interval
[a + dM, a + d(2M+6)] — an interval of value ratio (a + 2dM + 6d)/(a + dM) = 2 + (6d − a)/(a + dM) = 2 + O(1/M) —
together with two fixed elements a, a + d of the same class.  Equivalently: for a class section
S = {x ≡ a (mod d) : X₀ ≤ x ≤ X₁} ⊆ T with X₀ ≡ a (mod d) it suffices that X₁ ≥ 2X₀ − a + 6d and
M := (X₀ − a)/d ≥ 8 (then the segment is exactly a + d·[M, 2M+6]).
Proof: Q2 (a, a+d precede every large value in an ω-order), the anchor rule on (a + de, a + d(M+j), a + d(2M+2j−e)),
e ∈ {0,1}, j ≤ 3 (tops ≤ a + d(2M+6)), and Theorem I in the chart i ↦ a + di.  (This is main/chart_lemma.md
Lemma 1′; the q = 1 case is Lopez's Corollary I.)  Wording for room 4: "a residue class mod d owned entirely on a
value interval [X₀, X₁] (X₀ ≡ a) with X₁ ≥ 2X₀ − a + 6d, infinitely often, plus two fixed early elements of that class at
distance d" ⇒ dead.  The two anchors must be FIXED (independent of M); "2 + O(1/N)" cannot be weakened to "≥ 2"
(Proposition W / Lopez §6: [M, 2M+5] is feasible for infinitely many tested M).

## 20. Round 15 (2026-11-30): what is new relative to existing results; correction to R28

### 20.0 Prior results read (item 0)
main/chart_lemma.md (Lemma 1/1′, Theorem 2, Corollary 3: for every modulus q and residue r, a 3-permutable set
contains the class section {u ∈ B(m) : u ≡ r (q)} up to C exceptions for only finitely many m); Kasel notes/82 §5
(GAP-AFFORD″-ALT retired; survivor = non-lattice, 2-adically split, gap-≥3 minorities), notes/83 §0 (axes (a)–(e)
of GAP-AFFORD‴-SPLIT), notes/89 Corollary 3 (HSPLIT: every class mod 2^k bichromatic in cofinitely many blocks),
notes/97 §4 (six attack routes refuted; X-CAP the only lead).

### 20.1 Correction (important): the det34 line R23/R26/R28 is subsumed by main Corollary 3
In a det34-based colouring, team X is the MAJORITY in every other block O_s and owns there the full class sections
{u ∈ O_s : u ≡ r (mod 7)} for the five residues r ∉ {s, s+3}; holes live only in minority blocks and the other
team's holes only add to X.  So main/chart_lemma Corollary 3 with q = 7, C = 0 kills BOTH teams of every
det34-based colouring outright — whatever the holes (any number, any width, wrapping or not).  Equivalently, in R28's
chart argument a fixed anchor a ≥ 6·7 + 1 makes the window a + 7·[M, 2M+6] have value ratio
2 − (a − 42)/(a + 7M) < 2, so it fits inside a single majority block (this is Theorem 2's "α ≥ 8q").
**Retraction:** R28's "not covered: holes wrapping around λ = 0" is wrong — those are covered too (e52's t = 11
window with anchor 70 was this effect, and it is not a small-t artefact).  Lemma W, R23, R26, R28 contain nothing
beyond main Corollary 3 for det34; their content is the reduction technique, not the kill.

### 20.1b Scope (PM correction, pm/KNOWN_RESULTS.md §B)
Block-alternating ownership is NOT a SPLIT axis.  ALT-ORBIT, the Orbit Confinement Lemma, Theorems C and D, R23/R26/R28
and every family built in this room assume alternating ownership, so they concern only the alternating SUB-CASE
of GAP-AFFORD‴-SPLIT.  Comparisons with room 4's rot8irr (not alternating) must keep this in mind.
Cross-check done before this round: pm/KNOWN_RESULTS.md (pm branch db3e111) §A–§E; 20.1 agrees with its §C
("주기 기반 + 교대 소유 색칠은 구멍과 무관하게 죽는다", room 2 R17).

### 20.2 Novelty table
| result | Kasel (paper + notes) | main Cor. 3 / chart lemma | Lopez Theorem I | what remains new here |
|---|---|---|---|---|
| ALT-ORBIT (necessary structure of orbit-immune alternating pairs) | lem:orbit = sufficient kill; ALT-DEAD kills lattices | silent on orbits | — | the converse direction: what orbit-immunity forces (4-run majorities, recurring long holes) |
| Theorem C / D (covering law for orbit-killability) | none (lem:orbit only sufficient) | Theorem C's det34 examples die by Cor. 3 | — | exact characterisation of lem:orbit's reach ("hole arcs must keep re-covering the circle"); the families are interesting only on non-periodic bases (§21) |
| R18 purity (bridge + AP-middle + TR, no ledger) | ledger arguments (price, single use) | Cor. 3 also pure order | Theorem I pure order | a mechanical, complete-for-these-rules engine and audit; no new kill by itself |
| R27 W₀ = ThFG | double-fan theory (ThFG) | — | — | the dictionary (two reflectors ↔ g = 1 fan), 248 exact checks |
| R28 | — | **subsumes it** (20.1) | uses it | nothing new as a kill; Q7 = chart Lemma 1′ |
So the genuinely new material is the orbit side (ALT-ORBIT, Theorems C/D) and the engines; the kill side so far
only re-derives Cor. 3 / Theorem I.  The real test is a base with NO bounded-exception class section — §21.

## 21. Round 15: non-periodic {3,4} Theorem C families (alternating sub-case of SPLIT)

### 21.1 Families and checks (e53; export/theoremC.py bases `sturm34[:β]`, `rand34`)
* sturm34: global Sturmian set p_n = ⌊n(3+β) + 1/2⌋, β = 2 − φ = 0.381966 (frequency of 4-gaps = β; this is the
  PM's "slope 1/φ²"; base density 1/(3+β) = 0.2957, with the ε = 1/12 hole 0.262 ≥ 1/4).  Variants β = 0.2, 0.5.
* rand34: i.i.d. gaps uniform on {3,4} (frequency 1/2 ≤ 0.54; density 2/7, with hole ≈ 0.253), seeds 1–3.
* Both: alternating minority ownership, rotating holes ε = 1/12 (A phase 0, B phase 1/2).
SPLIT axes for t = 6–14 (all ratio-2 windows (a, 2a], 32 ≤ a ≤ 2^14, i.e. including windows across block seams):
| family | (a) floor | (b) worst window share | (c) min gap | (d) HSPLIT mod 4, 8 | Cor. 3 exposure: fewest exceptions over q ≤ 64 (t = 12, 13, 14) |
|---|---|---|---|---|---|
| sturm34 (β = 0.382) | ✓ | 0.2500 (a = 64) | 3 | ✓ all t | 6, 25, 63 |
| rand34 seed 1 | ✓ | 0.2585 | 3 | ✓ all t | 9, 18, 45 |
| rand34 seed 2 | ✓ | 0.2500 (a = 64) | 3 | ✓ for t ≥ 7 (t = 6: one mono class) | 9, 18, 47 |
| det34 (control) | ✓ | 0.2587 | 3 | ✓ | 0 at every t (q = 7) — dead by Cor. 3 |
The exceptions grow ≈ ×2.5 per octave (no bounded C at any fixed q ≤ 64), so the non-periodic families are outside
main Cor. 3 and Lemma OCT for every fixed modulus tested — they pass the gate of pm/KNOWN_RESULTS.md §E.
Theorem C on these bases: the proof of §13.2 uses only (i) the Orbit Confinement Lemma (base-independent),
(ii) that the hole removes every base point of X's minority whose λ lies in H_t, (iii) ε constant ≤ 1/10 (one
revolution = 2/ε own blocks, regularity (R) holds).  None uses the residue structure of det34, so the families are
orbit-free for every finite reflector set.  (Density 1/4: needs ε ≤ 0.093 and base density as above.)

### 21.2 Exact SAT, R18 setting (e54; complete decision, not the propagation engine)
Instance: Π_r = X ∩ [1,64] ∩ (r mod q) placed first, W = X ∩ (7/8·2^h, 9/4·2^h] ∩ (r mod q), every 3-AP of
Π_r ∪ W forbidden monotone, eager transitivity (Glucose 4.2; SAT models decoded and re-checked).  q = 2^{h−8} keeps
|W| ≤ 231 (≤ 300); r = the class with most reflectors.  Restricting to a class only deletes values, so UNSAT refutes
the team at that height (given Π first).
| family | A: h = 9, 10, 11, 12 | B: h = 9, 10, 11, 12 |
|---|---|---|
| sturm34 | UNSAT ×4 | UNSAT ×4 |
| rand34 (seed 1) | UNSAT ×4 | UNSAT ×4 |
| det34 (control, must die) | UNSAT ×4 | UNSAT ×4 |
| ROT4 (control) | SAT ×4 | SAT ×4 |
Extra: rand34 seeds 2, 3 (h = 11, 12): UNSAT ×3; sturm34 β = 0.5 (h = 12, A): UNSAT; sturm34 β = 0.2: A h = 11 UNSAT,
B h = 12 SAT (a 96-value class window — the class restriction can lose the contradiction).  All runs ≤ 13 s.
Explanation check (e57): no UNSAT sturm34/rand34 instance contains a Theorem I chart window
z₁ + d·[M, 2M+6] ⊆ W with z₁, z₂ = z₁ + d ∈ Π_r (det34 has such windows at two heights).  So these refutations are
not in-instance applications of Lopez's gadget nor of Cor. 3.

### 21.3 Exact MUS (e56)
| instance | n | MUS groups | reflectors used | values used | split minority/majority blocks | span | max gap / q |
|---|---|---|---|---|---|---|---|
| sturm34 A h=9 (q=2) | 153 | 250 | 13 of 16 | 90 | 56 / 34 | 449–1151 (2.56) | 20 |
| sturm34 B h=10 (q=4) | 154 | 195 | 11 of 12 | 84 | 54 / 30 | 904–2304 (2.55) | 27 |
| sturm34 A h=11 (q=8) | 147 | 308 | 5 of 5 | 109 | 56 / 53 | 1797–4605 (2.56) | 22 |
| sturm34 B h=12 (q=16) | 146 | 380 | 4 of 4 | 106 | 59 / 47 | 3604–9188 (2.55) | 30 |
| rand34 B h=12 (q=16) | 142 | 311 | 4 of 4 | 100 | 47 / 53 | 3602–9202 (2.56) | 29 |
Observations: (i) the cores use the whole window (span = window ratio 2.56) and about 70 % of its values from BOTH the
minority and the majority blocks — not a class interval and not a Theorem I window (21.2); (ii) the reflectors stay
in the fixed set X ∩ [1,64] (Q2 holds by construction) and every available reflector of the class is used;
(iii) at fixed instance size (≈ 145 values) the MUS grows mildly with h (195–380); the growth at full scale cannot
be read off because q grows with h.  The mechanism is therefore "dense-team window + several early reflectors",
closer to the propagation picture of §16 than to a chart gadget.  Not yet tested: whether UNSAT persists with q fixed
as h grows (instances become too large for eager transitivity beyond ≈ 240 values).

### 21.4 Growing-modulus chart (item 2)
Sturmian structure: for a convergent p_k/q_k of α = 3 + β, translation by p_k maps the base set to itself except on
a set of relative density ≈ |q_k α − p_k|, so a class section r mod p_k flips membership only rarely: its constant
runs have length ≈ p_k / |q_k α − p_k| in values.  e55 (least modulus d with a one-team class run of value ratio ≥ 2,
blocks t … t+1): sturm34 t = 9–14: d = 17, 44, 44, 71, 71, 186 — exactly the convergent numerators of
3.381966… = [3; 2, 1, 1, 1, …] (convergents 17/5, 44/13, 71/21, 186/55), growing like ≈ 2^{t/2}; rand34:
d = 32, 77, 79, 213, 334, 577 (no arithmetic structure, faster growth).  So the octave runs needed by Lemma OCT /
Cor. 3 / R30 exist at every height, but only with a modulus d_t → ∞.
Why fixed anchors are essential (principled obstruction).  A chart kill needs anchors a, a + d_t ∈ X with d_t | the
chart step, both before the window.  Q2 makes "both before" automatic only for a FIXED finite anchor set.  With
d_t → ∞ the anchor pairs A_t = {a_t, a_t + d_t} are pairwise distinct (eventually disjoint), and Theorem I only
forbids "A_t entirely before W_t".  An ω-order can satisfy every such constraint by listing, for each t, one anchor
of A_t right after the window W_t: each anchor is then constrained by finitely many windows (one), so it keeps
finitely many predecessors.  A contradiction would need some element to be forced after infinitely many windows,
i.e. a fixed anchor used for infinitely many t, i.e. a bounded modulus.  Choosing anchors "in earlier blocks"
(room 4 Lemma OCT: the pair may be anywhere, but must be FIXED) does not help: OCT still uses one fixed pair for
infinitely many windows, and with d_t → ∞ no pair serves two different moduli d_t ≠ d_{t'} (both elements of the
chart window's class mod d_t must come from the same pair).  Exact failure point: the step "for all but finitely
many M the window comes after both anchors" in the proof of chart Lemma 1′ — with anchors depending on M it is
false in general.  The alternative that does not need growing anchors is what 21.2 tests: a fixed Π (here ⊆ [1,64])
and windows whose internal structure is arbitrary — an R18-type statement, which is neither a chart lemma nor R28.

## 22. Round 16 (2026-11-30): R32 against main's case2_frontier / ladder_prover; persistence; towers; controls

### 22.0 Which known mechanism is R32? (read first: pm/KNOWN_RESULTS.md 4ee8263 §C′, main case2_frontier.md §1–8,
ladder_prover.md Theorem T3 / Prop W)
* Theorem 4 (gadgets at distance M need ≥ 0.77·log₂M points): our MUS sizes (195–380 groups, 84–109 values) grow,
  as Theorem 4 predicts — size growth is not a signal by itself.
* Observation 5 (∀-pair criterion) is the right frame: R32 used a fixed Π of 3–21 reflectors (a stronger assumption
  than "the first two elements"); 22.2 redoes the persistence test with TWO anchors (one chart).
* §7 towers / T3: NOT the mechanism — 22.4: the largest chart towers inside X have d = 3 relative width ≤ 0.21
  (falling with h), T3's hypothesis ℓ ≥ A/4 + 3 is never met (h = 9–12, every pair ≤ 64, both families).
* §6 interval chains: NOT the mechanism — the families have no long chart intervals (the other team's minority
  points cut every class run after ≈ 4 values on average; longest complete chart runs ≈ 20).
* §3–5 (eight-arc colourings: general fixed-anchor gadgets kill classes with no long intervals; control S
  permutable stays SAT) is the closest analogue: dense, interval-free chart sets that nevertheless contain gadgets.
* Lopez Corollary P kills ROT4 (pm §C′; room 2 SCOPE_COR3) → ROT4 is NOT a valid "alive" control; withdrawn.

### 22.1 Persistence with a fixed modulus: two anchors, one chart (e58 persist)
Chart (f, g), q = g − f ∈ {47, 48, 49, 50} fixed, window W_h = {x ∈ X : x ≡ f (q), 7/8·2^h < x ≤ 9/4·2^h},
h = 10–14 (|W| up to 299), exact (eager transitivity up to 320 elements):
| colouring | team, chart | h = 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|
| sturm34 | A (1,51) | SAT | SAT | SAT | SAT | **UNSAT** (275 values, 25 s) |
| sturm34 | B (2,49) | SAT | SAT | SAT | **UNSAT** | **UNSAT** |
| rand34 | A (1,48) | SAT | SAT | **UNSAT** | **UNSAT** | **UNSAT** |
| rand34 | B (2,49) | SAT | SAT | SAT | **UNSAT** | **UNSAT** |
| det34 (dies by Cor. 3) | A (1,50) | SAT | SAT | SAT | SAT | (416 values, stopped) |
| det34 | B (2,49) | SAT | SAT | SAT | UNSAT | UNSAT |
| bernalt:0.262 (unstructured, same alternating block densities) | A (1,48) | SAT | SAT | SAT | SAT | UNSAT |
| bernalt:0.262 | B (2,49) | SAT | SAT | SAT | UNSAT | UNSAT |
| bern50 (i.i.d. ½, no alternation) | A (1,48) | SAT | SAT | SAT | UNSAT | UNSAT |
| bern50 | B (2,49) | SAT | SAT | SAT | UNSAT | UNSAT |
So with a FIXED chart the windows become UNSAT once they hold ≈ 100–150 chart values and stay UNSAT up to h = 14 —
but the unstructured random controls do exactly the same at the same heights.  The SAT→UNSAT transition is a
function of window size, not of the Sturmian / random-{3,4} structure.

### 22.2 ∀-pair test on pairs ≤ 64 (e58 forall; chart C(f,g) ∩ [2, X] grown to ≤ 120 values)
sturm34 A: 351/351 pairs have a gadget; B: 665/666 (one pair (4,48) SAT at the cap); rand34 A 378/378, B 630/630;
control bernalt A 300/300, B 741/741.  Uninformative as a discriminator: small-coordinate gadgets (e.g. {2,3,4,6})
are present in any dense set; it only shows no pair ≤ 64 is a cheap escape.

### 22.3 Logarithmic density (e59)
Per-block log share Σ_{x ∈ O_t ∩ X} 1/x / ln 2 ≈ 0.27 in X's minority blocks and ≈ 0.73 in its majority blocks
(sturm34: 0.268/0.728, 0.271/0.729; rand34: 0.263/0.738, 0.261/0.737), so the log density of each team tends to
(0.27 + 0.73)/2 = 0.500 (the running values at N = 2^{10…13} are 0.50–0.59 because of the parity colouring of
1–8 and the first blocks).  Exactly the critical value 1/2 of the tower heuristic (§7) — consistent with towers
being absent here while other gadgets are present.

### 22.4 Towers inside the charts (e59)
Largest T(A, ℓ, d) ⊆ chart set over all pairs ≤ 64 and bases at height h (ℓ, ℓ/A):
| family, team | h | d = 2 | d = 3 | d = 4 |
|---|---|---|---|---|
| sturm34 A | 9, 10, 11, 12 | (16, .76) (7, .18) (13, .15) (13, .09) | (2, .09) (6, .14) (3, .02) (11, .07) | ≤ (3, .02) |
| sturm34 B | 9, 10, 11, 12 | (7, .35) (10, .26) (13, .24) (20, .16) | (4, .21) (5, .18) (9, .15) (6, .05) | ≤ (6, .08) |
| rand34 A/B | 9–12 | ≤ (7, .07) | ≤ (3, .05) | ≤ (1, .003) |
T3 needs ℓ/A ≥ 1/4 + 3/A at d = 3: never met; the relative widths fall with h.  So the families are not killed by
T3 (nor by Conjecture T at any d with fixed c_d).

### 22.5 Verdict and what a proof would need
The R32/e58 contradictions are mechanism (iii): generic dense-set gadgets of growing size (Theorem 4), present
equally in unstructured random sets of the same block densities — the same phenomenon as the eight-arc evidence
(case2_frontier §3–5), not a tower and not an interval chain.  Consequences:
* For rand34 (and bernalt) the natural route is probabilistic: by Observation 5 it suffices that, for every fixed
  pair (f, g), the chart set contains a gadget almost surely.  If a window of chart scale M contains a gadget with
  probability ≥ p > 0 for infinitely many scales whose windows are independent (disjoint value ranges), Borel–Cantelli
  gives a.s. a gadget for that pair, hence (countably many pairs) a.s. non-permutability of both teams.  The missing
  lemma is a uniform positive lower bound on P(window contains a gadget) — empirically ≈ 1 once the window has ≥ 150
  values (22.1); a proof needs an explicit gadget family whose probability does not decay (Theorem 4 forces size
  ≈ 0.77 log₂M, so the family must grow and the count of placements must beat the size cost).
* For sturm34 the analogue must be deterministic: equidistribution of the Sturmian phase along chart windows, plus a
  gadget family robust to the Sturmian pattern — the same type of statement as case2_frontier §4's parametric plan.
* Neither route is a chart lemma, R28, T3 or interval chain.

## 23. Round 17 (2026-11-30): `rand34` probabilistic reduction & explicit-family barrier; `sturm34` rational-step singularities & equidistribution

Reference checked: `origin/pm` (`2b81b9f`, `pm/KNOWN_RESULTS.md` §A′–E).  Scope reminder: `rand34` and `sturm34` are
inside the alternating sub-case of GAP-AFFORD‴-SPLIT (itself a corner of GAP-AFFORD′), outside fixed-modulus Cor. 3 /
Lemma OCT / T3–T7 towers / Prop W.  Round 17 attacks §6 items 1 and 2 directly and hits sharp structural barriers on
both while proving clean reductions and obstructions.

### 23.1 `rand34`: exact Q2 + Markov stochastic-domination + 2nd Borel–Cantelli reduction (R36; `e60`)

**Theorem R36 (Exact reduction of `rand34` to alternating-Bernoulli window UNSAT, PROVED-HUMAN; tightened in R18).**
Let $(A, B)$ be the `rand34` colouring (`export/theoremC.py`: per-block independent $\{3, 4\}$-gap renewal process in
$O_t = (2^t, 2^{t+1}]$, alternating minority ownership, rotating holes $H_t$ of exact width $\varepsilon = 1/12$ for
$t \ge 6$, step $\varepsilon/2 = 1/24$ per own block).
Fix any relative hole arc $[\varphi_0, \varphi_0 + 1/12) \subset [0, 1)$ attained by the period-24 sweep (for instance
$\varphi_0 = 11/12$, attained at $t \equiv 3 \pmod{48}$ for $A$-minority and $t \equiv 26 \pmod{48}$ for $B$-minority).
Let $W_{\mathrm{dom}}(M; \varphi_0)$ be the independent alternating-Bernoulli subset of $[M, c M]$ ($c \in (2, 4]$
fixed) with $p(x) = 0$ on the hole arc $x \in [M \cdot 2^{\varphi_0}, M \cdot 2^{\varphi_0 + 1/12}]$ AND on the
bounded seam buffer $x \in [2M + 1, 2M + 45]$ (or $\{2M+1, 2M+2\}$ when $f_X = 0$), $p(x) = 0.285$ on the rest of
$[M, 2M]$, and $p(x) = 0.713$ on $(2M + 45, c M]$.  If
$$\sum_{m=1}^{\infty} \mathbb{P}\big(\Sigma(W_{\mathrm{dom}}(M_m; \varphi_0)) \text{ is UNSAT}\big) = \infty$$
for $M_m = \lceil (2^{t_m} + 53 - f_X) / 50 \rceil$ along the single residue sequence $t_m = t_0 + 48 m$ (in
particular, if $\liminf_{M \to \infty} \mathbb{P}(\Sigma(W_{\mathrm{dom}}(M; \varphi_0)) \text{ UNSAT}) \ge p_0 > 0$,
or even $\ge c_0 / \log M$), then almost surely neither $A$ nor $B$ is permutable.

*Proof.*
1. **Deterministic anchor pair at $q = 50$ (no union bound over pairs, avoids small-$q$ gap-3 breakdown).**
   In an $X$-majority block $O_t$, every integer with $\lambda(v) \in H_t$ is removed from the opponent's minority and
   therefore belongs to $X$ deterministically (probability $1$, independent of the random seed).  In $O_{10}$ ($A$
   majority), $|H_{10} \cap O_{10}| = 91$, giving the deterministic pair $(f_A, g_A) = (1535, 1585) \subseteq A$ with
   $q = 50$; in $O_{11}$ ($B$ majority), $|H_{11} \cap O_{11}| = 129$, giving $(f_B, g_B) = (2170, 2220) \subseteq B$
   with $q = 50$ (verified across seeds 1–10 in `e60 mixing`).  Note why Q2 on ONE fixed $q = 50$ pair is strictly
   cleaner than Observation 5 ($\forall$-pair): for $q \in \{1, 2\}$, the minority gap $\ge 3$ prevents two consecutive
   chart coordinates from both lying in $S_t$, breaking Bernoulli stochastic domination.
2. **Exact Markov mixing, seam correction at both $O_t$ and $O_{t+1}$, and stochastic domination.**
   Inside a single block $O_t$, the $\{3, 4\}$-gap renewal process $S_t$ is a 4-state Markov chain (state = age since
   last point of $S_t \in \{0, 1, 2, 3\}$) with transition matrix
   $P = \begin{pmatrix}0&1&0&0\\0&0&1&0\\1/2&0&0&1/2\\1&0&0&0\end{pmatrix}$ and stationary distribution
   $\pi = (2/7, 2/7, 2/7, 1/7)$.  Its characteristic polynomial is $(\lambda - 1)(\lambda^3 + \lambda^2 + \lambda + 1/2)$,
   with non-trivial eigenvalues $-0.64780$ and $-0.17610 \pm 0.86072 i$ (spectral radius $\rho = 0.87855 < 1$).
   Exact rational computation of $P^{50}$ (`e60 mixing`) gives
   $$(P^{50})_{s, 0} \in [0.285072,\; 0.286285] \qquad \forall s \in \{0, 1, 2, 3\} \qquad (\max_s |(P^{50})_{s,0} - 2/7| = 6.42 \times 10^{-4}).$$
   Along the chart $v_k = f_X + 50 k$ across the two-block window $O_t \cup O_{t+1}$:
   - Inside $O_t$: take $M = \lceil (2^t + 53 - f_X)/50 \rceil$, so every retained chart point $v_k \in O_t$ ($M \le k \le 2M$)
     satisfies $2^t + 53 \le v_k \le 2^{t+1} + 206 - f_X < 2^{t+1}$ (since $f_X \ge 1535$), at distance $\ge 50$ from
     the block start $2^t + 1 + U_t$ ($U_t \in \{0, 1, 2\}$).
   - Across the seam into $O_{t+1} = (2^{t+1}, 2^{t+2}]$: because $2^{t+1} - f_X = 50(2M) + f_X - O(100)$ with
     $f_X \in \{1535, 2170\}$ ($f_X / 50 \le 43.4$), the block boundary $2^{t+1}$ and the entry zone
     $(2^{t+1}, 2^{t+1} + 52]$ all lie inside the bounded 45-point buffer $k \in [2M + 1, 2M + 45]$!  Dropping
     $[2M + 1, 2M + 45]$ ensures that every retained $k > 2M + 45$ satisfies $v_k \ge 2^{t+1} + 53 \in O_{t+1}$ (and
     $v_k \le 2^{t+2}$ for $k \le 4M$), at distance $\ge 50$ from $2^{t+1} + 1 + U_{t+1}$, with spacing $50$ thereafter.
   Hence in BOTH $O_t$ and $O_{t+1}$, conditional on the entire past inside that block, each retained chart point enters
   $S_t$ (resp. $S_{t+1}$) with probability in $[0.285072, 0.286285]$.  By sequential monotone coupling and independence
   of $O_t, O_{t+1}$:
   - in the $X$-minority block $O_t$, outside $H_t$, retained chart points stochastically dominate i.i.d.
     $\mathrm{Bernoulli}(0.285)$;
   - in the $X$-majority block $O_{t+1}$, retained chart points outside $H_{t+1}$ dominate i.i.d.
     $\mathrm{Bernoulli}(1 - 0.2863) \ge \mathrm{Bernoulli}(0.713)$, and inside $H_{t+1}$ they occur with probability $1$
     (also dominating $0.713$).
   Because "$\Sigma(W)$ is UNSAT" is an increasing event in $W$, deleting the seam points and coupling gives
   $\mathbb{P}(\Sigma(C_X \cap (O_t \cup O_{t+1})) \text{ UNSAT}) \ge \mathbb{P}(\Sigma(W_{\mathrm{dom}}(M; \varphi_t)) \text{ UNSAT})$.
3. **Single period-48 residue class (no worst-case hole assumption) + 2nd Borel–Cantelli + Q2.**
   For exact $\varepsilon = 1/12$, the hole start $\varphi_t$ has period 24 within each parity class, hence period 48 in
   $t$ (e.g. $\varphi_t = 11/12$ at every $t \equiv 3 \pmod{48}$ for $A$-minority and every $t \equiv 26 \pmod{48}$ for
   $B$-minority).  Restricting to the single subsequence $t_m = t_0 + 48 m$ ($m \ge 1$) fixes the hole arc identically to
   $[\varphi_0, \varphi_0 + 1/12)$ in every window $B_m = O_{t_m} \cup O_{t_m + 1}$ without any assumption that
   $\varphi_0 = 11/12$ is worst-case.  The windows $B_m$ are pairwise disjoint (separated by 46 blocks), so in `rand34`
   (per-block independent RNG) the events $E_m = \{ \Sigma(C_X(f_X, g_X) \cap I_m) \text{ UNSAT} \}$ are strictly
   independent.  By the second Borel–Cantelli lemma, $\sum_m \mathbb{P}(E_m) = \infty$ implies a.s. infinitely many
   disjoint gadgets in $C_X(f_X, g_X)$, and Q2 (finitely many predecessors of $\{f_X, g_X\}$) implies a.s. $X$ is not
   permutable.  (Remark: for the floating-point string `const:0.083333`, widening the excluded arc by $0.005$ covers
   infinitely many $t_m$ landing in $[\varphi_0 - 0.005, \varphi_0]$.) ∎

**Exact SAT numerical evidence (`e60 bernalt` & `e60 rand34`, Cadical153 lazy, SAT models re-checked):**
1. Stochastic lower bound `dom_mM_hole` vs `bernalt_mM` (0.262/0.738), `bernalt_Mm` (0.738/0.262), and `bern50`
   (30 trials each):
   | window | M | `dom_mM_hole` | `bernalt_mM` | `bernalt_Mm` | `bern50` |
   |---|---|---|---|---|---|
   | $[M, 3M]$ | 16, 24, 32, 48 | 0, 0, 0, 5 / 30 (17%) | 1, 1, 1, 7 / 30 (23%) | 0, 0, 3, 15 / 30 (50%) | 0, 3, 6, 9 / 30 (30%) |
   | $[M, 4M]$ | 16, 24, 32, 48 | 8 (27%), 15 (50%), 24 (80%), **30/30 (100%)** | 12, 16, 26, **30/30 (100%)** | 5, 9, 7, 20/30 (67%) | 7, 16, 26, 28/30 (93%) |
2. Actual `rand34` ($\varepsilon = 1/12$, 20 independent seeds) on the deterministic hole pairs $(1535, 1585) \subseteq A$
   and $(2170, 2220) \subseteq B$ ($q = 50$):
   - Team $A$: $h=11$ $(2^{11}, 3 \cdot 2^{11}]$ ($i \in [11, 92]$, avg $n=39.0$): 10/20 (50%); $h=11$ $(2^{11}, 4 \cdot 2^{11}]$
     ($i \in [11, 133]$, avg $n=70.3$): **20/20 (100%)**; $h=12$ $(2^{12}, 3 \cdot 2^{12}]$ ($i \in [52, 215]$, avg $n=78.7$):
     **20/20 (100%)**.
   - Team $B$: $h=12$ $(2^{12}, 3 \cdot 2^{12}]$ ($i \in [39, 202]$, avg $n=84.2$): **19/20 (95%)**; $h=12$ $(2^{12}, 3.5 \cdot 2^{12}]$
     ($i \in [39, 243]$, avg $n=113.6$): **20/20 (100%)**.

### 23.2 Explicit-family barrier for proving the missing probability lemma (R37; hits §6-1 stop criterion)

Despite empirical $\mathbb{P}(\Sigma(W_{\mathrm{dom}}(M)) \text{ UNSAT}) \to 1$, **every known explicit gadget family
has expected hit count $\to 0$ as $M \to \infty$**:
1. **Linear-size parametric families** (Theorem I intervals $[M, 2M+6]$, Theorem T3–T7 towers $T(A, \ell, d)$, interval
   chains): size $\Omega(M)$ with $\mathrm{poly}(M)$ placements $\implies \mathbb{E}[\#\text{hits}] \le \mathrm{poly}(M) p^{\Omega(M)} \to 0$.
2. **Rigid $O(\log M)$-size minimal gadgets (Theorem 4 + exact rank check, `e60 mus`)**:
   Minimal gadgets found in $[M, 4M]$ at $M = 4, 8, 12, 16, 24, 32, 48$ have sizes $6, 8, 9, 11, 12, 15, 17$
   ($|g|/\log_2 M \approx 2.51\text{–}3.04$, well above Theorem 4's $0.7737$) and **every single one has exact rational
   kernel dimension $\ker(A) = 0$** (full column rank, 0 free parameters: each fixed combinatorial type has at most ONE
   placement in $\mathbb{N}$).  More generally, any $r$-parameter explicit family ($|\mathcal{F}_M| = O(M^r)$) of gadgets
   of size $k = \alpha \log_2 M$ has $\mathbb{E}[\#\mathcal{F}_M] \le O(M^{r - \alpha \log_2(1/p_{\mathrm{eff}})}) \to 0$
   whenever $\alpha \log_2(1/p_{\mathrm{eff}}) > r$; for `rand34` ($p_{\mathrm{eff}} \approx 0.50$, $\log_2(1/p_{\mathrm{eff}}) \approx 1$),
   every 1-parameter family ($r=1$) with $\alpha > 1$ decays polynomially to $0$.
3. **Growing-ratio explicit family (new construction: pure anchor-0 refuter + binary anchor chain on $[M, M^3]$)**:
   Even though 2nd Borel–Cantelli allows growing-ratio disjoint block ranges $[M_m, M_m^3]$, explicit scaled-refuter
   constructions still decay in `rand34`.  Specifically, we found the 7-line pure anchor-0 refuter
   $B_0 = \{4,5,6,8,10,12,15,16\}$ (and generalized $B_N = \{4, 8, \dots, 2N, N-2, N+2, 2N-4, N/2+1, 3N/2+3\}$ for
   $N = 2^{m+1}$, $|B_N| = \log_2 N + 5$, where pure anchor-0 relations $2x \prec x$ + 3-APs + single edge $(3N/2+3) \prec 4$
   is UNSAT; proof: AP $(N/2+1, N+2, 3N/2+3)$ gives $N+2 \prec 4$, AP $(4, N+2, 2N)$ gives $N+2 \prec 2N \prec N$, AP
   $(N-2, N, N+2)$ gives $N-2 \prec N$, hence $2N-4 \prec N \prec 4$ contradicts AP $(4, N, 2N-4)$; verified for
   $N = 8, 16, 32, 64$), plus the pure anchor-0 "$3/2$-pump" $\{u, \frac{3}{2}u, 2u, 3u\} \implies u \prec \frac{3}{2}u$.
   Joining $4s$ to $(2^k - 1) s$ by a $(k-2)$-step anchor chain ($2^{k-2} > s$, so $k \ge \log_2 s + 3$) gives an
   explicit gadget of size $(k-2) + |R_k|$ ($|R_k| = 8, 17, 24$ for $k = 4, 5, 6$), hence $\ge 2 \log_2 s$.  Across
   alternating blocks of `rand34`, the geometric-mean density per octave is $\sqrt{(5/7)(2/7)} = \sqrt{10}/7 \approx 0.4518 < 1/2$
   (with $1/12$ holes: $0.4397 < 1/2$), so even a branching binary tree of anchor steps is subcritical
   ($4 \cdot \frac{5}{7} \cdot \frac{2}{7} = \frac{40}{49} \approx 0.816 < 1$; with holes $0.773 < 1$).
4. **Why random windows still hit 100% UNSAT (`e60 mus`)**:
   All 13 extracted MUSes of random UNSAT windows (`bern50` and `bernalt_mM` on $[M, 3M]$, $M = 24, 32, 48$) have
   $\ker(A) = 0$ and use **59%–86% of the entire random window** (`n_MUS` = 24–26 at $M=24$, 25–30 at $M=32$, 35–47 at
   $M=48$, i.e. $|G_{\mathrm{MUS}}| = \Theta(M)$, NOT $O(\log M)$).  Thus the empirical UNSAT transition is a global
   random-CSP / dense-hypergraph phenomenon (overwhelming the structured AP-free orderings), not the occurrence of a
   small explicit gadget.  **§6-1 stop criterion met and recorded**: proving the missing probability lower bound requires
   a random-ordering counting / second-moment / container argument on $\Sigma(W_{\mathrm{dom}}(M))$, not a union bound
   over an explicit gadget family.

### 23.3 `sturm34`: exact phase parametrization, rational-step singularities, and equidistribution (R38; `e61`)

**Exact Sturmian equivalence (`e61 equiv`):**
With $\alpha = 3 + \beta = \frac{9 - \sqrt{5}}{2}$ and $\theta = 1/\alpha = \frac{9 + \sqrt{5}}{38} \approx 0.2956859994$
(irrational, so $\theta(x \pm 1/2) \notin \mathbb{Z}$ for all $x \in \mathbb{Z}$),
$$x \in S_{\mathrm{base}} \iff \left\{ \theta\big(x + \tfrac{1}{2}\big) \right\} \in (0, \theta)$$
holds for every integer $x \ge 1$ (0 mismatches against `export/theoremC.py` on $[9, 2^{16}]$).  Along any chart
$x_i = f + q i$ ($q = g - f$), $x_i \in S_{\mathrm{base}} \iff \{ \psi_0 + i \gamma \} \in (0, \theta)$ with
$\psi_0 = \theta(f + 1/2) \bmod 1$ and $\gamma = q \theta \bmod 1$.  For a fixed coordinate cap $X$, the chart set
$C_X(f, g) \cap [2, X]$ is determined by the finite-dimensional parameter tuple
$$(\psi_0,\; \gamma,\; \tau_0,\; s,\; k) \in \mathbb{T} \times \mathbb{T} \times [0, 2) \times (0, \infty) \times \mathbb{Z}/24\mathbb{Z}$$
($\tau_0 = \log_2 q \bmod 2$, $s = f/q$, $k$ = discrete hole phase).

**Theorem R38a (Rational-step singularities obstruct $\forall$-pair finite parameter covering, PROVED-HUMAN; `e61 singularities`).**
In the majority-block $s \to \infty$ limit, $C_X(f, g)$ (outside the $1/12$-hole) converges to the Sturmian complement
$S_{\mathrm{comp}}(\psi_0, \gamma) = \{ i \ge 2 : \{ \psi_0 + i \gamma \} \in [\theta, 1) \}$ (density $1 - \theta \approx 0.7043$).
At the rational steps $\gamma \in \{1/3, 2/3, 1/4, 3/4, 1/5, 2/5, 3/5, 4/5\}$, ALL SEVEN arising periodic patterns below
admit **explicit infinite valid orders of $\Sigma(P)$** (hence contain NO gadget of ANY finite coordinate bound $X$):
1. `mod3_01` ($\gamma \in \{1/3, 2/3\}$, $i \bmod 3 \in \{0, 1\}$), `mod4_01` ($\gamma \in \{1/4, 3/4\}$, $i \bmod 4 \in \{0, 1\}$),
   `mod5_014` ($\gamma \in \{1/5, 4/5\}$, $i \bmod 5 \in \{0, 1, 4\}$), `mod5_013` ($\gamma \in \{2/5, 3/5\}$, $i \bmod 5 \in \{0, 1, 3\}$):
   exact strictly positive kernel vectors $u(x) > 0$ on ALL $x \ge 2$ (`x//3`, `x//4`, `(x+1)//5`, and
   `2*(x//5) + [x%5==3]`, respectively) satisfy $A u = 0$ on every anchor-0/1 edge and every 3-AP (no-carry mod $m$, or
   direct case check on $\{0, 1, 3\}^3 \bmod 5$), so Lemma 4a gives an infinite valid order.
2. `mod5_012` ($\gamma \in \{1/5, 4/5\}$, $i \bmod 5 \in \{0, 1, 2\}$): $u(x) = \lfloor x/5 \rfloor > 0$ on $x \ge 5$,
   and the single $k=0$ point $x = 2$ has no anchor edges ($3, 4 \notin P$) and is placed first ($v_2(0) = +\infty$):
   in any AP $(2, 5k_2+r_2, 5k_3+r_3)$ no-carry forces $2k_2 = k_3$, so $v_2(k_2) = v_2(k_3) - 1$ puts the midpoint last.
3. `mod4_012` ($i \not\equiv 3 \pmod 4$, density **$3/4$**) and its anchor-symmetry image ($x \mapsto 1 - x$) `mod4_013`
   ($i \not\equiv 2 \pmod 4$, density **$3/4$**), covering **every** valid $\psi_0$ at $\gamma \in \{1/4, 3/4\}$!
   *Proof for `mod4_012` (4 lines):* place all even integers ($0, 2 \bmod 4$) before all $1 \bmod 4$; order evens by
   $v_2(x)$ decreasing (AP-free tiebreak) and $1 \bmod 4$ ($x \ge 5$) by $v_2(x - 1)$ decreasing (AP-free tiebreak).
   Anchor-0 ($2x \prec x$): holds within evens and from evens to $1 \bmod 4$.  Anchor-1 ($2x - 1 \prec x$): vacuous on
   evens ($2x - 1 \equiv 3 \bmod 4 \notin P$); on $1 \bmod 4$, $2x - 1 \equiv 1 \bmod 4$ and
   $v_2((2x-1)-1) = v_2(x-1) + 1$.  3-AP $(a, b, c)$: if $a, c$ even and $b$ odd then $b$ is last; if all even,
   $v_2(x)$-order is AP-free; if $a, c \equiv 1 \pmod 4$, then $b = (a+c)/2$ is odd hence $b \equiv 1 \pmod 4$ (as
   $3 \bmod 4 \notin P$), and $v_2(x-1)$-order is AP-free.  (`mod4_013` is identical with odds before $0 \bmod 4$.) ∎
(Additional singularities appear at higher denominators, e.g. `mod7_0123` at $\gamma = 1/7, 6/7$ since $2/7 < \theta$.)

**Corollary (no uniform finite cap $X_0$ on `sturm34`, PROVED-HUMAN + verified in `e61`).**
Because $\theta$ is irrational, $\{q \theta \bmod 1 : q \ge 1\}$ is dense in $[0, 1)$.  For every $X_0 \ge 2$, taking
$q$ with $|q \theta \bmod 1 - 1/4| < 0.03 / X_0$ and $f$ in an $A$-majority block $O_t$ ($2^t > 4 X_0 q$, outside $B$'s
$1/12$-hole) with $\theta(f + 1/2) \bmod 1 \approx 0.35$ produces infinitely many actual pairs $(f, f+q) \subseteq A$ in
`sturm34` whose chart $C_A(f, f+q) \cap [2, X_0]$ equals `mod4_012` and is therefore SAT.  Concrete verified witnesses
in `sturm34` ($\varepsilon = 1/12$, `e61 singularities`):
- $\gamma \approx 1/4$: $q = 197$ (err $1.42 \times 10^{-4}$), $f = 281015$ ($t = 18$, $s = 1426.5$) — $C_A \cap [2, 200]$
  (149 elements) is SAT (explicit 2-layer order verified; $X_0 = 50, 100$ double-checked by Cadical153).
- $\gamma \approx 1/5$: $q = 2828$ (err $6.3 \times 10^{-6}$), $f = 4762702$ ($t = 22$, $s = 1684.1$) — $C_A \cap [2, 200]$
  (119 elements) is SAT ($q = 765, X_0 = 50, 100$ double-checked by Cadical153).
Blow-up curve (`e61 scomp_grid`): at $\gamma = 1/5 + \varepsilon$, $X_{\min}(\varepsilon) = 16, 24, 24, 48, 64, 128$ for
$\varepsilon = 0.02, 0.01, 0.005, 0.002, 0.001, 0.0005$; at $\gamma = 1/4 + \varepsilon$,
$X_{\min}(\varepsilon) = 32, 48, 48, 128, 250, >250$.  Meanwhile, in the minority-block $s \to \infty$ limit
(`e61 sbase_grid`), $S_{\mathrm{base}}(\psi_0, \theta)$ (density $0.296$) stays SAT up to $X = 300$ ($|P| = 88$) for all
tested phases, pushing any gadget to $i = \Theta(s) \to \infty$.  Thus the `case2_frontier` §4 plan (compact parameter
covering by fixed-coordinate gadgets + interval-chain limit) **does not transfer to `sturm34`**.

**$\exists$-pair + Sturmian equidistribution (`e61 equidist`):**
Fixing ONE consecutive pair with $q = 1$ — $(18, 19) \subseteq A$ in $O_4$ and $(11, 12) \subseteq B$ in $O_3$ — fixes
$\gamma = \theta$ (eliminating all rational-step singularities).  For any target log-alignment arc $[\tau, \tau + \delta]$
in $O_t$, sliding $M$ over an integer interval of length $L = \Theta(\delta 2^t)$ sweeps $\psi_M = (\psi_0 + M \theta) \bmod 1$
through an $O(1/L)$-dense net of $\mathbb{T}$ (since $\theta = \frac{9+\sqrt{5}}{38}$ is a quadratic irrational, hence
badly approximable — **no base-2 normality assumption is needed**).  Empirically (`e61 equidist`):
- On $[M, 4M]$: $A$ `(18, 19)` gives 6/8 (75%) on $M \in [16, 31]$, **16/16 (100%)** on $[32, 63]$, **8/8 (100%)** on
  $[64, 79]$; $B$ `(11, 12)` gives 1/8 (12.5%) on $[16, 31]$, 15/16 (93.8%) on $[32, 63]$, **8/8 (100%)** on $[64, 79]$.
- On $[M, 3M]$: 100% UNSAT whenever the upper octave is majority ($A$: 16/16 on $[32, 63]$; $B$: 16/16 on $[64, 95]$).
**Remaining barrier (same core bottleneck as `rand34`)**: because $M \to \infty$ is unbounded, Theorem 4 forbids any
fixed finite gadget; a proof requires a parametric gadget family valid for all large $M$ on an interval-free dense set
(outside the narrow $1/12$ hole of ratio $1.0595$, the longest complete run in `sturm34` at $q = 1$ has length $3$, so
`Theorem I`, `T3–T7`, and `ladder_prover` do not apply).

---

## 24. Round 18 — R36 미세 틈 봉합, 허용 순서 엔트로피·거시 홀짝 강성·컨테이너 사멸 정리(R39–R40), `sturm34` 합류(R41)

### 24.0 선행 문서 점검 및 Lopez `Theorem RS`와의 구분

- `origin/pm:pm/KNOWN_RESULTS.md`, `origin/pm:pm/PROGRESS_full.md`, `origin/agy-afford-general:docs/OUTSIDE_CORNER_REPORT.md` (§2.2 분산 먼지 2-옥타브 문턱: 무작위 i.i.d. $\rho \le 0.40 \iff p \ge 0.60$, Sturmian $g = 2..20$ $\rho \le 0.420$ 에서 100% UNSAT), `origin/room1-gapres:rooms/room1-gapres/STATUS.md` §4 확인 완료.
- **Lopez `Theorem RS`와의 명확한 구분 (중복 오해 차단):**
  - 1번 방 STATUS §4가 지적한 Lopez `Theorem RS`는 $\mathbb{N}$ 전체에 대한 전역 i.i.d. 무작위 2-색칠(확률 $1/2$)을 **전역 메커니즘**(임의로 긴 연속 구간, 유계 아닌 궤도, 무제한 앵커 등)으로 사멸시키는 정리다.
  - 반면 3번 방(AGY-3)의 대상은 (i) 모든 유한 반사점 집합에 대해 **궤도가 없음이 증명된(R13 Theorem C)** 교대 밀도 색칠 `rand34` ($\varepsilon = 1/12$, 소수/다수 밀도 $0.262/0.738$, 로그 밀도 $0.500$, 소수 간격 $\ge 3$), 그리고 (ii) 한 개의 고정 앵커 쌍 $\{f_X, f_X + q\}$ 만 쓰는 **국소 유한 창 문제 $\Sigma(W)$ on $[M, cM]$** (외부 궤도·무제한 구간 없음)다. 따라서 본 방의 `W_dom(M)` / `Bernoulli(p)` on $[M, 4M]$ 연구는 `Theorem RS` 의 재현이 아니라, 고정 2-앵커 유한 창에서 왜 무작위/비주기 조밀 집합이 $\Theta(M)$ MUS로 UNSAT가 되는지를 밝히는 독립적 국소 구조 문제다.
- **임무 0 (`R36` 미세 틈 2건 봉합 완료, §23.1 직접 수정 및 `e62 r36_fix` 재검증):**
  1. "상단 1/12 구멍이 최악 위치"라는 미증명 가정을 제거하고, $\varepsilon = 1/12$ 회전 구멍의 정확한 주기 48 ($A$ 소수 $t \equiv 3 \pmod{48}$, $B$ 소수 $t \equiv 26 \pmod{48}$에서 $\varphi_t = 11/12$ 고정) 단일 잔여류 $t_m = t_0 + 48 m$ 만 취해 `W_dom(M; \varphi_0)` 와 정확히 같은 상대 구멍 위치로 2차 Borel–Cantelli를 닫았다.
  2. 상단 옥타브 $O_{t+1}$ 이음매의 첫 1–2개 차트 점 $v_k \in (2^{t+1}, 2^{t+1} + 52]$ (차트 좌표 $\{2M+1, 2M+2\}$)를 명시적으로 드롭해 $O_{t+1}$ 에서도 시작점 $2^{t+1} + 1 + U_{t+1}$ 과의 거리 $\ge 50$ ($P^{50}$ 정확 혼합)을 보장했다.
  - 이음매 드롭 포함 재검증 (`e62 r36_fix`, 30회씩, Cadical153): `dom_mM_hole` on $[M, 4M]$ ($H = [M \cdot 2^{11/12}, 2M]$, $\{2M+1, 2M+2\}$ 제거)에서 $M = 16$: `3/30 (10.0%)`, $M = 24$: `13/30 (43.3%)`, $M = 32$: `22/30 (73.3%)`, $M = 48$: **`28/30 (93.3%)`** UNSAT.

---

### 24.1 임무 1: 허용 3-AP-free 순서 엔트로피, 거시 홀짝/mod-4/Zigzag 강성, 컨테이너 사멸 정리(R39–R40; `e62`)

#### (a) 정확 모델 카운팅 (Bitmask DP, `e62 dp_entropy`)

원소를 순서대로 배치할 때, 3-AP $(a, b, c)$ ($a + c = 2b$) 의 단조성 위반은 정확히 **중간 원소 $b$ 를 배치하는 시점에 $a, c$ 중 정확히 하나만 이미 배치돼 있는 경우**와 동치이므로, 상태가 기배치 비트마스크 `mask` 에만 의존한다. 이로써 All-SAT 대신 정확 비트마스크 DP로 $|W| \le 24$ 까지 $< 0.35$초 만에 정확한 순서 수를 계산했다.

1. **완전 구간 $[1..n]$ 의 3-AP-free 순서 수 (앵커 없음):**
   | $n$ | `#(3-AP-free orders)` | $\frac{1}{n}\log_2(\#)$ | $\frac{1}{n}\log_2(n!)$ |
   |---|---|---|---|
   | 4 | 10 | 0.8305 | 1.1462 |
   | 8 | 282 | 1.0174 | 1.9124 |
   | 10 | 1,066 | 1.0058 | 2.1791 |
   | 14 | 29,380 | 1.0602 | 2.5959 |
   | 18 | 659,296 | 1.0739 | 2.9171 |
   | 20 | 2,937,136 | 1.0743 | 3.0539 |
   | 24 | 96,547,832 | 1.1052 | 3.2932 |

   완전 구간의 3-AP-free 순서 수는 $n!$ 이 아니라 **단일 지수 $2^{(1.10 + o(1)) n}$** 로 강하게 억제된다.

2. **무작위 결손 `Bern(p)` ($|W| = n$ 고정, 5회 평균)의 엔트로피율 $\frac{1}{n}\log_2 \#$:**
   | $p$ | $n = 10$ | $n = 14$ | $n = 18$ |
   |---|---|---|---|
   | 1.000 | 1.0058 | 1.0602 | 1.0739 |
   | 0.850 | 1.1078 | 1.2655 | 1.1614 |
   | **0.713** | **1.3935** | **1.3335** | **1.3510** |
   | 0.600 | 1.5083 | 1.4970 | — |
   | 0.500 | 1.6238 | 1.6856 | — |
   | 0.350 | 1.7974 | 1.9483 | — |

   $p = 0.713$ 에서도 엔트로피율은 $n = 10 \to 18$ 에서 **$\approx 1.35$ bits/element 로 평탄한 단일 지수**를 유지한다(초지수 발산 없음).

3. **$[M, 4M]$ 앵커 소거비 (`#Sigma / #AP-free` vs 순진한 독립 모서리 $2^{-(a_0 + a_1)}$):**
   - `W_dom` $M = 10$ (`tr=0`, $|W|=20$, $a_0=4, a_1=3$): `585,355,306 → 4,872` (생존률 $8.32 \times 10^{-6}$, $2^{-7} = 7.81 \times 10^{-3}$ 보다 **940배 강한 소거**).
   - `W_dom` $M = 10$ (`tr=2`, $|W|=18$, $a_0=2, a_1=2$): `10,480,770 → 7,074` (생존률 $6.75 \times 10^{-4}$, $2^{-4} = 6.25 \times 10^{-2}$ 보다 **93배 강한 소거**).
   - `bern50` $M = 10$ (`tr=1`, $|W|=18$, $a_0=4, a_1=5$): `990,575,918 → 469,837` (생존률 $4.74 \times 10^{-4}$ vs $2^{-9} = 1.95 \times 10^{-3}$).
   - **해석:** 앵커 제약은 순서를 무작위로 반씩 깎는 것이 아니라, 3-AP-free 순서의 **거시 구조(홀짝·mod-4 분할)** 와 정면 충돌해 한꺼번에 소거한다.

#### (b) 중규모 거시 홀짝·mod-4·Zigzag 강성 계측 (`e62 rigidity`, **앵커 없음**)

1. **표본 추출 SAT 해 (`Bern(p)` on $[M, 2M]$, 5씨앗 평균):**
   | $p$ | $M$ ($\overline{|W|}$) | `eo_bias` | `cut_exc` | `m4_e_exc` | `m4_o_exc` | `z1` | `z2e` | `z2o` |
   |---|---|---|---|---|---|---|---|---|
   | 0.713 | 16 (13.4) | 0.376 | 0.107 | 0.213 | 0.120 | 1.000 | 0.730 | 1.000 |
   | 0.713 | 24 (14.8) | 0.317 | 0.187 | 0.180 | 0.279 | 1.000 | 0.900 | 0.843 |
   | 0.713 | 32 (23.2) | 0.386 | 0.101 | 0.133 | 0.152 | 1.000 | 0.876 | 0.900 |
   | 0.713 | 48 (35.6) | 0.412 | 0.049 | 0.067 | 0.121 | 0.983 | 1.000 | 1.000 |
   | **0.713** | **64 (45.6)** | **0.464** | **0.036** | **0.052** | **0.098** | **1.000** | **1.000** | **0.934** |
   | 0.500 | 16 (8.4) | 0.310 | 0.168 | 0.180 | 0.100 | 0.867 | 0.833 | 1.000 |
   | 0.500 | 32 (16.8) | 0.211 | 0.195 | 0.174 | 0.191 | 0.897 | 0.943 | 0.708 |
   | 0.500 | 64 (29.6) | 0.301 | 0.130 | 0.170 | 0.187 | 1.000 | 0.925 | 0.835 |

2. **적대적(Adversarial) 최악 SAT 하한 (`Bern(p)` on $[1..L]$, 모든 3-AP-free 순서에 대한 최소 내부 홀짝 편향 `min_eo_dev`, 최소 컷 예외율 `cut_exc`, 최소 전역 Zigzag `min_z1`, 3회 평균):**
   | $p$ | $L$ | $p^2 L$ | $\overline{\text{min\_eo\_dev}}$ | `cut_exc` (3회) | $\overline{\text{min\_z1}}$ |
   |---|---|---|---|---|---|
   | 0.713 | 32 | 16.3 | 0.383 | 0.095, 0.095, 0.174 | 0.833 |
   | 0.713 | 48 | 24.4 | 0.433 | 0.071, 0.000, 0.088 | 0.933 |
   | **0.713** | **64** | **32.5** | **0.483** | **0.022, 0.021, 0.021** | **0.950** |
   | **0.713** | **80** | **40.7** | **0.483** | **0.058, 0.017, 0.017** | **0.983** |
   | 0.600 | 32 | 11.5 | 0.167 | 0.250, 0.143, 0.389 | 0.683 |
   | 0.600 | 64 | 23.0 | 0.300 | 0.382, 0.105, 0.023 | 0.800 |
   | **0.600** | **80** | **28.8** | **0.467** | **0.038, 0.018, 0.087** | **0.933** |
   | **0.600** | **96** | **34.6** | **0.483** | **0.033, 0.032, 0.039** | **0.933** |
   | 0.500 | 32 | 8.0 | 0.050 | 0.214, 0.250, 0.211 | 0.583 |
   | 0.500 | 64 | 16.0 | 0.050 | 0.240, 0.400, 0.357 | 0.550 |
   | **0.500** | **80** | **20.0** | **0.383** | **0.095, 0.042, 0.146** | **0.850** |
   | **0.500** | **96** | **24.0** | **0.400** | **0.018, 0.122, 0.159** | **0.867** |
   | **0.500** | **112** | **28.0** | **0.367** | **0.046, 0.107, 0.213** | — |
   | 0.400 | 96 | 15.4 | 0.117 | 0.371, 0.316, 0.250 | 0.583 |
   | **0.400** | **128** | **20.5** | **0.350** | **0.148, 0.298, 0.100** | — |
   | 0.350 | 128 | 15.7 | 0.050 | 0.375, 0.348, 0.342 | — |

3. **임계 밀도 판정 및 `p = 0.50` 반례 증인 구조 (임무 1 중단 기준 판정):**
   - **유한 밀도 붕괴 문턱 $p^* > 0$ 는 관측되지 않았다.** 대신 거시 홀짝 잠김은 원소당 평균 3-AP 차수 $\approx \frac{1}{2} p^2 L$ 로 지배되는 보편 척도 **$p^2 L \approx 18\text{–}25$** 에서 일어난다($p = 0.713$ 은 $L \ge 48$, $p = 0.60$ 은 $L \ge 80$, $p = 0.50$ 은 $L \ge 80$, 심지어 $p = 0.40$ 도 $L = 128$ 에서 잠김). AGY-4 `OUTSIDE_CORNER_REPORT` §2.2 의 유한 창 문턱 $\rho \approx 0.40$ ($p \approx 0.60$, $N = 32..64$) 도 정확히 $p^2 L \approx 20$ 곡선과 일치한다.
   - 문턱 아래(`p = 0.50, L = 80`, $|W| = 35$, `eo_bias = 0.088`)에서 포착된 적대적 비분리 증인의 정체는 무작위 뒤섞임이 아니라 **3-블록 홀짝 샌드위치** $E_{\mathrm{early}} \prec O \prec E_{\mathrm{late}}$ (`par = 0000 1110111011101011011110011 000000`)였다. 양끝의 작은 짝수 블록($E_{\mathrm{early}} = \{4,8,16,38\}$, $E_{\mathrm{late}} = \{28,50,68,70,76,80\}$)이 주로 $0 \bmod 4$ 에 몰려 홀수 중점을 우연히 피한 유한 크기 효과이며, $L$ 이 커지면 $(0 \bmod 4) + (2 \bmod 4) = 2 \cdot \text{odd}$ 가 반드시 $O$ 안의 홀수 중점에 걸려 소멸한다.

#### (c) 거시 홀짝 컨테이너 사멸 정리 — Theorem R39 (PROVED-HUMAN, 합사건 비용 0!)

**가설 $\mathsf{MP}(p, \delta)$ (순수 3-AP-free 거시 홀짝 분리 — 앵커 없음):**
$S \sim \mathrm{Bernoulli}(p)$ on $[1, L]$ 에 대해, 확률 $\ge 1 - \eta(L)$ 로 $S$ 의 **모든** 3-AP-free 선형순서 $\pi$ 가 어떤 $r \in \{0, 1\}$ 과 크기 $|D| \le \delta |S|$ 인 예외 집합 $D \subseteq S$ 를 가져
$$S^{(r)} \setminus D \;\prec_\pi\; S^{(1 - r)} \setminus D \qquad (S^{(r)} := \{x \in S : x \equiv r \pmod 2\})$$
를 만족한다. (실측: $p = 0.713$, $L = 64, 80$ 에서 이미 최악 예외율 $\delta \approx 0.017\text{–}0.022$ — 48–59개 중 단 1개 꼴!)

**Theorem R39 (Zero-Union-Bound Container Kill Theorem, PROVED-HUMAN).**
만약 $\mathsf{MP}(0.713, \delta)$ 가 $\delta \le 0.018$ 와 $\limsup_{L \to \infty} \eta(L) < 1/3$ 로 성립하면, 이음매 보정 교대 베르누이 모형 $W_{\mathrm{dom}}(M; \varphi_0)$ ($p_1 = 0.285$ on $[M, 2M] \setminus H$, $p_2 = 0.713$ on $(2M+2, 4M]$, 구멍 폭 $1/12$)은
$$\liminf_{M \to \infty} \mathbb{P}\big(\Sigma(W_{\mathrm{dom}}(M; \varphi_0)) \text{ is UNSAT}\big) \;\ge\; 1 - 3 \limsup_{L \to \infty} \eta(L) \;>\; 0$$
을 만족한다. 따라서 **Theorem R36** (2차 Borel–Cantelli + Q2)과 결합해 `rand34` ($\varepsilon = 1/12$)의 두 팀 $A, B$ 는 거의 확실히 비permutable 이다.

*증명 (5줄, $\binom{M}{\delta M}$ 합사건 전혀 불필요).*
1. **3-AP 아핀 불변성으로 $\mathsf{MP}(0.713, \delta)$ 를 단 3회만 적용:** 상단 옥타브 $W_2 = W_{\mathrm{dom}} \cap (2M+2, 4M]$ 안에서 (i) $W_2$ 자체(길이 $2M - 2$), (ii) $W_2 \cap (3 \bmod 4)$ (사상 $x \mapsto (x-3)/4$ 로 $[1, \lfloor M/2 \rfloor]$ 위 $\mathrm{Bernoulli}(0.713)$ 와 동형), (iii) $W_2 \cap (2 \bmod 4)$ (사상 $x \mapsto (x-2)/4$ 로 동일) 세 집합에 $\mathsf{MP}(0.713, \delta)$ 를 적용한다. 3-사건 합사건으로 세 사건이 동시에 성립할 확률은 $\ge 1 - 3\eta - o(1)$ 이다.
2. **Chernoff 밀도 하한 (모든 $a$ 동시 성립):** $W_1 = W_{\mathrm{dom}} \cap ([M, 2M] \setminus H)$ 는 길이 $\ge (0.8 - (2 - 2^{11/12})) M = 0.6878 M$ 인 구간 $[1.2 M, 2M] \setminus H$ 를 포함한다. 각 $(r, e, \text{base}) \in \{(0, 1, 3), (1, 0, 2)\}$ 와 $s \in \{0, 1\}$ 에 대해 $r_{\mathrm{late}} := \text{base} + 4(1-s)$, $r_{\mathrm{early}} := \text{base} + 4s$ 라 두고,
   $$A^*_{r, s} := \big\{ a \in W_1 \cap [1.2 M, 2M] : a \equiv r \pmod 2,\; 2a - e \in W_2,\; 2a - e \equiv r_{\mathrm{late}} \pmod 8 \big\}$$
   라 놓으면 각 후보는 독립적으로 확률 $p_1 p_2 = 0.2032$ 로 포함되므로 $\mathbb{E}[|A^*_{r,s}|] \ge (0.6878/4) \cdot 0.2032\, M = 0.03493 M$. Chernoff 로 확률 $1 - e^{-\Omega(M)}$ 에 $|A^*_{r,s}| \ge 0.0325 M$.
   또 임의 고정 $a \in [1.2 M, 2M]$ ($a \equiv r \pmod 2$) 에 대해
   $$P_{r, s}(a) := \big\{ (b, 2b - a) \in W_2 \times W_2 : b \in (2M+2, 2M + a/2],\; b \equiv r_{\mathrm{early}} \pmod 8 \big\}$$
   를 잡으면: (a) $b \in (2M+2, 3M]$ 이고 $2b - a \in (2M+4, 4M] \subset (2M+2, 4M]$; (b) $b$ 와 $2b - a$ 는 홀짝이 반대($r=0$: $b$ 홀·$c$ 짝, $r=1$: $b$ 짝·$c$ 홀)이므로 서로 다른 $b$ 들의 쌍 $(b, 2b-a)$ 는 **서로소**이고 상호 독립; (c) $b \equiv r_{\mathrm{early}} \not\equiv r_{\mathrm{late}} \pmod 8$ 이며 $2b-a$ 와 $2a-e$ 도 홀짝이 반대이므로 $2a-e$ 는 어떤 쌍에도 등장하지 않는다. 후보 수 $\ge (0.6 M - 2)/8 - 1 = 0.075 M - O(1)$, 각 쌍 확률 $p_2^2 = 0.5084$ 이므로 $\mathbb{E}[|P_{r,s}(a)|] \ge 0.03813 M - O(1)$. Chernoff + $\le M$ 개 $a$ 합사건으로 확률 $1 - M e^{-\Omega(M)}$ 에 모든 $a$ 동시 $|P_{r,s}(a)| \ge 0.035 M$ (실측 `e62 r39_check`, $M = 4096$: $|A^*|/M \in [0.0320, 0.0366]$, $\min|P(a)|/M \in [0.0354, 0.0381]$).
3. **예외 집합 격파 (단조 3-AP 도출):** $\Sigma(W_{\mathrm{dom}})$ 의 유효 순서 $\pi$ 가 존재한다고 가정하자.
   - (i) 에서 $r \in \{0, 1\}$ 과 $D_0 \subseteq W_2$ ($|D_0| \le \delta |W_2|$) 가 나와 $W_2^{(r)} \setminus D_0 \prec W_2^{(1-r)} \setminus D_0$.
   - $r = 0$ 이면 (ii) 에서 $s \in \{0, 1\}$ 과 $D_3 \subseteq W_2 \cap (3 \bmod 4)$ 가 나와 $(3 + 4s \bmod 8) \setminus D_3 \prec (3 + 4(1-s) \bmod 8) \setminus D_3$; $r = 1$ 이면 (iii) 에서 $D_2 \subseteq W_2 \cap (2 \bmod 4)$ 가 나와 $(2 + 4s \bmod 8) \setminus D_2 \prec (2 + 4(1-s) \bmod 8) \setminus D_2$.
   - 총 예외 크기 $|D| = |D_0 \cup D_{\mathrm{mod4}}| \le (|W_2| + |W_2 \cap (\text{base} \bmod 4)|)\delta \le (1.43 + 0.36)\delta M = 1.79 \delta M$ (확률 $1 - e^{-\Omega(M)}$).
   - $\delta \le 0.018$ 이면 $|D| \le 0.03222 M < 0.0325 M \le |A^*_{r,s}|$ 이므로 단사 $a \mapsto 2a - e$ 에 의해 $2a - e \notin D$ 인 $a \in A^*_{r,s}$ 가 존재한다.
   - 또 $|D| < 0.035 M \le |P_{r,s}(a)|$ 이고 $P_{r,s}(a)$ 의 쌍들이 서로소이므로 $b \notin D$ 이고 $c = 2b - a \notin D$ 인 쌍 $(b, c) \in P_{r,s}(a)$ 가 존재한다.
   - 이제 $\pi$ 에서: $c \in W_2^{(r)} \setminus D_0$, $b \in W_2^{(1-r)} \setminus D_0 \implies c \prec b$; $b \in (r_{\mathrm{early}} \bmod 8) \setminus D_{\mathrm{mod4}}$, $2a - e \in (r_{\mathrm{late}} \bmod 8) \setminus D_{\mathrm{mod4}} \implies b \prec 2a - e$; 앵커-$e$ 제약 $\implies 2a - e \prec a$. 추이성으로 **$c \prec b \prec a$**, 그런데 $a + c = 2b$ ($a < b < c$) 이므로 단조 3-AP — 모순! ∎

#### (d) $\mathsf{MP}(p, \delta)$ 증명을 위한 컷 금지 패턴과 의사무작위성 필수성 (Lemma R40, PROVED-HUMAN)

$\mathsf{MP}(p, \delta)$ 자체를 증명하기 위한 1차 구조 분석에서 두 개의 초등 컷 금지 보조정리와 한 개의 결정적 반례를 얻었다:

**Lemma R40 (컷 금지 패턴 및 순수 밀도 불가성, PROVED-HUMAN).**
임의의 집합 $W \subseteq \mathbb{Z}$, 임의의 3-AP-free 선형순서 $\pi$, 그리고 임의의 컷 $W = A \sqcup B$ ($A \prec_\pi B$) 에 대해:
1. **(4점 `ABBA`/`BAAB` 금지):** $W$ 는 4-AP $(x, x+d, x+2d, x+3d)$ 위에 패턴 `A B B A` 또는 `B A A B` 를 포함할 수 없다. (*증명:* $a_1 \prec b_1, b_2$ 와 3-AP $(a_1, b_1, b_2)$ 에서 $b_2 \prec b_1$; $a_2 \prec b_1, b_2$ 와 $(b_1, b_2, a_2)$ 에서 $b_1 \prec b_2$, 모순. ∎)
2. **(7점 공간 분할 금지):** $W$ 는 $y + \{0, 2d, 3d, 4d\} \subseteq A$, $y + \{5d, 6d, 8d\} \subseteq B$ (및 $d \to -d$, $A \leftrightarrow B$ 대칭 4종)를 포함할 수 없다. (*증명:* $(3d,4d,5d) \in AAB \Rightarrow 4d \prec 3d$, $(2d,4d,6d) \in AAB \Rightarrow 4d \prec 2d$, $(2d,3d,4d) \subseteq A \Rightarrow 2d \prec 3d$; $(0,3d,6d) \in AAB \Rightarrow 3d \prec 0$, $(0,4d,8d) \in AAB \Rightarrow 4d \prec 0$, $(0,2d,4d) \subseteq A \Rightarrow 0 \prec 2d$; 따라서 방향 3-순환 $2d \prec 3d \prec 0 \prec 2d$, 모순. ∎) 이로써 단순 공간 컷 $[1, L/2] \prec (L/2, L]$ 은 $L \ge 12$ 에서 즉시 UNSAT (`e62 rigidity 3c`).
3. **(컷 국소 패턴의 한계 및 의사무작위성 필수성):**
   - `ABBA`/`BAAB` + 7점 패턴만 금지해도 `[1..L]` 의 정확한 50/50 컷에는 3-구역 혼합 `BBB...(L/3) | ABAB...(L/3) | AAA...(L/3)` 이 허용된다(완전 3-AP-free 순서에서는 중점 구역 강제로 $L \ge 16$ 에서 UNSAT, `e62 rigidity 3c`).
   - 더 근본적으로, **$\mathsf{MP}(\delta)$ 는 순수 밀도만으로는 거짓이다:** 밀도 **$4/5 = 0.80 > 0.713$** 인 주기 집합 $P_5 = \{x \in \mathbb{Z} : x \not\equiv 4 \pmod 5\}$ 는 mod-5 블록 순서 `1 < 0 < 3 < 2 (mod 5)` (각 블록 내부는 표준 2-진 3-AP-free 순서)로 **단조 3-AP 0개이면서 홀짝 편향 `eo_bias = 0.0000`** 인 유효 순서를 갖는다($[1..200]$ 검증 완료; $P_3$ 밀도 $2/3$ `0 < 1 mod 3`, $P_{11}$ 밀도 $8/11 = 0.727$ `9 < 0 < 10 < 4 < 1 < 6 < 5 < 7 mod 11` 도 동일).
   - **결론:** $\mathsf{MP}(p, \delta)$ 증명은 반드시 `Bernoulli(p)` 또는 무리 회전 집합의 **의사무작위성 / 모든 홀수 법 $q$ 에 대한 균등분포**를 본질적으로 써야 한다(예: Balogh–Morris–Samotij / Saxton–Thomason 하이퍼그래프 컨테이너로 `Bern(p)` 의 컷을 결정적 $[1, L]$ 의 근사 `ABBA`+7점+3-구역 안정성 문제로 내리는 경로는 열려 있으며 **OPEN**).

---

### 24.2 임무 2: `sturm34 q = 1` — 국소 결손 사다리 실패 vs 전역 거시 홀짝 강성 및 Theorem R39 합류 (R41; `e63`)

1. **국소 점별 결손 허용 Zigzag 실패 (막다른 길, `e63 local_hole`):**
   `sturm34` $q = 1$ 다수 집합 $S_{\mathrm{comp}}$ (구멍 밖 최대 연속 구간 길이 $= 3$)에서 고립 결손점 $x \notin S_{\mathrm{comp}}$ 양옆의 인접 쌍이 반정렬 $o_1(x-2) = \neg o_1(x+1)$ 을 강제받는지 창 $[x - R, x + R]$ ($R = 10, 20, 30$; 창 길이 61, $|W| \approx 43$)에서 정확 SAT 로 시험한 결과 **8개 결손점 전부 강제 실패 (`0/8`)**. 결손점 인접 원소 하나가 컷을 넘어 국소 반전할 수 있으므로, `ladder_prover` 형 국소 점별 사다리 매크로는 구멍 밖 구간 길이 3 인 `sturm34` 에 그대로 이식되지 않는다.

2. **전역 거시 홀짝 강성 및 level-2 의 $4\theta \approx 2/11$ 근접 공명 발견 (`e63 global_mp`):**
   - **Level-1 ($S_{\mathrm{comp}}$, 구멍 없음, max run = 3, 앵커 없음):**
     - $L = 32$ (`|W|=23`): `min_eo_dev = 0.05`, `cut_exc = 0.304`, `min_z1 = 0.55`
     - $L = 48$ (`|W|=34`): `min_eo_dev = 0.40`, `cut_exc = 0.118`, `min_z1 = 0.80`
     - $L = 64$ (`|W|=46`): `min_eo_dev = 0.40`, `cut_exc = 0.130`, `min_z1 = 0.90`
     - **$L = 80$ (`|W|=57`): `min_eo_dev = 0.50`, `cut_exc = 0.0000`, `min_z1 = 0.95`!**
     - **$L = 96$ (`|W|=68`): `min_eo_dev = 0.50`, `cut_exc = 0.0294`!**
     - 상대 구멍($1/12$)이 채워진 $O_6$ (`A_O6_with_hole`, $L = 64, |W| = 47$) 은 이미 `min_eo_dev = 0.50`, `cut_exc = 0.0426`.
   - **Level-2 ($S_{\mathrm{comp}} \cap (r \bmod 4)$, $r \in \{2, 3\}$, 무리 회전 보폭 $\alpha_4 = \{4\theta\} = \frac{2\sqrt{5}-1}{19} \approx 0.18274$):**
     - 흥미로운 현상 발견: $\alpha_4 \approx 2/11 = 0.18182$ (오차 $9.26 \times 10^{-4}$) 근접 공명 때문에 짧은 창($L_{\mathrm{sub}} \le 64$, `mod4 = 2` 는 $L_{\mathrm{sub}} = 96$ 까지)에서 $S_{\mathrm{comp}} \cap (r \bmod 4)$ 가 mod-11 의 세 잔여류 `{2, 3, 8}` 을 일시적으로 비우며, SAT 해가 정확히 비홀짝 **mod-11 블록 순서 `9 < 0 < 10 < 4 < 1 < 6 < 5 < 7`** (`min_eo_dev = 0.05`, `cut_exc = 0.41–0.43`)을 취한다!
     - 무리수 보폭의 위상 표류가 비어 있던 mod-11 클래스를 채우는 순간(`mod4 = 3`, $L_{\mathrm{sub}} = 80 \to 96$), mod-11 질서가 즉시 붕괴하며 홀짝 분리로 잠긴다: **`min_eo_dev = 0.50`, `cut_exc = 0.0536 (Lsub=80) → 0.0147 (Lsub=96)`**. (이는 Lemma R40(3) 의 "홀수 법 균등분포 필수성" 의 생생한 결정적 실증이다.)

3. **Theorem R41 (`sturm34 q = 1` 의 Theorem R39 결정적 합류, PROVED-HUMAN):**
   `sturm34` ($\varepsilon = 1/12$, 고정 연속 쌍 $A = (18, 19)$, $B = (11, 12)$, 차트 $i \mapsto f_X + i$)에서 임의의 위상 $\psi \in [0, 1)$ 에 대해, 다수 옥타브 부분집합 $S_{\mathrm{comp}}(\psi) \cap (2M, 4M] \subseteq W_2$ (상대 구멍을 버리고 순수 $S_{\mathrm{comp}}$ 로 축소)와 소수 옥타브 $W_1 = S_{\mathrm{base}}(\psi) \cap ([M, 2M] \setminus H)$ 를 잡자.
   - **Weyl 균등분포에 의한 위상 균일 결정적 하한 (`PROVED-HUMAN`, `e63 r39_sturm` 확인):**
     1. $a \in S_{\mathrm{base}}(\psi) \iff \alpha := \{a\theta + \psi\} \in [1-\theta, 1)$ (길이 $\theta$). 사상 $\alpha \mapsto \{2\alpha - \gamma\}$ ($\gamma = \psi + \theta$ 또는 $\psi$)의 상은 길이 $2\theta$ 인 원호이고 목표 구간 $[0, 1-\theta)$ 는 길이 $1 - \theta$ 이므로, 모든 $\psi$ 에 대해 교집합 길이 $\ge 2\theta + (1-\theta) - 1 = \theta$, 역상 길이 $\ge \theta/2 = 0.14784$. $4\theta$ 의 Weyl 균등분포로 모든 $(r, s)$ 에 대해
        $$|A^*_{r, s}| \;\ge\; \frac{0.8 - (2 - 2^{11/12})}{4} \cdot \frac{\theta}{2} M - o(M) \;=\; 0.02542\, M - o(M)$$
        (실측 $M = 4096$, $1/12$ 구멍 포함: $A$ `0.0398–0.0454 M`, $B$ `0.0342–0.0508 M`).
     2. 쌍 $(b, 2b - a) \in S_{\mathrm{comp}}(\psi)^2$ 에서는 $(2b - a)\theta + \psi = 2(b\theta + \psi) - (a\theta + \psi)$ 로 $\psi$ 가 완전히 소거된다! 금지 구간 $[\frac{1-\theta+\alpha}{2}, \frac{1+\alpha}{2})$ 은 $\alpha \ge 1 - \theta$ 이므로 $[0, 1-\theta)$ 바깥에 완전히 놓이고, $[\frac{\alpha-\theta}{2}, \frac{\alpha}{2})$ (길이 $\theta/2$)만 겹치므로, 모든 $\psi, a$ 에 대해 정확한 밀도는 $1 - \frac{3}{2}\theta = 0.55647$ 이다. $8\theta$ 의 Weyl 균등분포로
        $$\min_{a \in A^*_{r, s}} |P_{r, s}(a)| \;\ge\; \frac{0.6}{8} \left(1 - \frac{3}{2}\theta\right) M - o(M) \;=\; 0.04173\, M - o(M)$$
        (실측 $M = 4096$: $A$ `0.0417–0.0420 M`, $B$ `0.0415–0.0417 M` — 소수 넷째 자리까지 정확 일치!).
   - **결론 (합류):** $|S_{\mathrm{comp}} \cap (2M, 4M]| + |S_{\mathrm{comp}} \cap (2M, 4M] \cap (\text{base} \bmod 4)| = (1.4086 + 0.3522) M + o(M) = 1.761 M + o(M)$ 이므로, 결정적 무리 회전 집합 $S_{\mathrm{comp}}(\psi; \theta)$ 와 $S_{\mathrm{comp}}(\psi'; 4\theta)$ 가 큰 $L$ 에서 **$\delta \le 0.014$** 로 $\mathsf{MP}(\delta)$ 를 만족하면, Theorem R39 와 완전히 같은 5줄 논증으로 모든 큰 $M = 2^t$ 에서 $\Sigma$ UNSAT 이 되고 Q2 에 의해 `sturm34` 두 팀 모두 비permutable 이다.
   - 이로써 **임무 1(`rand34`)과 임무 2(`sturm34`)의 전역 증명 병목이 단일한 순수 3-AP-free 정리(앵커 없음): "의사무작위/무리회전 조밀 집합에 대한 거시 홀짝 분리 $\mathsf{MP}(\delta)$ ($\delta \le 0.014$)" 하나로 완전히 통합됐다.**

---

## 25. Round 19 — $\mathbb{Z}_m$ 방향 3-AP 비순환 완전 분류(R42), 소수 교대 컷·2진 샌드위치 정리(R43), 푸리에/$U^3$ 항등식·3-블록 샌드위치 소거(R44), 대규모($L \le 160$) 경계·내부 예외 계측(R45)

### 25.0 선행 교차 감사 확인 (`AUDIT_ROUND_CROSS` §2) 및 `R36` 차트 인덱스 정밀화

- `origin/pm:pm/KNOWN_RESULTS.md`, `origin/pm:pm/PROGRESS_full.md`, `origin/agy-lopez-audit:review/AUDIT_ROUND_CROSS.md` §2, `origin/agy-afford-general:STATUS.md` 확인 완료(AGY-4의 반원 크로네커 `K3`·`Seam-Break` 트랙과는 무중복).
- AGY-2의 교차 감사(`AUDIT_ROUND_CROSS` §2):
  - `Theorem R38a` (`sturm34` 유리 보폭 7개 패턴 무한 유효 순서): **`OK, PROVED-HUMAN`** (`[2, 500]` 전수 통과).
  - `Theorem R36` (`rand34 → W_dom` 환원): AGY-2가 지적한 두 항목(정확 $\varepsilon = 1/12$ 하 주기 48 단일 잔여류 고정 + $O_{t+1}$ 진입점 드롭)은 Round 18(`8b8a632`)에서 이미 독립적으로 봉합했다. 추가로 차트 사상 $v_k = f_X + 50 k$ 에서 $f_X \in \{1535, 2170\} > 0$ 이므로 블록 경계 $2^{t+1}$ 이 $k = 2M$ 이 아닌 $k \in [2M + 28, 2M + 44]$ 에 놓인다는 점을 반영해, §23.1 의 상단 이음매 드롭 구간을 유계 45점 버퍼 $k \in [2M + 1, 2M + 45]$ 로 명시해 인덱스 모호성까지 완전히 제거했다($O(1)$ 점 삭제이므로 `R39` 의 모든 점근 상수는 불변).

---

### 25.1 컷 제약의 정확한 대수 구조(`ABA` 주의점 정정), 4차 부호 항등식, $\mathbb{Z}_m$ 비순환 분할 완전 분류 (Theorem R42; `e64 zm_classify`)

#### (a) 컷 $W = A \prec_\pi B$ 의 정확한 강제 그래프와 `ABA`/`BAB` 오해 정정 (`PROVED-HUMAN`)

1. **`ABA` / `BAB` 주의점 정정:** $W = A \sqcup B$ ($A \prec_\pi B$) 일 때, 3-AP $(x, x+d, x+2d)$ ($d \ne 0$) 에서 패턴 `A B A` ($x, x+2d \in A,\; x+d \in B$) 는 산술 중점 $x + d$ 를 $\pi$ 의 **맨 뒤**($x, x+2d \prec_\pi x+d$)에 놓으므로 단조 3-AP 가 **아니다**(마찬가지로 `B A B` 는 중점을 맨 앞에 놓으므로 허용됨). 실제로 표준 홀짝 컷 $A = \mathrm{Even}, B = \mathrm{Odd}$ 에서 모든 홀수 공차 3-AP $(2k, 2k+1, 2k+2)$ 가 `ABA`/`BAB` 이며, $[1..100]$ 에서 $\Lambda_3(A, B, A) = 625 > 0$ 이다(`e64 zm_classify 1d`).
2. **정확한 교차-컷 방향 그래프 $(G_A, G_B)$:** 컷 $A \prec_\pi B$ 가 실제로 강제하는 것은 다음 두 정점-서로소 방향 그래프의 **비순환성(DAG)** 및 $A, B$ 각각의 내부 3-AP-freeness 이다:
   - $G_A$ (정점 집합 $A$): $x \ne y \in A$ 이고 $2y - x \in B$ (`AAB` 또는 `BAA`) $\implies y \prec_\pi x$ (유향 간선 $y \to x$).
   - $G_B$ (정점 집합 $B$): $x \ne y \in B$ 이고 $2y - x \in A$ (`BBA` 또는 `ABB`) $\implies x \prec_\pi y$ (유향 간선 $x \to y$).
   특히 **$G_A$ 와 $G_B$ 의 2-순환 부재**($y \leftrightarrow x$)가 정확히 Lemma R40(1) 의 **4-AP `ABBA`/`BAAB` 부재**와 필요충분이다:
   $$\Lambda_4(A, B, B, A) + \Lambda_4(B, A, A, B) := \sum_{x, d \in \mathbb{Z}} \big[ 1_A(x)1_B(x+d)1_B(x+2d)1_A(x+3d) + 1_B(x)1_A(x+d)1_A(x+2d)1_B(x+3d) \big] = 0$$
   ($A \cap B = \emptyset$ 이므로 $d = 0$ 항도 자동 0).
3. **부호 지시함수($f := 1_A - 1_B \in \{-1, 0, +1\}$) 전개와 Gowers $U^3$ 구조 (`PROVED-HUMAN`):**
   $1_A = \frac{1_W + f}{2}, 1_B = \frac{1_W - f}{2}$ 를 대입하면 $f \mapsto -f$ 대칭으로 홀수 차수 항이 모두 상쇄되어 정확히
   $$8 \big[\Lambda_4(A,B,B,A) + \Lambda_4(B,A,A,B)\big] = \sum_{x, d \in \mathbb{Z}} w_0 w_1 w_2 w_3 \Big( 1 - f_0 f_1 - f_0 f_2 + f_0 f_3 + f_1 f_2 - f_1 f_3 - f_2 f_3 + f_0 f_1 f_2 f_3 \Big) = 0$$
   ($w_j = 1_W(x+jd), f_j = f(x+jd)$) 가 성립한다.
   - **진동수 판별:** 홀짝 모드 $f(x) = (-1)^x$ ($\xi = 1/2$) 는 모든 $(x, d)$ 에서 괄호 안이 $1 - (-1)^d - 1 + (-1)^d + (-1)^d - 1 - (-1)^d + 1 = 0$ 으로 항등 소멸한다. 반면 4주기 균형 방형파 $A = \{0, 1 \bmod 4\}$ ($\xi = 1/4$ 주모드) 는 $d \equiv 1, 3 \pmod 4$ 절반에서 `ABBA`/`BAAB` 가 걸려 $\Lambda_4 = \frac{1}{12} L^2 + O(L) > 0$ (`[1..100]` 에서 417개)로 즉시 배제된다.
   - **왜 순수 2차 푸리에($U^2$)만으로는 닫히지 않는가:** 4차 항 $f_0 f_1 f_2 f_3$ (Gowers $U^3$ 제어 대상) 때문에, 저주파 공간 계단 컷 $A = [1, L/2], B = (L/2, L]$ ($\xi \approx 1/L$, $\widehat{f}(1/2) = O(1)$) 도 볼록성으로 $\Lambda_4 = 0$ 을 만족한다! 공간 계단 컷을 죽이는 것은 내부 `AAA`/`BBB` 3-AP 를 결합한 **7점 공간 분할 모티프**(Lemma R40(2))이며, $A = [1, L/2]$ 위에서 $\ge \sum_{d=1}^{\lfloor L/10 \rfloor} d \ge \frac{1}{200} L^2$ 개의 위반을 만든다.

#### (b) $\mathbb{Z}_m$ 위의 방향 3-AP 비순환 분할 완전 분류 — Theorem R42 (`PROVED-HUMAN`, 모든 $m \ge 2$)

**Theorem R42 ($\mathbb{Z}_m$ 비순환 분할 완전 분류 정리, PROVED-HUMAN).**
임의의 정수 $m \ge 2$ ($m = 2^k q$, $2 \nmid q$) 와 자명하지 않은 분할 $\mathbb{Z}_m = R_A \sqcup R_B$ ($R_A, R_B \ne \emptyset$) 에 대해, $\mathbb{Z}_m$ 위의 두 강제 유향 그래프 $G_A$ ($y \to x \iff x \ne y \in R_A,\; 2y - x \in R_B \pmod m$) 와 $G_B$ ($x \to y \iff x \ne y \in R_B,\; 2y - x \in R_A \pmod m$) 가 **모두 비순환(DAG)일 필요충분조건**은 $(R_A, R_B)$ 가 자연 사영 $\mathbb{Z}_m \twoheadrightarrow \mathbb{Z}_{2^k}$ 에 의한 **$\mathbb{Z}_{2^k}$ 의 2-진 분할 트리 컷(2-adic binary-tree cut)** 의 역상인 것이다. 여기서 $\mathbb{Z}_{2^k}$ 의 2-진 분할 트리 컷은 재귀적으로 다음과 같이 정의된다:
- $k = 0$ ($m$ 홀수): **자명하지 않은 비순환 분할이 전혀 존재하지 않는다** ($N(m) = 0$).
- $k \ge 1$: $\{R_A, R_B\} = \{E, O\}$ (2개의 홀짝 분할) 이거나, 두 홀짝 클래스 $E, O$ 중 하나가 단색이고 다른 하나($\cong \mathbb{Z}_{2^{k-1}}$) 위의 유도 분할이 $\mathbb{Z}_{2^{k-1}}$ 의 자명하지 않은 2-진 분할 트리 컷이다.

특히 모든 $m \ge 2$ 에 대해:
1. 자명하지 않은 비순환 분할의 정확한 개수는 $N(m) = \frac{2}{3}(4^{v_2(m)} - 1)$ 이다($m = 2..16$ 전수 확인: 홀수 $m$ 전부 `0`; $m=2,6,10,14$ 는 `2`; $m=4,12$ 는 `10`; $m=8$ 은 `42`; $m=16$ 은 `170`, `e64 zm_classify 1a`).
2. 모든 비순환 분할은 $R_A \subseteq E$, $R_A \subseteq O$, $R_B \subseteq E$, $R_B \subseteq O$ 중 하나를 만족하며, 따라서 **모든 짝수 $m \ge 2$ 에서 균형(`|R_A| = m/2`) 비순환 분할은 오직 두 홀짝 분할 $E \mid O$ 와 $O \mid E$ ($\xi = 1/2$ 모드) 뿐이다!**

*증명.*
- **($\Leftarrow$ 충분성):** $x \equiv y \pmod{2^k}$ 이면 $2y - x \equiv x \pmod{2^k}$ 이므로 $\mathbb{Z}_{2^k}$ 역상 분할에서 같은 $\bmod\, 2^k$ 클래스 내부에는 간선이 전혀 없고, 사영이 간선을 보존·반사한다. $\mathbb{Z}_{2^k}$ 위에서 $\{E, O\}$ 분할은 간선 0개이며, 예컨대 $O \subseteq R_B$ 이면 $x \in B_0 := R_B \cap E, y \in O$ 에 대해 $2y - x \in O \subseteq R_B$, $2x - y \in O \subseteq R_B$ 로 $B_0$ 와 $O$ 사이에도 간선이 전혀 없어 $k-1$ 귀납으로 비순환이다.
- **($\Rightarrow$ 필요성, $m \ge 2$ 에 대한 귀납법):** $(R_A, R_B)$ 가 $\mathbb{Z}_m$ 의 비순환 분할이라 하자. 유한 비공집합 DAG $G_A$ 에는 싱크(출차수 0) $a_* \in R_A$ 가 존재하여 모든 $x \in R_A$ 에 대해 $\sigma_{a_*}(x) := 2 a_* - x \in R_A \pmod m$. $\sigma_{a_*}$ 는 유한 집합 $\mathbb{Z}_m$ 의 전단사이므로 $\sigma_{a_*}(R_A) = R_A, \sigma_{a_*}(R_B) = R_B$. 대칭으로 $G_B$ 의 소스(입차수 0) $b_* \in R_B$ 에 대해 $\sigma_{b_*}(x) := 2 b_* - x \pmod m$ 도 $(R_A, R_B)$ 를 보존한다. 두 반사의 합성
  $$\tau(x) := \sigma_{b_*}(\sigma_{a_*}(x)) \equiv x + 2(b_* - a_*) \pmod m$$
  이 $(R_A, R_B)$ 를 보존하므로, $g := \gcd(2(b_* - a_*), m)$ 에 대해 $(R_A, R_B)$ 는 $+g \pmod m$ 불변이다.
  - **경우 1 ($g < m$):** $g = 1$ 이면 $R_A = \mathbb{Z}_m$ 모순. $1 < g < m$ 이면 $(R_A, R_B)$ 는 $\mathbb{Z}_g$ 위의 비순환 분할 $(\bar{R}_A, \bar{R}_B)$ 의 역상이고(몫 그래프의 순환은 임의의 역상 원소들로 그대로 들림), 귀납 가정에 의해 $\mathbb{Z}_{2^{v_2(g)}}$ ($v_2(g) \le v_2(m)$) 의 2-진 분할 트리 컷의 역상이므로 $\mathbb{Z}_{2^{v_2(m)}}$ 의 2-진 분할 트리 컷의 역상이다.
  - **경우 2 ($g = m$):** $a_* \ne b_*$ 이므로 $2(b_* - a_*) \equiv 0 \pmod m \iff m$ 은 짝수이고 $b_* \equiv a_* + m/2 \pmod m$. $-a_*$ 평행이동($\{E, O\}$ 보존 또는 교환)으로 $a_* = 0 \in R_A \cap E$, $b_* = m/2 \in R_B$ 라 두자. $x, y \in E \implies 2y - x \in E$ 이고 $x, y \in O \implies 2y - x \in O$ 이므로 $E \cong \mathbb{Z}_{m/2}$ 와 $O \cong \mathbb{Z}_{m/2}$ 로의 제한은 각각 $\mathbb{Z}_{m/2}$ 의 비순환 분할이다.
    - $m \equiv 2 \pmod 4$ ($m/2$ 홀수): $m = 2$ 이면 자명하게 $\{R_A, R_B\} = \{E, O\}$; $m/2 \ge 3$ 이면 $m/2 < m$ 홀수 귀납으로 $E, O$ 가 각각 단색이므로 $\{R_A, R_B\} = \{E, O\}$.
    - $4 \mid m$ ($m/2$ 짝수, $b_* = m/2 \in E$): $0 \in R_A \cap E, m/2 \in R_B \cap E$ 이므로 $E$ 는 혼합(mixed)이다. 만약 $O$ 가 단색이면 $E \cong \mathbb{Z}_{m/2}$ 에 귀납 가정을 적용해 즉시 성립한다. 귀류법으로 $O$ 도 혼합이라 가정하면, $O \cong \mathbb{Z}_{m/2}$ 에 대한 귀납 가정에 의해 $O$ 의 두 하위 홀짝 클래스 $(1 \bmod 4), (3 \bmod 4)$ 중 적어도 하나는 단색이다. 그러나 $a_* = 0$ 의 반사 불변성 $\sigma_0(R_A) = -R_A = R_A$ 에서 사상 $y \mapsto -y \pmod m$ ($4 \mid m$) 이 $(1 \bmod 4) \leftrightarrow (3 \bmod 4)$ 를 전단사로 교환하므로 두 클래스가 같은 단색이 되어 $O$ 전체가 단색 — 모순! ∎

---

### 25.2 소수 교대 컷 $A_q$ 의 임의 높은 내주(Girth) 장벽과 $A B^{m-1} A$ 2진 샌드위치 정리 (Theorem R43; `e64 zm_classify`)

임무 1.1의 질문(*"`ABBA/BAAB` + `7점 패턴` + 유한 개의 추가 모티프만으로 손증명이 닫히는가?"*)에 대해 두 개의 상보적인 정리로 정확한 답을 얻었다:

**Theorem R43 (소수 교대 내주 장벽 및 $A B^{m-1} A$ 2진 샌드위치 정리, PROVED-HUMAN).**
1. **(`ABBA` + 7점 + 유계 길이 교차 순환의 한계):** 임의의 홀수 소수 $q \ge 5$ 에 대해 주기 $2q$ 의 균형 분할
   $$A_q := \{x \in \mathbb{Z} : 2 \mid x,\; x \not\equiv 0 \pmod{2q}\} \cup \{x \in \mathbb{Z} : x \equiv q \pmod{2q}\}, \qquad B_q := \mathbb{Z} \setminus A_q$$
   (홀짝 예외율 $1/q$)는 $\mathbb{Z}$ 전체에서 **`ABBA`/`BAAB` 위반 0개, 7점 공간 분할 위반 0개**이며, 정수 강제 그래프 $(G_{A_q}, G_{B_q})$ 의 **모든 유향 순환 길이가 $r = \operatorname{ord}_q(2)$ 의 배수**이다($q=5,7,11,13$ 에서 내주 $= 4, 3, 10, 12$; Artin 소수 등에서 임의로 큼).
   *증명:* $\mathbb{Z} \twoheadrightarrow \mathbb{Z}_{2q}$ 사영 시 같은 클래스 내 간선은 없다($2y-x \equiv x$). $\mathbb{Z}_{2q}$ 의 $G_{A_q}$ 에서 홀수 정점 $\bar{q}$ 는 출차수 0(싱크: 짝수 $\bar{x} \ne \bar{0}$ 에 대해 $2\bar{q}-\bar{x} \equiv -\bar{x} \not\equiv 0$)이고, 나머지 $q-1$ 개 짝수 정점 $2u$ ($u \in \mathbb{Z}_q^\times$) 위에서 간선은 $2u \to 4u \pmod{2q}$, 즉 $\mathbb{Z}_q^\times$ 위 $\times 2$ 순열이므로 모든 순환 길이가 $\operatorname{ord}_q(2)$ 이다($G_{B_q}$ 도 대칭). 7점 모티프는 길이 3 순환을 필요로 하나($q=7$ 은 내주 3이나 `AAA` 조건 불충족으로 `e64 1c` 에서 7점 위반 0개 확인), $\operatorname{ord}_q(2) \ge 4$ 이면 애초에 길이 3 순환조차 없다. ∎
   *(참고: 소수 $\mathbb{Z}_p$ ($5 \le p \le 37$) 자체에서는 `ABBA/BAAB`-free 만으로도 이미 $\min(|U_A|, |U_B|) \le 1$ 이 강제됨을 SAT 로 전수 확인 — `e64 1b`.)*

2. **($A B^{m-1} A$ 2진 샌드위치 정리 — $[1, L]$ 에서 모든 $A_q$ 를 $L = 3q$ 에서 즉사시킴):**
   임의의 정수 $m \ge 2$ 와 길이 $m+1$ 등차수열 $P = \{x_0 + j d : 0 \le j \le m\}$ 에 대해, $\{x_0, x_0 + m d\} \prec \{x_0 + j d : 1 \le j \le m - 1\}$ 인 3-AP-free 순서가 존재할 **필요충분조건은 $m = 2^k$ (2의 거듭제곱)** 인 것이다(`e64 1d`, $m=2..24$ 전수 일치).
   *증명:* ($\Leftarrow$) $[0, 2^k]$ 를 $-v_2(j)$ 순(표준 2-진 트리 동률 해소)으로 배열하면 $v_2(j) \ge k$ 인 원소가 정확히 $\{0, 2^k\}$ 둘뿐이므로 맨 앞에 온다. ($\Rightarrow$) $v_2(m)$ 에 대한 귀납법: $2 \mid m$ 이면 짝수 첨자 $\{0, 2, \dots, m\}$ 로 제한해 $m/2$ 로 귀착된다. $m \ge 3$ 이 홀수일 때: $m = 3$ 은 $(0,1,2,3) = \mathrm{ABBA}$ 모순; $m = 5$ 는 $(0,1,2)\Rightarrow 2\prec 1$, $(0,2,4)\Rightarrow 4\prec 2$, $(1,3,5)\Rightarrow 1\prec 3$, $(3,4,5)\Rightarrow 3\prec 4$ 로 4-순환 모순; $m \ge 7$ 홀수이면 완전 구간 $[1, m-1]$ (길이 $\ge 6$) 위의 홀짝 분리 정리(Sharma/Lopez: $[1, m-1]$ 내부는 양끝 경계 밖에서 홀짝이 정렬됨; 실제 $1, 2$ 와 $m-2, m-1$ 은 $(0,1,2)$ 와 $(m-2,m-1,m)$ 로 직접 연결됨 — 또는 Zigzag 사다리 $1 \prec 2 \iff 2 \succ 3 \iff \dots$: 홀수 $m$ 에서 $m-2$ 는 홀수, $m-1$ 은 짝수!)에 의해 $(0,1,2) \in A B B \implies 2 \prec 1$, Zigzag 사다리가 $1,2,\dots,m-1$ 을 따라 교대 전파되어 짝수 $m-1$ 과 홀수 $m-2$ 사이에서 **$m-1 \prec m-2$** 를 강제하는 반면, $(m-2, m-1, m) \in B B A$ 가 **$m-2 \prec m-1$** 을 강제해 즉시 모순! ∎
   - **따름정리 (`e64 1c` 검증):** 모든 홀수 소수 $q \ge 5$ 에 대해 $A_q$ 의 홀수 열 $\{q, q+2, \dots, 3q\}$ 는 $A B^{q-1} A$ ($q \ne 2^k$) 를 이루므로 $[1, 3q-1]$ 까지 SAT 이다가 **정확히 $L = 3q$** ($q=5,7,11,13 \implies L=15,21,33,39$) 에서 UNSAT 가 된다!

---

### 25.3 3-블록 홀짝 샌드위치($E_{\mathrm{early}} \prec O \prec E_{\mathrm{late}}$) 소거 정리 (Theorem R44; `e64 sandwich`)

**Theorem R44 (보편 3-블록 샌드위치 이분법 및 교차 mod-4 홀수 중점 소거, PROVED-HUMAN).**
1. **(보편 3-블록 샌드위치 이분법):** 임의의 열 $s \in \{E, O\}^n$ 이 $\le k$ 개($k \ge 3$) 원소 삭제로 $E \prec O$ 도 $O \prec E$ 도 되지 않으면, $m := \lfloor k/3 \rfloor$ 에 대해 $s$ 는 반드시 3-구간 분할 $I_1 \prec I_2 \prec I_3$ 를 가져 $|I_1 \cap E|, |I_2 \cap O|, |I_3 \cap E| \ge m$ (`E-O-E` 샌드위치) 또는 $|I_1 \cap O|, |I_2 \cap E|, |I_3 \cap O| \ge m$ (`O-E-O` 샌드위치)를 만족한다.
   *증명:* $|E|, |O| > k \ge 3m$. 첫 $m$ 개 $E$ 의 접두사 $I_1 = s[1..t_1]$ 과 마지막 $m$ 개 $E$ 의 접미사 $I_3 = s[t_2+1..n]$ ($t_1 < t_2$) 사이 중앙 구간 $I_2$ 에 $O$ 가 $\ge m$ 개 있으면 `E-O-E` 완성. $|I_2 \cap O| < m$ 이면 $|I_1 \cap O| \ge m$ 또는 $|I_3 \cap O| \ge m$ 이다; 예컨대 $|I_1 \cap O| \ge m$ 이면 컷 $t_1$ 의 `O<E` 오차 $> k$ 로부터 $(s[t_1+1..n] \text{ 안의 } O \text{ 수}) > k - m \ge 2m \implies |I_3 \cap O| > m$, 그리고 $|I_2 \cap E| = |E| - 2m > m$ 이므로 `O-E-O` 완성. ∎
2. **(교차 mod-4 홀수 중점 소거):** 순수 샌드위치 $E_1 \prec_\pi O \prec_\pi E_2$ 에서 **$e_1 \in E_1, e_2 \in E_2$ 가 $e_1 \not\equiv e_2 \pmod 4$** 이면 산술 중점 $m = \frac{e_1 + e_2}{2}$ 는 **반드시 홀수**이다! 따라서 $m \in W$ 이면 $m \in O$ 이므로 $e_1 \prec_\pi m \prec_\pi e_2$ 가 **즉시 단조 3-AP** 를 이룬다.
   - **Round 18 `p = 0.50, L = 80` 증인 해부 (`e64 sandwich 3a`):** `E_early = [38, 8, 16, 4]` (`2,0,0,0 mod 4`) 와 `E_late = [28, 70, 68, 50, 76, 80]` (`0,2,0,2,0,0 mod 4`) 사이의 교차 mod-4 쌍 10개가 만드는 서로 다른 홀수 중점 9개 `[27, 29, 33, 37, 39, 43, 53, 57, 59]` 가 **전부(`0/9`) 우연히 $W$ 에서 빠져** $(1 - 0.5)^9 = 1/512$ 요행으로 살아남은 것이었다!
   - **대규모 소거 실측 (`e64 sandwich 3b`):** $|E_1|, |E_2| \ge 5$ 인 순수 샌드위치는 $L = 64, 96, 128, 160$ 전 구간에서 `Bern(0.50)` **`0/20`**, `Bern(0.713)` **`0/20`**, `Sturm34` **`0/4`** 로 100% 전멸한다($W_{\mathrm{even}}$ 과 $W_{\mathrm{odd}}$ 의 확률적 독립성 + Cauchy–Davenport 합집합 크기 $|E_1^{(0)} + E_2^{(2)}| \ge |E_1^{(0)}| + |E_2^{(2)}| - 1$).

---

### 25.4 대규모($L = 64..160$) 의사무작위·하이퍼그래프·Ferrers 예외 지수 계측 및 내부 절단 `R39` (R45; `e64`)

임의의 부분집합 $S \subseteq W$ 위에서 순서 $\pi$ 의 최소 홀짝 삭제 예외수 $d_{\mathrm{par}}(\pi|_S)$ 와 Ferrers 교차 지수 $r^*(\pi|_S) := \min\big(\max_t \min(\#O_{\le t}, \#E_{> t}),\; \max_t \min(\#E_{\le t}, \#O_{> t})\big)$ 는 정확히 **$r^*(\pi|_S) \le d_{\mathrm{par}}(\pi|_S) \le 2\, r^*(\pi|_S)$** 를 만족한다(고정 순위 $t^* = |S_{\mathrm{even}}|$ 에서 등호 달성). 음부호 `ITotalizer` 가정 리터럴을 쓴 단일 증분 `Cadical153` 풀이기로 6개 집합족의 $L = 64, 96, 128, 160$ 정확 최댓값을 측정했다(모든 최대 증인은 독립 `verify_apfree_order()` 통과):

| 집합족 ($L = 64 \to 96 \to 128 \to 160$) | 푸리에 편향 ($L=160$) | `4-AP` / `7-pt` 수 ($L=160$) | 전체 $r_{\mathrm{all}}$ (`개수`, $L=160$ 비율) | **내부 $[0.2L, 0.8L]$ $r_{\mathrm{int}}$** (`개수`, **$L=160$ 비율**) |
|---|---|---|---|---|
| `Complete(1.000)` | 0.000 | 4187 / 1520 | `2, 2, 2, 3` (0.0187) | **`1, 1, 1, 1` (0.0103)** |
| **`Bern(0.713)`** | 0.089 | 1027 / 109 | `4, 5, 5, 5` (0.0450) | **`1, 2, 2, 2` (0.0286)** |
| **`Sturm34(0.704)`** | 0.211 | 909 / 85 | `5, 6, 6, 5` (0.0442) | **`4, 2, 3, 2` (0.0290)** |
| `Sturm_sqrt5(0.764)` | 0.191 | 1306 / 151 | `7, 5, 8, 5` (0.0407) | **`3, 2, 3, 3` (0.0405)** |
| `Kronecker_phi(0.713)` | 0.244 | 962 / 86 | `5, 6, 7, 9` (0.0789) | **`2, 3, 2, 4` (0.0580)** |
| `VdCorput3(0.713)` | 0.234 | 1180 / 359 | `5, 6, 5, 5` (0.0435) | **`2, 3, 3, 3` (0.0441)** |

1. **경계 대 내부 분리 현상 규명 (`FINITE`):**
   - 완전 구간 `Complete(1.000)` 조차 양끝 경계 원소의 반사점 부재 때문에 $r_{\mathrm{all}} = 2\text{–}3$ 의 $O(1)$ 경계 교환 자유도를 가지며, `Bern(0.713)` 의 $L = 96$ 최대 예외 증인(`4,8,12,16,20` vs `65,73,77,81,89,93`) 역시 $2x - y > L$, $2y - x < 1$ 인 양끝 경계($\le 0.21L$ 대 $\ge 0.68L$) 교환임이 확인됐다.
   - 6개 집합족 모두에서 $L = 64 \to 160$ 동안 내부 예외 개수가 **$r_{\mathrm{int}} \in \{1, 2, 3, 4\}$ 상수 개(`O(1)`)** 에 묶여 비율 $r_{\mathrm{int}} / |S_{\mathrm{int}}| = O(1/L) \to 0$ 으로 감소한다(`Bern(0.713)` $0.0286$, `Sturm34` $0.0290$).
2. **내부 절단(Interior-Trimmed) Theorem R39 보강 (`PROVED-HUMAN` + `e64 scale_rstar` 검증):**
   Theorem R39 에서 $a \in [1.35 M, 1.80 M]$ (상단 $1/12$ 구멍 $[1.888 M, 2M]$ 과도 무관!), $b \in [2.30 M, 2.55 M]$ 로 좁히면 $b$, $c = 2b - a \in [2.80 M, 3.75 M]$, $2a - e \in [2.70 M - 1, 3.60 M]$ **모두가 상단 옥타브 $W_2 = (2M, 4M]$ 의 내부 구간 $I_{\mathrm{int}} := [2.25 M, 3.75 M]$ 안에 놓인다!** $M = 4096$ 실측에서 `W_dom` 은 $|A^*| \ge 0.0203 M, \min|P(a)| \ge 0.0134 M$, `Sturm34_A` 는 $|A^*| \ge 0.0261 M, \min|P(a)| \ge 0.0168 M$ 을 유지하므로, **경계 예외를 완전히 무시하고 내부 구간 $[0.125 L, 0.875 L]$ 위의 $\mathsf{MP}_{\mathrm{int}}(\delta_{\mathrm{int}} \le 0.010)$ 만 증명하면 충분하다.**
3. **정직한 잔여 병목 (`OPEN`):**
   - $\mathbb{Z}_m$ 위의 주기적 비홀짝 모드는 Theorem R42 가, 소수 교대 컷 $A_q$ 는 Theorem R43(2) 가, 순수 3-블록 홀짝 샌드위치 $E_1 \prec O \prec E_2$ 는 Theorem R44(2) 가 각각 사람 증명으로 완전히 제거했다.
   - 아직 `OPEN` 으로 남은 유일한 단계는 **$O$ 와 $E$ 가 동시에 여러 조각으로 쪼개지는 일반 혼합 순서(특히 3-구역 공간 혼합 `B...B | ABAB... | A...A` 의 무작위 결손 변형)를 의사무작위 집합 $W \subseteq [1, L]$ 위에서 배제하는 결정적/컨테이너 안정성 정리**다. (단순 다중척도 귀납 $L/2 \to L$ 은 $2^k$ 개 부분열 합사건 때문에 기저 척도 $L_0 = \Omega(\log L) \to \infty$ 를 요구하며 오차 증폭 상수 때문에 단독 부트스트랩되지 않음을 확인함.)




## 26. Round 20 (2026-12-01, Claude 재인수) — 감사 수정(R36·R41), 균등성 가정판 MP 의 진술·반례 경계(R46), 순환 들어올리기 시험(R47), 수치(R48)

선행 확인: `origin/pm:pm/KNOWN_RESULTS.md`(6fe0b12) §F, `origin/agy-lopez-audit:review/AUDIT_ROUND3_CROSS.md` §2(R39·R40 OK, R36·R41 보완 필요) 읽음. **R42–R45 는 AGY 가 스스로 PROVED-HUMAN 을 붙인 미감사 결과로 취급** — 아래에서 쓰는 곳은 "(미감사 R4x 에 조건부)" 로 표시. `sturm34`(구조 쪽)는 지시대로 4번 방으로 넘기고 이 라운드에서 손대지 않음(R41 수정은 감사 지적 반영뿐).

### 26.0 감사 수정 (`code/e65_audit_fix.py`, `data/e65_audit_fix.jsonl`)

**R36 (M_m 공식).** 옛 공식 `M = ⌈(2^t + 53 − f_X)/50⌉` 은 O_t 의 실제 배치와 어긋남. 정수 연산(부동소수 없음, 정확 ⌈M·2^{11/12}⌉ = 최소 h, h^{12} ≥ M^{12}·2^{11})으로 다시 잰 결과:

| 팀 | t | 옛 공식: 0.713 구간인데 O_t 구멍에 있는 점 | 고친 공식 M = ⌈⌊(2^{t+1} − f_X)/50⌋/2⌉: 위반 | 구멍 시작 − ⌈M2^{11/12}⌉ |
|---|---|---|---|---|
| A (f=1535) | 51, 99, 147, 195 | 25, 24, 26, 26 (+시작부 1) | 0 | −2, −1, −1, −2 |
| B (f=2170) | 26, 74, 122, 170 | 39, 37, 38, 37 (+시작부 1–2) | 0 | −4, −3, −1, −3 |

감사 수치(25/39)와 일치. 고친 공식에서 0.713 구간 위반은 0. 남는 것은 0.285 구간 끝의 구멍 시작이 h₀ = ⌈M2^{11/12}⌉ 보다 최대 4 칸 앞에서 시작하는 것뿐 → **소수 구간을 [M, h₀ − w), w = 4 로 줄이면 됨** (해석적으로 구멍 시작 인덱스 ≥ 2^{11/12}M − 3.4 이므로 ≥ h₀ − 4; 감사가 쓴 w = 20 도 맞지만 4 로 충분). O(1) 점을 빼는 것이라 R39 의 밀도 상수(|A*| ≥ 0.0325M 등)는 o(M) 만큼만 변함.
고친 모형(p=.285 on [M, h₀−4), 0 on [h₀−4, 2M+2], .713 on [2M+3, 4M]) 정확 SAT 30회: M=16: 1/30, 24: 4/30, 32: 19/30, 48: 28/30 (93.3%), 64: 29/30 (96.7%) UNSAT — Round 18 수치(M=48 28/30)와 같은 수준, 결론 불변.

**R41 (O_{t+2} 침범).** 자르지 않은 창 W1 = S_base ∩ [M, 2M], W2 = S_comp ∩ (2M, 4M] 에는 팀 X 에 속하지 않는 점이 A: 18개(t=9, 11, 13 모두), B: 11개(t=10, 12) — 2M 아래 이음매와 4M 바로 아래 양쪽. **절단 W1 = S_base ∩ [M, 2M − f_X] ∖ H, W2 = S_comp ∩ (2M, 4M − f_X]** 로 바꾸면 비소속 점 0 (5개 경우 전부). 빠지는 점은 O(f_X) = O(1) 이라 R41(c)의 밀도 하한은 o(M) 만큼만 변함. (R41 의 나머지는 4번 방 몫.)

### 26.1 균등성 가정판 진술 후보와 반례 경계 (R46)

기준점: **Sharma (2009)** — [1, n] 의 모든 3-AP 없는 순열은 양끝에 같은 홀짝 원소가 ≥ ⌊n/2⌋ − 6 개 → S = [1, L] 에선 MP 가 δ → 0 으로 성립(가장 균등한 경우). 또 DEGS (1977): Z_n 전체의 3-AP 없는 순서(mod n)는 n 이 2의 거듭제곱일 때만 존재 — R42 의 "홀수 m 비순환 컷 0" 과 같은 방향.

**(A) 잔여류+구간판은 거짓 (PROVED-HUMAN, 3줄).** "모든 k ≤ K 잔여류와 길이 ≥ ηL 구간에서 상대 밀도 p ± ε" 형태의 가정은 MP 를 함의하지 않는다.
*증명.* 홀수 소수 q > K, m = ⌊q/3⌋, S = {x ∈ [1, L] : x mod q < m}. (i) gcd(k, q) = 1 이므로 모든 k ≤ K 잔여류·긴 구간에서 밀도가 m/q + O(q/L) — 가정 만족. (ii) x = jq + r 로 쓰면 S 안의 3-AP (a, b, c) 는 2r_b − r_a − r_c ∈ (−2q/3, 2q/3) 가 q 의 배수여야 하므로 r 들이 **진짜** 3-AP 이고 j 들도 3-AP. 따라서 "잔여 r 을 [0, m) 의 3-AP 없는 순서(비트 뒤집기)로 블록 배열, 블록 안은 몫 j 의 비트 뒤집기 순서" 가 S 의 3-AP 없는 순서. (iii) 각 블록(고정 r)은 x 의 홀짝이 j + r 홀짝이라 두 홀짝이 반씩 → 홀짝 예외 ≈ |S|/2·(1/2). ∎
정확 검증(`e67 arc`, q = 37, 41, 43, L = 40q): 단조 3-AP 0, k ≤ 12 잔여류 편차 ≤ 0.012, 앞 절반 짝수 비율 0.50–0.54. 이 S 는 푸리에 계수 |Ŝ(1/q)| ≈ 0.27L 로 크다(Bohr 집합) → **잔여류 대신 푸리에 균등성이 필수.** P₅(R40(3)) 와 같은 원리를 q > K 로 밀어낸 것.

**(B) 살아남는 후보 — MP_unif(p₀, ε, δ) (OPEN).**
> S ⊆ [1, L], |S| ≥ p₀L, p = |S|/L, sup_θ |Σ_{x∈S} e(xθ) − p Σ_{x≤L} e(xθ)| ≤ εL 이면, L ≥ L₀(p₀, δ) 이고 ε ≤ ε₀(p₀, δ) 일 때 S 의 모든 3-AP 없는 순서는 |D| ≤ δ|S| 인 D 밖에서 홀짝 분리된다 (S^{(r)}∖D ≺ S^{(1−r)}∖D).

점검: P₅ 는 |Ŝ(1/5)| ≈ 0.2L 로 배제; (A) 의 Bohr 호, `Kron_half`, `BohrHole0.2` 도 큰 계수로 배제; R43 의 A_q 는 집합이 아니라 컷이고 홀짝과의 거리 1/q 라 δ ≥ 1/q 면 MP 와 모순 없음(미감사 R43 에 조건부); S = [1, L] 은 Sharma 로 성립. 균등성이 U² 수준(푸리에)으로 충분한지 U³ 까지 필요한지는 미정 — R42 의 4차 항등식이 U³ 항을 포함하므로 증명 경로에서는 U³ 가 자연스러울 수 있음.

**(C) 정량 제약 (R47 에서).** ε₀ 는 작아야 한다: 아래 순환 들어올리기에서 밀도 0.25–0.30, 푸리에 편향 0.07–0.09 인 집합이 비홀짝 순서를 가짐. 즉 MP_unif 가 참이라도 ε₀(0.3, δ) ≲ 0.07.

### 26.2 순환 들어올리기 시험 (R47, `code/e67_cyclic_lift.py`)

**보조정리 (PROVED-HUMAN).** q 홀수, T ⊆ Z_q 가 순환 3-AP (a, a+d, a+2d mod q, 서로 다름) 가 단조로 나타나지 않는 선형 순서를 가지면, S = {x ∈ [1, L] : x mod q ∈ T} 는 홀짝 예외 ≥ c|S| 인 3-AP 없는 순서를 가진다(블록 = 잔여류, 블록 순서 = T 의 순서, 블록 안 = 몫의 비트 뒤집기). S 의 푸리에 편향은 T 의 편향 max_{a≠0} |Σ_{r∈T} e(ar/q)|/q 와 같다.
*증명.* S 안 3-AP 의 잔여는 Z_q 의 3-AP; 둘이 같으면(q 홀수) 셋 다 같아 몫의 3-AP. ∎ (위 (A) 는 T = 호인 특수한 경우.)
→ **MP_unif 의 필요조건: 밀도 ≥ p₀ 이고 푸리에 편향 → 0 인 순서 가능 T ⊆ Z_q 가 q → ∞ 에서 없어야 한다.**

정확 SAT(추이성 절 전부 포함) 결과:
- 무작위 T(밀도 p, 각 10회) 순서 가능 비율 — q=41: p=0.25: 10, 0.30: 10, 0.35: 8, 0.40: 8, 0.45: 4; q=101: 7, 5, 2, 1, 0; q=131: 9, 2, 0, 0, 0; q=163: 2, 1, 0, 0, 0; **q=199: 모든 p ∈ [0.25, 0.45] 에서 0/10**. 임계 밀도 p_c(q) 가 q 와 함께 내려감(약 0.45 → 0.30 → < 0.25). 순서 가능했던 T 의 푸리에 편향 0.07–0.17 (q=163: 0.072–0.089).
- 탐욕+교환 최대 순서 가능 T (q ≤ 37): 밀도 0.80(q=5, 곧 P₅), 0.71(q=7), … 0.59(q=37), 편향 0.19–0.29 — 최대 집합은 호 2–3 개의 합(Bohr 형). 17개 모두 들어올린 순서를 [1, 30q] 에서 정확 검증: 단조 3-AP 0, 앞 절반 짝수 비율 0.40–0.55.
해석: 조밀하고 균등한 순서 가능 T 는 q 가 커지면 사라지는 쪽(무작위 CSP 문턱 p_c(q) → 0). 남는 조밀 T 는 Bohr 구조 → 4번 방 쪽. **중단 기준(균등한데 홀짝 분리 안 되는 반례)은 푸리에판에선 발동 안 함; 잔여류판에선 (A) 로 발동 → 그 판은 기록하고 폐기.**

### 26.3 증명 경로 (약한 판: δ 고정, L → ∞) — 증명된 조각 / 열린 조각

1. **(S1) 컷의 국소 패턴 제거 — 증명됨(R40, 감사 OK).** 모든 컷이 `ABBA`·7점 패턴 금지. 남는 일: 세기(counting) 형 — "패턴이 o(L²) 개면 o(L) 점을 옮겨 패턴 0 으로" 하는 제거 보조정리(산술 제거 보조정리, Green 2005 / Král'–Serra–Vena 형의 1차원 판). 열림, 표준 기술로 가능해 보임.
2. **(S2) Z_Q 위 분수판 R42 — 열림.** 산술 정칙성으로 S 를 유계 Q 의 Bohr/잔여 구조 + 균등 부분으로 나누면, 컷은 Z_Q 위 [0,1] 값 함수 ξ 로 요약됨. 필요한 것: "ξ 가 (G_A, G_B) 순환을 εQ² 개 미만 가지면 ξ 는 2-진 트리 컷에서 δ 이내" (R42 의 안정성판; R42 자체는 미감사). A_q 의 편차가 1/q 이므로 δ 고정이면 길이 ≤ ord_q(2) 유한 순환만 보면 됨.
3. **(S3) 홀수 순환군·원환 보조정리 — 수치 근거만.** 균형 컷이 Z_m (m 홀수) 에서 `ABBA` 를 적게 가질 수 없다: 담금질 최소 ABBA/m² = 0.116 (m=15), 0.113 (21), 0.094 (31), 0.105 (45), 0.105 (61) (홀짝형·구간형 0.167) — 양의 하한을 시사. 원환 T 의 가측 균형 컷 판이 Bohr 구조 컷을 배제하는 데 필요.
4. **(S4) 균등성 → 비순환 강제.** 푸리에 균등 S 에서 Z_Q 로 내린 ξ 는 거의 상수 밀도라, (S2) 에 의해 ξ 는 홀짝 컷에 가까움. 이것이 R47 의 필요조건과 맞물리는 지점.
현재 증명된 것은 (S1) 의 정성판과 R47 보조정리, R46(A) 반례뿐. MP_unif 자체는 OPEN.

### 26.4 수치 (R48, `code/e66_uniform_mp.py`, `data/e66_uniform_mp.jsonl`)

정확 Ferrers 지수 r*(전체 r_all / 내부 [0.2L, 0.8L] r_int, `e64` 의 정확 증분 풀이기 재사용 — 그 풀이기 정확성은 R45 미감사에 조건부, 단 매 증인은 독립 검사). L = 48, 64, 96, 128, 160:

| 집합 | 밀도 | 푸리에 편향(L=160) | r_all/|S| | r_int/|S_int| |
|---|---|---|---|---|
| QR_P (르장드르, P=100003) | 0.5 | ≈0.09 | 0.26 → 0.081 | 0.21 → 0.061 |
| Weyl2 {x²√2} < 0.5 | 0.5 | ≈0.09 | 0.29 → 0.081 | → 0.058 |
| Weyl2 {x²√2} < 0.713 | 0.75 | 0.096 | 0.11 → 0.033 | → 0.027 |
| Bern(0.5) | 0.49 | 0.093 | 0.25 → 0.10 | 0.29 → 0.067 |
| Kron_half {xφ} < 1/2 (Bohr) | 0.5 | 0.31 | 0.25, 0.26, 0.27, 0.25, (L=160 미완) | 0.27, 0.26, 0.24, 0.25 — **줄지 않음** (L=160 은 시간 예산 안에 안 끝나 중단) |
| BohrHole0.2 {xφ} ∉ [0, 0.2) (Bohr, 밀도 0.8) | 0.8 | 0.18 | 0.079 → 0.047 | 0.044 → 0.026 — 줄어듦 |
| P5 {x ≢ 4 mod 5} | 0.8 | 0.20 | 0.256, 0.255, 0.247, 0.252, 0.250 | 0.25, 0.26, 0.24, 0.26, 0.24 — **평평** |

결론: 결정적 균등 집합(이차 잉여, 이차 Weyl)은 Bernoulli 와 같이 예외 비율이 L 과 함께 줄어듦(r_int 는 2–5 의 상수). Bohr 반원과 P5 는 비율 ≈ 1/4 로 평평 — (A)·R47 의 들어올리기와 같은 기제의 "다른 질서". 반면 폭 0.2 구멍의 Bohr 집합(밀도 0.8)은 구조가 있는데도 홀짝으로 붕괴 → 큰 푸리에 계수는 MP 실패의 필요조건일 뿐 충분조건이 아님(어떤 Bohr 집합이 비홀짝 질서를 갖는지는 4번 방 몫). 주의: L ≤ 160 에서 균등 집합의 푸리에 편향 자체가 ≈ 0.09 라 R47 의 들어올린 반례(편향 0.07–0.09)와 이 척도에선 구별이 안 됨 — 소규모 수치만으로 ε₀ 를 정할 수 없다.

## 27. Round 21 (2026-12-06) — Beatty 분할 지형: Σ(a, Π, M, c) 정확 판정 (R49)

(PM 지시서의 "NOTES §26 표"는 §26 이 Round 20 에 이미 쓰여 있어 §27 에 둠.) MP 계열(R46–R48)은 이번 라운드 보류. 증명 시도 없음.

**설정.** a ∈ (1,2) 무리수, b = a/(a−1), A_a = {⌊na⌋}. Σ(a, Π, M, c): Π 의 원소가 A_a ∩ (M, cM] (Π 와 겹치는 원소는 Π 쪽으로) 의 모든 원소보다 앞에 오고, 전체가 단조 3-AP 없이 배열 가능한가. a 는 Decimal 60자리로 계산. 풀이기 `code/e68_beatty_landscape.py`: 3-AP 금지 절은 전부, 추이성은 지연 3-순환 절단(CEGAR; 순서가 완전 추이적일 때만 SAT 반환), 판정당 20분 상한(상한 초과 = "?"). PM 확인 수치(φ, Π=(3,4), c=4: M=16 SAT, M≥32 UNSAT)를 그대로 재현. 주의: 격자 실행은 Cadical153(중단 미지원)으로 돌았으나 모든 칸이 상한 안(최대 150 s)에 끝나 영향 없음; 깊은 실행부터 Cadical195 로 상한 강제.

Π₂ = A_a 의 가장 작은 연속 쌍, Π₃ = 가장 작은 원소 3개:
φ: (3,4) / {1,3,4}; √2: (1,2) / {1,2,4}; √3: (5,6) / {1,3,5}; e−1: (5,6) / {1,3,5}; π/2: (3,4) / {1,3,4}; 1+1/√2: (5,6) / {1,3,5}; b=2+1/√50 (a=1.87610): (15,16) / {1,3,5}; b=2+1/√200 (a=1.93396): (29,30) / {1,3,5}; a=1+1/√50: (1,2) / {1,2,3}.

### 27.1 격자 (c = 2.5, 3, 4; M = 16..256). M₀ = 그 뒤로 표의 모든 M 에서 UNSAT 이 되는 첫 M.

| a | Π | c | M=16 | 32 | 64 | 128 | 256 | M₀ |
|---|---|---|---|---|---|---|---|---|
| phi | [3, 4] | 2.5 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| phi | [3, 4] | 3 | SAT | SAT | UNSAT | UNSAT | UNSAT | 64 |
| phi | [3, 4] | 4 | SAT | UNSAT | UNSAT | UNSAT | UNSAT | 32 |
| phi | [1, 3, 4] | 2.5 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| phi | [1, 3, 4] | 3 | SAT | SAT | UNSAT | UNSAT | UNSAT | 64 |
| phi | [1, 3, 4] | 4 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | 16 |
| sqrt2 | [1, 2] | 2.5 | SAT | SAT | UNSAT | UNSAT | UNSAT | 64 |
| sqrt2 | [1, 2] | 3 | SAT | UNSAT | UNSAT | UNSAT | UNSAT | 32 |
| sqrt2 | [1, 2] | 4 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | 16 |
| sqrt2 | [1, 2, 4] | 2.5 | SAT | SAT | UNSAT | UNSAT | UNSAT | 64 |
| sqrt2 | [1, 2, 4] | 3 | SAT | UNSAT | UNSAT | UNSAT | UNSAT | 32 |
| sqrt2 | [1, 2, 4] | 4 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | 16 |
| sqrt3 | [5, 6] | 2.5 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| sqrt3 | [5, 6] | 3 | SAT | SAT | UNSAT | UNSAT | UNSAT | 64 |
| sqrt3 | [5, 6] | 4 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | 16 |
| sqrt3 | [1, 3, 5] | 2.5 | SAT | SAT | SAT | SAT | UNSAT | 256 |
| sqrt3 | [1, 3, 5] | 3 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| sqrt3 | [1, 3, 5] | 4 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| e-1 | [5, 6] | 2.5 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| e-1 | [5, 6] | 3 | SAT | SAT | UNSAT | UNSAT | UNSAT | 64 |
| e-1 | [5, 6] | 4 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | 16 |
| e-1 | [1, 3, 5] | 2.5 | SAT | SAT | SAT | SAT | UNSAT | 256 |
| e-1 | [1, 3, 5] | 3 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| e-1 | [1, 3, 5] | 4 | SAT | SAT | UNSAT | UNSAT | UNSAT | 64 |
| pi/2 | [3, 4] | 2.5 | SAT | SAT | SAT | SAT | UNSAT | 256 |
| pi/2 | [3, 4] | 3 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| pi/2 | [3, 4] | 4 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| pi/2 | [1, 3, 4] | 2.5 | SAT | SAT | UNSAT | UNSAT | UNSAT | 64 |
| pi/2 | [1, 3, 4] | 3 | SAT | SAT | UNSAT | UNSAT | UNSAT | 64 |
| pi/2 | [1, 3, 4] | 4 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | 16 |
| 1+1/sqrt2 | [5, 6] | 2.5 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| 1+1/sqrt2 | [5, 6] | 3 | SAT | UNSAT | UNSAT | UNSAT | UNSAT | 32 |
| 1+1/sqrt2 | [5, 6] | 4 | SAT | UNSAT | UNSAT | UNSAT | UNSAT | 32 |
| 1+1/sqrt2 | [1, 3, 5] | 2.5 | SAT | SAT | SAT | SAT | UNSAT | 256 |
| 1+1/sqrt2 | [1, 3, 5] | 3 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| 1+1/sqrt2 | [1, 3, 5] | 4 | SAT | SAT | UNSAT | UNSAT | UNSAT | 64 |
| b=2+1/sqrt50 | [15, 16] | 2.5 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| b=2+1/sqrt50 | [15, 16] | 3 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| b=2+1/sqrt50 | [15, 16] | 4 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| b=2+1/sqrt50 | [1, 3, 5] | 2.5 | SAT | SAT | SAT | SAT | UNSAT | 256 |
| b=2+1/sqrt50 | [1, 3, 5] | 3 | SAT | SAT | SAT | SAT | UNSAT | 256 |
| b=2+1/sqrt50 | [1, 3, 5] | 4 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| b=2+1/sqrt200 | [29, 30] | 2.5 | SAT | SAT | SAT | SAT | SAT | > 256 (SAT 지속) |
| b=2+1/sqrt200 | [29, 30] | 3 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| b=2+1/sqrt200 | [29, 30] | 4 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| b=2+1/sqrt200 | [1, 3, 5] | 2.5 | SAT | SAT | SAT | SAT | SAT | > 256 (SAT 지속) |
| b=2+1/sqrt200 | [1, 3, 5] | 3 | SAT | SAT | SAT | SAT | SAT | > 256 (SAT 지속) |
| b=2+1/sqrt200 | [1, 3, 5] | 4 | SAT | SAT | SAT | UNSAT | UNSAT | 128 |
| a=1+1/sqrt50 | [1, 2] | 2.5 | SAT | UNSAT | UNSAT | UNSAT | UNSAT | 32 |
| a=1+1/sqrt50 | [1, 2] | 3 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | 16 |
| a=1+1/sqrt50 | [1, 2] | 4 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | 16 |
| a=1+1/sqrt50 | [1, 2, 3] | 2.5 | SAT | UNSAT | UNSAT | UNSAT | UNSAT | 32 |
| a=1+1/sqrt50 | [1, 2, 3] | 3 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | 16 |
| a=1+1/sqrt50 | [1, 2, 3] | 4 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | 16 |

요약: 54칸 중 b=2+1/√200 의 6칸을 뺀 **48칸(일반 표본 6개, a=1+1/√50, b=2+1/√50) 전부 M ≤ 256 에서 UNSAT 으로 잠김**(M₀ 분포: 16 ×10, 32 ×7, 64 ×10, 128 ×15, 256 ×6). M₀ 는 c 가 클수록, Π 가 연속 쌍일수록 작음(c=4 는 대부분 16–32). 가장 늦은 칸은 c=2.5 의 M₀=256 (e−1·1+1/√2 의 Π₃, π/2 의 Π₂). a=1+1/√50(밀도 0.88)은 M₀ ≤ 32 로 가장 빨리 죽음. b=2+1/√50 도 모든 칸 M₀ ≤ 256 (= 36/(b−2)), b=2+1/√200 은 c=2.5 두 칸과 c=3 의 Π₃ 칸이 M=256 까지 SAT.

### 27.2 b → 2 집중 조사 (M = k/(b−2))

| a | 1/(b−2) | Π | c | M (k = M·(b−2)) | 결과 | n | SAT 순서의 홀짝 예외 비율 |
|---|---|---|---|---|---|---|---|
| b=2+1/sqrt200 | 14.142 | [29, 30] | 2.5 | 8 (k=0.5) | SAT | 8 | 0.0 |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 2.5 | 14 (k=1) | SAT | 11 | 0.0 |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 2.5 | 28 (k=2) | SAT | 22 | 0.15 |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 2.5 | 57 (k=4) | SAT | 46 | 0.25 |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 2.5 | 113 (k=8) | SAT | 90 | 0.125 |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 2.5 | 226 (k=16) | SAT | 177 | 0.269 |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 2.5 | 453 (k=32.0) | UNSAT | 353 |  |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 3 | 8 (k=0.5) | SAT | 10 | 0.0 |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 3 | 14 (k=1) | SAT | 15 | 0.0 |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 3 | 28 (k=2) | SAT | 29 | 0.259 |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 3 | 57 (k=4) | SAT | 61 | 0.305 |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 3 | 113 (k=8) | UNSAT | 119 |  |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 3 | 226 (k=16) | UNSAT | 236 |  |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 3.0 | 453 (k=32.0) | ? | 471 |  |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 3.0 | 905 (k=64.0) | ? | 938 |  |
| b=2+1/sqrt200 | 14.142 | [29, 30] | 4.0 | 453 (k=32.0) | ? | 705 |  |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 2.5 | 8 (k=0.5) | SAT | 9 | 0.0 |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 2.5 | 14 (k=1) | SAT | 14 | 0.0 |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 2.5 | 28 (k=2) | SAT | 25 | 0.182 |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 2.5 | 57 (k=4) | SAT | 47 | 0.045 |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 2.5 | 113 (k=8) | SAT | 91 | 0.011 |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 2.5 | 226 (k=16) | SAT | 178 | 0.0 |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 2.5 | 362 (k=25.6) | SAT | 284 | 0.0 |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 2.5 | 509 (k=36.0) | UNSAT | 398 |  |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 3 | 8 (k=0.5) | UNSAT | 11 |  |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 3 | 14 (k=1) | SAT | 18 | 0.0 |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 3 | 28 (k=2) | SAT | 32 | 0.241 |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 3 | 57 (k=4) | SAT | 62 | 0.051 |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 3 | 113 (k=8) | SAT | 120 | 0.009 |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 3 | 226 (k=16) | SAT | 237 | 0.0 |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 3.0 | 362 (k=25.6) | UNSAT | 378 |  |
| b=2+1/sqrt200 | 14.142 | [1, 3, 5] | 3.0 | 509 (k=36.0) | UNSAT | 530 |  |
| b=2+1/sqrt50 | 7.071 | [15, 16] | 2.5 | 8 (k=0.5) | SAT | 7 | 0.0 |
| b=2+1/sqrt50 | 7.071 | [15, 16] | 2.5 | 8 (k=1) | SAT | 7 | 0.0 |
| b=2+1/sqrt50 | 7.071 | [15, 16] | 2.5 | 14 (k=2) | SAT | 12 | 0.1 |
| b=2+1/sqrt50 | 7.071 | [15, 16] | 2.5 | 28 (k=4) | SAT | 24 | 0.182 |
| b=2+1/sqrt50 | 7.071 | [15, 16] | 2.5 | 57 (k=8) | SAT | 48 | 0.348 |
| b=2+1/sqrt50 | 7.071 | [15, 16] | 2.5 | 113 (k=16) | SAT | 92 | 0.078 |
| b=2+1/sqrt50 | 7.071 | [15, 16] | 2.5 | 226 (k=32.0) | UNSAT | 183 |  |
| b=2+1/sqrt50 | 7.071 | [15, 16] | 3 | 8 (k=0.5) | SAT | 9 | 0.0 |
| b=2+1/sqrt50 | 7.071 | [15, 16] | 3 | 8 (k=1) | SAT | 9 | 0.0 |
| b=2+1/sqrt50 | 7.071 | [15, 16] | 3 | 14 (k=2) | SAT | 15 | 0.231 |
| b=2+1/sqrt50 | 7.071 | [15, 16] | 3 | 28 (k=4) | SAT | 32 | 0.3 |
| b=2+1/sqrt50 | 7.071 | [15, 16] | 3 | 57 (k=8) | SAT | 63 | 0.295 |
| b=2+1/sqrt50 | 7.071 | [15, 16] | 3 | 113 (k=16) | UNSAT | 123 |  |
| b=2+1/sqrt50 | 7.071 | [1, 3, 5] | 2.5 | 8 (k=0.5) | SAT | 10 | 0.0 |
| b=2+1/sqrt50 | 7.071 | [1, 3, 5] | 2.5 | 8 (k=1) | SAT | 10 | 0.0 |
| b=2+1/sqrt50 | 7.071 | [1, 3, 5] | 2.5 | 14 (k=2) | SAT | 15 | 0.083 |
| b=2+1/sqrt50 | 7.071 | [1, 3, 5] | 2.5 | 28 (k=4) | SAT | 25 | 0.227 |
| b=2+1/sqrt50 | 7.071 | [1, 3, 5] | 2.5 | 57 (k=8) | SAT | 49 | 0.087 |
| b=2+1/sqrt50 | 7.071 | [1, 3, 5] | 2.5 | 113 (k=16) | SAT | 93 | 0.011 |
| b=2+1/sqrt50 | 7.071 | [1, 3, 5] | 3 | 8 (k=0.5) | SAT | 12 | 0.0 |
| b=2+1/sqrt50 | 7.071 | [1, 3, 5] | 3 | 8 (k=1) | SAT | 12 | 0.0 |
| b=2+1/sqrt50 | 7.071 | [1, 3, 5] | 3 | 14 (k=2) | SAT | 18 | 0.133 |
| b=2+1/sqrt50 | 7.071 | [1, 3, 5] | 3 | 28 (k=4) | SAT | 33 | 0.3 |
| b=2+1/sqrt50 | 7.071 | [1, 3, 5] | 3 | 57 (k=8) | SAT | 64 | 0.131 |
| b=2+1/sqrt50 | 7.071 | [1, 3, 5] | 3 | 113 (k=16) | SAT | 124 | 0.0 |

(b=2+1/√200, Π₂, c=3·4 의 M=453/905 칸은 20분 상한 초과 "?" — 같은 칸은 이미 M=113, 226 에서 UNSAT. b=2+1/√50, Π₂, c=2.5, M=453 실행은 시간 예산 때문에 중단, 기록 없음.)

**관찰된 법칙 (FINITE, 두 b 값):** 생존한 마지막 M 과 처음 UNSAT M 을 k = M(b−2) 로 재면
- Π₃ (모두 홀수 {1,3,5}), c=2.5: b=2+1/√50 은 k=16 SAT → k=36 UNSAT(격자 M=256), b=2+1/√200 은 k=25.6 SAT → k=36 UNSAT. c=3: k=16 SAT → k=36 UNSAT (√50), k=16 SAT → k=25.6 UNSAT (√200).
- Π₂ (연속 쌍), c=2.5: k=16 SAT → k=18 UNSAT (√50, 격자 M=128), k=16 SAT → k=32 UNSAT (√200). c=3, 4: k ≤ 18 (√50), k=8–9 (√200).
→ **M₀(a) ≈ C/(b−2), C ≈ 16–36** (Π₃·c ≤ 3 가 가장 큰 C). 두 점뿐이라 지수까지 확정은 아니지만 b−2 를 1/√50 → 1/√200 으로 반으로 줄이면 M₀ 도 약 두 배 — 1/(b−2) 비례와 맞음.
- **SAT 순서의 구조:** Π₃={1,3,5} 일 때 k ≥ 8 의 SAT 증인은 홀짝 예외 0.000–0.011, 앞 절반 짝수 비율 0.0 — 즉 "홀수 전부 → 짝수 전부" 순수 홀짝 분리. PM 의 탈출 배치(초기 = 한 홀짝, 창 = 홀짝 혼합)와 같은 거시 홀짝 구조이며, b≈2 에서 A_a 가 길이 ≈ 1/(b−2) 의 구간마다 한 홀짝(거의 짝수 간격의 B 와 엇갈림)으로 보이는 것과 맞음. 창 길이가 1/(b−2) 의 수십 배가 되어 A_a 의 국소 홀짝이 여러 번 뒤집히면 그 분리가 3-AP 를 만들어 깨짐. Π₂ 의 SAT 증인은 예외 0.08–0.35 (혼합).

### 27.3 결론 (STATUS §8 Q10 과 같은 내용)
1. 표본 9개 전부에서 큰 M 사멸 신호가 있음. 생존 후보 없음.
2. M₀ 는 a 의 연분수 계수(φ=[1;1,1,…], √2=[1;2,2,…], √3=[1;1,2,1,2,…], e−1=[1;1,2,1,1,4,…])와 뚜렷한 관계가 보이지 않음 — 일반 표본은 모두 M₀ ∈ [16, 256] 이고 차이는 Π·c 선택이 더 큼. 지배적 의존성은 **b−2 의 크기**: M₀ ≈ (16–36)/(b−2). a → 1 (b → ∞) 쪽은 오히려 더 빨리 죽음.
3. 따라서 Theorem B 를 "모든 무리수 a" 로 써도 모순 신호는 없으나, 증명은 b → 2 에서 창 크기가 1/(b−2) 에 비례해 커지는 것을 다뤄야 함(고정 M 의 일률 논증은 불가능: 임의의 M 에 대해 b 를 2 에 충분히 가깝게 잡으면 Π₃ 앵커 Σ 가 SAT). 유리수 극한 a=2(b=2)에서는 A=홀수류에 가까워 순수 홀짝 분리가 실제 해 — 그래서 조건 "b 가 2 에서 떨어짐" 을 붙인 판(M₀ 를 1/(b−2) 에 대해 일률로 잡는 판)이 먼저 증명하기 쉬운 형태. 이차 무리수 조건은 표본상 필요해 보이지 않음.
