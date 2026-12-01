# Lemma drafts — sparsified alternating regime (room 4, 2026-11-29 evening)

Status tags: [PROVED] = hand proof, self-checked only; [CHECKED] = randomized check (`lemma_lb.py`, `lemma_check.py`);
[OPEN] = not proved.

## Setting
Octaves B_k = (2^k, 2^{k+1}] (scaled), team T sparse (minority, gaps ≥ g) in octaves of one parity and dense
in the other; the other team S is the minority (gaps ≥ g) in T's dense octaves (alternating ownership, both
minorities gap ≥ g, g ≥ 3). Fix a sparse octave B_i = (N, 2N]. Enumeration ≺ of T has no monotone 3-AP.
For y ∈ T ∩ B_i write δ_y = (y − N)/N ∈ (0, 1].

Bridge = AP (z, y, w), w = 2y − z, all in T, with y ∈ B_i and w ∈ B_{i+1} (the map y ↦ 2y − z crosses one octave up).
- H-bridge: z ∈ B_{i−1} (dense).  Long bridge: z ≤ N/2 (two or more octaves down).

## Lemma BFZ (bridge-free zone) [PROVED]
If w = 2y − z ∈ B_{i+1} then z < 2(y − N) = 2δ_y N. Hence a point y with δ_y ≤ 1/4 (the bottom quarter
(N, 5N/4]) has no H-bridge, and all its bridges have reflectors z < N/2, i.e. in octaves ≤ i − 2.
Proof: 2y − z > 2N ⇔ z < 2y − 2N. ∎

## Lemma GP(g) (upper part) [PROVED]
Y = T ∩ B_i ∩ [5N/4 + 2, 2N]. For y ∈ Y with I_y = (N/2, min(N, 2y − 2N − 1)] the H-bridge neighbours
number ≥ |I_y| − 2⌈|I_y|/g⌉. For g ≥ 4 Hall's condition holds on all of Y, so the H-bridge graph has a matching
saturating Y (ν = |Y|). (g = 3: ν ≥ min(|Y|, N/6 − O(1)), the original Lemma GP.)

## Lemma LB (long bridges for hidden points) [PROVED for g ≥ 6; CHECKED g ≥ 4]
H = T ∩ (N, 5N/4] (hidden points), G_long = bipartite graph H × {z ∈ T : z ≤ N/2} with an edge when
2y − z ∈ T ∩ B_{i+1}. Assume alternation of ownership holds on all octaves below B_i down to size M0.
Then  **ν(G_long) ≥ |H| − 4 − 2M0/g  for g ≥ 6**, and ν ≥ |H|/2 − 4 − 2M0/g for g = 5.

Proof. For y ∈ H put X = 2(y − N) − 1, so admissible reflectors are z ∈ T ∩ [1, X] (Lemma BFZ) and X ≤ N/2.
(1) Dense length. Among the octaves meeting (X/4, X], one full octave (P, 2P] with X/4 < P ≤ X/2 lies
inside. If it is T-dense, dense length ≥ P ≥ X/4. If it is T-sparse, both neighbours are T-dense and their
parts inside (X/4, X] have total length (P − X/4) + (X − 2P) = 3X/4 − P ≥ X/4. So (X/4, X] contains ≥ X/4
of T-dense length in at most two intervals.
(2) Reflectors. In T-dense octaves S has gaps ≥ g, so S takes at most ⌈ℓ/g⌉ of an interval of length ℓ:
#(T ∩ (X/4, X]) ≥ (X/4)(1 − 1/g) − 2.
(3) Blocking. The images w = 2y − z for z ∈ (X/4, X] form an interval of length 3X/4 inside the bottom of
B_{i+1} (T-dense, S gap ≥ g): at most 3X/(4g) + 1 of them are in S, and z ↦ w is injective.
(4) Degree. deg(y) ≥ (X/4)(1 − 4/g) − 3.
(5) Hall. Order H as y_1 < y_2 < …; gaps ≥ g give y_k − N ≥ 1 + g(k − 1), X_k ≥ 2g(k − 1) + 1,
deg(y_k) ≥ (k − 1)(g − 4)/2 − 3. For any S ⊆ H with largest index k, |N(S)| ≥ deg(y_k) ≥ |S| − 4 when g ≥ 6
(and ≥ |S|/2 − 4 when g = 5). By the deficiency form of Hall, ν ≥ |H| − 4 (resp. |H|/2 − 4).
Octaves below size M0 (where alternation may fail) remove at most the hidden points with y − N < 2M0,
i.e. ≤ 2M0/g + 1 of them. ∎
Check: `lemma_lb.py` (random + every-g-th adversarial patterns, N up to 8192, octaves down to the bottom):
min(ν − |H|) = −1 for g = 4, 5, 6, 8 (better than the proved −4); with the octaves truncated below N/64
the deficiency grows linearly in N — i.e. **the matched reflectors for the lowest hidden points are tiny
absolute numbers** (z < 2(y − N)).

## Lemma VC-long (what a long bridge costs) [PROVED]
For a long bridge (z, y, w): non-monotonicity forces w ≺ y (y displaced at seam i) or y ≺ z. In the second
case either y precedes some x ∈ T ∩ B_{i−1} (y advanced at seam i − 1) or every x ∈ T ∩ B_{i−1} precedes y,
hence precedes z: z is **procrastinated** past the whole dense block T ∩ B_{i−1} (z displaced; by Kasel P4
this costs ≥ |T ∩ B_{i−1}| inversions — presence scale).
So {y : y has a role (displaced at i or advanced at i−1)} ∪ {procrastinated z} is a vertex cover of G_long.

## Proposition ALT-SPARSE-PAY (draft) [PROVED modulo the lemmas above]
Alternating ownership, both minorities gap ≥ g ≥ 6, alternation down to size M0. For every sparse
window B_i of T:
  #(points of T ∩ B_i with a role) + #(procrastinated reflectors for window i) ≥ |T ∩ B_i| − O(1 + M0/g),
where upper-part points are covered through H-bridges (GP(g): roles of y or displaced u ∈ T ∩ B_{i−1}) and
hidden points through long bridges (LB + VC-long). In words: **hiding in the bottom quarter does not reduce
the payment; it only changes the currency** from H-bridge payments to either roles of the hidden points
or procrastination of deep (small) reflectors.

## ω-refinement [PROVED]
In an ω-enumeration a fixed z has finitely many predecessors, so for all large i every element of
T ∩ B_{i−1} comes after z: z cannot be procrastinated for window i. The lowest hidden points (y − N < R/2)
have only reflectors z < R. Hence for every R there is i0(R) such that in every sparse window i ≥ i0(R)
every hidden point with y − N < R/2 that lies on a long bridge must pay by its own role (the minority may
of course leave that strip empty; then the statement is vacuous there). So procrastination cannot cover
the lowest strip of hidden points, whose width R/2 can be taken to grow along the windows; the argument
gives no linear rate.

## What remains open [OPEN]
The draft does NOT close the regime. The only escape it leaves is **presence-scale procrastination of
reflectors at linearly many values per window** (all but the lowest hidden points can be covered by
reflectors z ∈ (R, N/2] placed after the whole dense block T ∩ B_{i−1}). This is exactly Kasel's
placement dichotomy (L-STEP/L-DESC: "reflectors procrastinated past an exponentially larger value") and the
GAP-AFFORD′ supply question in another currency: closing needs a statement that presence-scale
procrastinations cannot be sustained at Θ(|T ∩ B_i|) per window forever. Neither the finite models of this
room nor the lemmas above provide it.

---

# Addendum (2026-11-29 20:20~): the procrastination escape is closed in ω

## Lemma EP (early pair) [PROVED]
Let ≺ be an ω-enumeration of T with no monotone 3-AP. Pick z0 < z0' in T with 1 ≤ z0' − z0 < g (T's dense
octaves contain consecutive values, so such a pair exists for g ≥ 3; NOT for g = 2: the other team's minority could be all even numbers [corrected 2026-11-30 after room 2 review]). Let q = max(pos z0, pos z0').
For every sparse octave B_i = (N, 2N] of T and every y ∈ T ∩ B_i with pos(y) > q and y > N + z0'/2:
both w = 2y − z0 and w' = 2y − z0' lie in B_{i+1} = (2N, 4N] (T-dense; the other team S has gaps ≥ g there),
w − w' = z0' − z0 < g so not both are in S, and for the one in T, L-STEP (reflector early) gives w ≺ y.
Hence **y is displaced at seam i, by a doubling bridge with a fixed tiny reflector.**
Only finitely many values have pos ≤ q, so for all sufficiently large sparse windows every minority value
of T except the ≤ z0'/(2·3) + 1 lowest ones is displaced at its upper seam.  ∎
(This is L-STEP/lem:orbit's mechanism with a two-element early reflector set; it is exactly the
DOUBLING-BRIDGE x → 2x − z with z ∈ {z0, z0'} fixed.)

## Consequence for ALT-SPARSE-PAY
The finite-window analysis allowed hidden points to be covered by procrastinated reflectors. In ω this
is impossible for all large windows: the tiny reflectors z0, z0' cannot be procrastinated (fixed finite
positions) and every hidden point (indeed every minority point beyond y − N > z0'/2) has a bridge with one
of them. **Upper bound: the number of procrastination-covered minority points per window is eventually 0.**
So the escape "Θ(minority) procrastinated reflectors per window" does not exist; what is forced instead is
**Whole-Minority Donation (WMD) at every large window, for both teams** (each team is the minority of every
other octave). Holes (ALT-ORBIT) do not change this: every minority value that exists is forced; holes
only shrink the minority.

## Where the contradiction must come from now
With WMD forced and single use (L-DOUBLE-DUTY as prohibition), every minority value of B_i is displaced at
seam i, hence NOT advanced at seam i−1: every T-value of the dense octave B_{i−1} precedes every minority
value of B_i ("all-disp" regime of part 5 — previously one of several cases, now forced).
Finite test (`wmd_forced.py`: free payer, both teams, gap 3, floor 1/4, single use both teams, plus the
existential WMD — a relaxation of EP, so UNSAT is meaningful):

| M, L | split | WMD forced + single use | controls |
|---|---|---|---|
| 8, 4 | none | SAT | — |
| 8, 4 | mod 4 only | **UNSAT** (110.7 s) | WMD + no single use: SAT; single use, no WMD: SAT |
| 8, 4 | mod 3 only | SAT | |
| 8, 4 | mod 3+4 / 4+8 / 3+4+8 | **UNSAT** (12 / 284 / 42 s) | 3+4+8 without single use: SAT |
| 12, 4 | none | SAT (67 s) | |
| 12, 4 | mod 4 only | **UNSAT** (2499 s) | WMD, no single use: SAT (0.9 s); single use, no WMD: SAT |
| 12, 4 | 3+4+8 | timeout 3000 s | WMD, no single use: SAT |

**The mod-3 (Q-ODD, conditional) split is not needed: the 2-adic split mod 4 alone suffices at M=8.**

Minimal AP certificate (M=8, mod 4, colouring from the WMD witness without single use; `apmus_wmd.py`):
6 APs, team B only:
  (15,18,21), (18,21,24), (11,21,31), (24,31,38), (10,24,38), (11,38,65)
with 10, 11, 15 ∈ B∩B0 (dense), 18, 21, 24, 31 ∈ B∩B1 (minority), 38 ∈ B∩B2, 65 ∈ B∩B3. Reading:
WMD + single use ⇒ 10, 11, 15 precede 18, 21, 24, 31. Then (15,18,21): 21 ≺ 18; (18,21,24): 21 ≺ 24;
(11,21,31): 31 ≺ 21; so 31 ≺ 24 and (24,31,38): 31 ≺ 38; (10,24,38): 38 ≺ 24, so 38 is advanced at seam 1;
11 ≺ 31 ≺ 38 and (11,38,65): 65 ≺ 38, so 38 is displaced at seam 2 — double duty at 38. ∎
Pattern: dense anchors of B0 reflect the minority of B1 onto itself (B1-internal APs) and onto B2, and an
anchor reflects that B2 value onto the next minority octave B3.

## Additive form of the remaining obstruction [heuristic, not proved]
In the all-disp regime every w = 2y − u (y ∈ T∩B_i minority, u ∈ T∩B_{i−1}, w ∈ T∩B_{i+1}) is advanced at
seam i; by EP such w is displaced at seam i+1 as soon as 2w − z0 or 2w − z0' ∈ T∩B_{i+2}. Single use
therefore requires the next minority Y_{i+2} to avoid  4y − 2u − z  (z ∈ {z0, z0'}) except where u ∉ T or
2y − u ∉ T. For fixed y > 3N/2 these values fill a length-N window of B_{i+2} in both parities, and only
≈ N/g of them are excused by the other team's holes. Converting this into a contradiction needs a lower
bound on |Y_{i+2} ∩ [4y − 2N, 4y − N)| above ≈ N/g; gap ≥ 3 plus floor 1/4 does not give it for g = 3
(both sides ≈ N/3), so this route is open. The finite certificates close it instead through B1-internal APs.

## Lemma P5 (eight-point cycle) [PROVED]
All-disp hypothesis for team T at window i: every T-value u that is used below precedes every minority value
y of T ∩ B_i that is used below (forced by EP + single use when u ∈ T ∩ B_{i−1}).
Let y1 < y1 + d and y2 be minority values of T in B_i with y2 < y1 + 2d, and let
  u3 = y1 − d,  u2 = 2y2 − y1 − 2d,  u1 = y2 − 2d   (in T ∩ B_{i−1}),
  w1 = y1 + 2d,  w2 = 2y1 + 4d − y2                (in T, any block).
Then there is no valid order. Proof: u3 ≺ y1 and AP (u3, y1, y1+d) give y1+d ≺ y1; AP (y1, y1+d, w1) then
gives y1+d ≺ w1; u2 ≺ y2 and AP (u2, y2, w1) give w1 ≺ y2; u1 ≺ y1+d and AP (u1, y1+d, w2) give w2 ≺ y1+d;
AP (y2, w1, w2) with w1 ≺ y2 forces w1 ≺ w2. So y1+d ≺ w1 ≺ w2 ≺ y1+d, a cycle. ∎
Machine instance (M = 12, mod-4 split): y1 = 30, d = 10, y2 = 33; u = 20, 16, 13; w = 50, 67 —
the complete 5-AP certificate. (The M = 8 certificate is a different 6-AP pattern of the same kind.)

**Why the split matters.** If the minority Y of B_i lies in one residue class c mod m, every point of a P5
configuration is ≡ c (mod m) (d ≡ 0, y2 ≡ y1), so a colouring whose other team fills class c in the dense
octaves avoids all P5 configurations — the lattice escape. HSPLIT (every class mod 4 bichromatic) forbids
exactly this. Finite data agree: WMD + single use is SAT without split and UNSAT with mod 4 at M = 8 and 12.

## Assembled skeleton [PROVED parts + one OPEN existence lemma]
ω-enumeration, alternating ownership, minorities gap ≥ 3:
1. Lemma EP: in every large sparse window, every minority value is displaced (doubling bridge with the fixed
   early pair z0, z0').
2. Single use (L-DOUBLE-DUTY read as prohibition) ⇒ no minority value is also advanced ⇒ all-disp.
   (Read as Kasel's price version instead: otherwise some minority value is double-duty, costing a
   presence-scale price ≥ |O_m ∩ T| + 1 at that window.)
3. Lemma P5 (or the 6-AP M = 8 pattern): any P5 configuration in T at that window gives a cycle.
4. **OPEN — existence lemma:** HSPLIT (mod 4) + gap ≥ 3 + the density axioms force a P5 (or other short
   cycle) configuration in every large window. Naive union bounds fail for gap 3 (four dense points, each
   blocked with density up to 1/3); finite evidence: every mod-4-split colouring at M = 8 and M = 12
   (four blocks) contains a short cycle certificate.
If 4 holds, the conclusion would be: **in every large sparse window of either team, some minority value is
double-duty, i.e. a presence-scale price is paid at every window** — the procrastination escape is closed
and the alternating sparsified regime is reduced to the presence-scale-price-every-window statement
(T-TEL′ branch (a) at every window), which is what GAP-AFFORD′'s supply side must then refute.

---

# Addendum 2 (2026-11-29 22:10~): the existence lemma

## Status in one line
The existence lemma in the form "P5 (or the M=8 six-AP pattern P6) is always present" is **false**; every
colouring we tested still dies under forced WMD + single use, but through a growing variety of short
certificates — no finite pattern basis is visible. The existence lemma remains **OPEN**.

## Lemma Q4 (four-AP double duty) [PROVED] — read off the M = 32 certificate
Blocks B0 = (N/2, N] (T dense), B1 = (N, 2N] (T minority), B2 = (2N, 4N] (T dense), B3 (T minority).
Premises: all-disp at B1 (every T-value of B0 precedes every minority value of B1); single use at B2.
Let y1 < y2 and y3 be minority values of B1, d = y2 − y1, and suppose
  u1 = y1 − d ∈ T∩B0,  w = y2 + d ∈ T∩B2,  u2 = 2y3 − w ∈ T∩B0,  and some u3 ∈ T∩B0 with v = 2w − u3 ∈ T∩B3.
Then w is double-duty. Proof: u1 ≺ y1 and (u1, y1, y2) give y2 ≺ y1; (y1, y2, w) then gives y2 ≺ w;
u2 ≺ y3 and (u2, y3, w) give w ≺ y3 (w advanced at seam 1); u3 ≺ y2 ≺ w and (u3, w, v) give v ≺ w
(w displaced at seam 2). ∎   Instance (M = 32): y1 = 86, y2 = 123, y3 = 103, u = 49, 46, 59, w = 160, v = 261.
Q4 has four free parameters (y1, y2, y3, u3); its only block-crossing requirement besides the dense octaves is
that the minority of B3 meets the window 2w − (T∩B0) of length N/2 — a long hole of the B3 minority there
blocks it, which is why holes matter for single patterns.

## What the machine shows (`p5avoid.py`, `ordchk.py`, `patlib.py`, `holes.py`)
1. **P5/P6 can be avoided.** Colouring-only SAT (ABAB, gap 3, floor 1/4, cap 1/2, mod-4 split, and also with
   mod 3+4) forbidding every P5 and P6 instance (both teams, shifted windows): SAT at M = 8, 12, 16, 24, 32.
   The avoiding minorities are lattice-like (difference 3 or 5 progressions).
2. **The avoiders still die.** Exact order oracle (forced WMD + single use) on those colourings: UNSAT with
   minimal certificates of 16, 14, 7, 5, 4 APs at M = 8, 12, 16, 24, 32 (shorter at larger M; the M = 32 one is Q4).
3. **No small pattern basis.** Scale-free pattern CEGAR (certificates generalised to their exact affine
   solution space, kept only if UNSAT in isolation under monotone premises): at M = 8 it produced >1700
   rigid patterns (18–54 APs) without converging; at M = 24 and 32, 11–12 patterns in ~40 min with
   certificate sizes growing from 5–7 to 30–50 as the small ones are excluded.
4. **Holes do not create escapes (sampled).** 96 sampled colourings with a forced hole of length |B|/4 or
   |B|/2 in the minority of B1, B2 or B3 (bottom / middle / top), M = 16 and 32: all UNSAT under forced WMD +
   single use, certificates of 4–61 APs. No escape found. Sampling, not exhaustive.
5. **Control completing the M = 12 table:** single use ON, mod 4, WMD not forced: SAT (122.8 s, double duty 0).
   So at M = 12 the collision needs exactly the conjunction (forced WMD, single use, mod-4 split).

## What a proof would have to look like
Single-pattern existence fails because a colouring can align its minorities with the other team's
minorities (lattice-like progressions) to dodge any one affine family, and a long hole can switch off any
pattern that needs points in the holed interval. The certificates that survive these dodges are long and
varied. A proof therefore needs a structural argument over all role-consistent orders — e.g. an
inductive "descent along the minority" (all-disp forces each minority value y to sit after the dense block;
WMD forces 2y − z0 ahead of y; iterate inside B1 using the internal APs that HSPLIT guarantees) — rather
than exhibiting one bounded configuration. This is not done here.

# Addendum 3 (2026-11-29, PM round 2): Theorem C colourings, the seam comb L5, and what single use buys

## Lemma L5 (seam comb) [PROVED]
Let B_{i−1} = (N/2, N], B_i = (N, 2N], T minority in B_i. All-disp hypothesis at seam i−1 for two minority
values y < y' of T∩B_i: every value of T∩B_{i−1} precedes y and y'. Suppose d = y' − y and
  a = y − 5d,  a + 2d,  a + 3d,  a + 4d = y − d  all lie in T∩B_{i−1}  (so a > N/2 and y − d ≤ N).
Then there is no 3-AP-free order. Proof (5 APs): (a+3d, a+4d, y): both ends ≺ y ⇒ a+4d ≺ a+3d.
(a+2d, a+4d, y'): ⇒ a+4d ≺ a+2d. (a, a+3d, y'): ⇒ a+3d ≺ a. (a+2d, a+3d, a+4d) with a+4d ≺ a+3d ⇒ a+2d ≺ a+3d.
Now a+4d ≺ a+2d ≺ a+3d ≺ a puts a+2d between a+4d and a: the AP (a, a+2d, a+4d) is monotone. ∎
(6 points, 5 APs; the machine found it verbatim at M = 32, phase 0.8: a = 34, d = 7, y = 69, y' = 76.)

## Theorem TC-L5 (deterministic Theorem C colourings force a double duty at every minority seam) [PROVED]
[External dependency, stated explicitly after room 2 review: the price conclusion Inv_T(2^{t−1}) ≥ |O_t∩T|+1
is Kasel's Lemma L-DOUBLE-DUTY (notes/79 §1), used as a black box; this room did not re-prove it. Several double
duties in one octave still give only |O_t∩T|+1 by that lemma. The double-duty conclusion itself is self-contained.]
Colouring: room 3's deterministic base (minority of O_t = residues {t, t+3} mod 7, owner A ⟺ t odd) with
holes of log-width ε_t ≤ 1/10 at arbitrary phases (each hole = one arc of λ = log2 x mod 1; removed minority
values go to the majority). Let ≺ be a 3-AP-free ω-order of a team T. Then there is t1 such that for every
t ≥ t1 with T the minority owner of O_t = (N, 2N], some value of T∩O_t is DOUBLE-DUTY in the sense of Kasel
L-DOUBLE-DUTY (high member of an inverted pair at β_{t−1} and low member of one at β_t). Hence (notes/79 §1)
    Inv_T(2^{t−1}) = x_{t−1}(T) + x_t(T) ≥ |O_t ∩ T| + 1   for all such t.
Proof.
(1) Arithmetic (t ≥ 10). Values ≡ y (mod 7) with y a minority residue (t or t+3) are never in the other team's
    minority of O_{t−1} (residues t−1, t+2; differences 1, 2, 3, 4 mod 7 are nonzero), so every x ≡ y (mod 7) in
    O_{t−1} belongs to T (holes only add values to T there). Choose y, d with d ≡ 0 (mod 7):
    Case A — the hole of O_t misses λ ∈ [0, 0.05): y = a minority value in (N, N+7], d = 7, y' = y + 7;
      both have λ < 0.05 once N > 397, and a = y − 35 > N/2.
    Case B — the hole meets [0, 0.05): it lies inside λ ∈ (−0.1, 0.15), so λ ∈ [0.15, 0.9) is hole-free.
      Let y be the smallest minority value with λ(y) ≥ 0.15, y = N(1+h), h ≤ 2^0.15 − 1 + 7/N ≈ 0.1096 + 7/N.
      Pick d ≡ 0 (mod 7) with hN ≤ d < (0.5+h)N/5; the window has length (0.1 − 0.8h)N ≥ 0.012345N − 5.6 > 7 for [corrected 2026-11-30 after room 2 review; was "0.0123N − 6", false at N = 1024]
      N ≥ 1024. Then y − d ≤ N, a = y − 5d > N/2, and λ(y + d) ≤ log2(1.232) < 0.31, hole-free.
    In both cases y, y' = y + d are minority values of T in O_t and a, a+2d, a+3d, a+4d ∈ T∩O_{t−1}.
(2) Displacement (Lemma EP). T's dense octaves contain consecutive values; fix z0 < z0' in T with z0' − z0 ≤ 2 < 3
    = the other team's minority gap in O_{t+1}. For t large, pos(y), pos(y') > q and y > N + z0'/2, so EP gives
    w ∈ T∩O_{t+1} with w ≺ y, and likewise for y': y and y' are low members of inverted pairs at β_t.
(3) If neither y nor y' were double-duty, neither would be the high member of an inverted pair at β_{t−1}, i.e.
    all of T∩O_{t−1} precedes y and y' — the all-disp hypothesis of L5 — contradiction. So y or y' is
    double-duty, and L-DOUBLE-DUTY gives the bound. ∎
Explicit size of the "short cycle": 5 APs on 6 points inside (N/2, 1.25N], plus 2 EP bridge APs
(z0 or z0', y, 2y − z0^(′)) and (·, y', ·) — at most 7 APs on 10 points, independent of t; valid for
t ≥ max(10, t_EP), where t_EP is the first octave above all values enumerated before z0, z0'.
Machine check (`tc_l5.py`): eps ∈ {1/10, 1/20, 1/40}, 20 phases, t = 7..17 (660 cases): the configuration exists
in all cases with t ≥ 9 (two failures at t = 7, 8, below the proof's threshold).

## Explicit form of the existence lemma (general axes) [CONJECTURE, now with an explicit size target]
For colourings satisfying the room-4 axes (alternating, gap ≥ 3, block density in [1/4, 1/2], mod-4 split) the
target is: for every large minority seam t there is a contradiction certificate under (EP displacement + no
double duty at seam t) using at most S APs on at most 2S points inside (N/2, 4N], with S a constant
(TC-L5 gives S = 7 for the Theorem C family; the machine certificates have 4..61 APs on the general axes (R15, R16)
and 5..32 APs on the Theorem C colourings at eps = 1/10, M ≤ 32). No proof for the general axes: L5 used the mod-7 lattice
(a whole residue class of O_{t−1} owned by T), which the general axes do not supply.

## What single use buys, and why it is not free (answer to PM Q2 in lemma form)
* L-DOUBLE-DUTY (Kasel notes/79 §1) is a PRICE: a double duty at u ∈ O_m costs Inv_T(2^{m−1}) ≥ |O_m∩T| + 1.
  "Single use" (no double duty) is therefore equivalent, for the purposes of the ledger, to a SUB-PRESENCE
  payment hypothesis Inv_T(2^{m−1}) ≤ |O_m∩T| at that anchor.
* Measured (`tc_mindd.py`): in the Theorem C colourings (eps = 1/10), EVERY 3-AP-free order of the 4-block
  window has at least 12 / 10 (M = 8, phases 0 / 0.5) and 50 / 46 (M = 16) double-duty values among the 48 / 96
  middle values — with no WMD premise at all. Double duty is ubiquitous, not exceptional.
* So TC-L5 and the 4-block UNSATs are presence-scale DEMAND floors. By NG4 (notes/62 §4) they cannot by
  themselves contradict GAP-AFFORD′: the pair can pay at presence scale (the C0 witness pays 528 of ~640
  possible pairs). A contradiction needs a SUPPLY upper bound — e.g. Inv_T(2^{m−1}) ≤ |O_m∩T| at infinitely many
  minority anchors of one team — which is a form of GAP-AFFORD′ itself.

# Addendum 4 (2026-11-30, PM round 3): is the "supply link" just GAP-AFFORD′ again?

## Kasel's statement, verbatim
* notes/50-assembly.md §2d: "a NO needs the matching supply cap: **no valid pair of teams can fund one displaced
  value per octave forever in donation currency (single-use colored values)**."
* notes/50-assembly.md ledger row: "for every valid Case-2 pair, the donation supply (single-use colored values,
  P3-accounted) cannot fund the T-TEL″ mint system (≥ 1 displaced value per 2 octaves) forever".
* notes/79-afford-tournament.md header: "for every valid Case-2 pair, the donation supply (single-use colored
  values, P3-accounted) cannot fund the T-TEL″ forced mint system (≥ 1 displaced value per two octaves, disjoint,
  forever)."
* notes/62-afford.md §5 (origin): "[GAP-AFFORD′] — an upper bound on the OVERPAYMENT capacity of Θ(M)-dense teams in
  the donation currency" (rest of the box: obligations pushed up the chain; not closable by budget rectangles, NG4).
* Its role (notes/50 §5): hypothesis (iv) of the assembly theorem; with the demand theorem T-TEL″ (proved mod
  GAP-N6a) it yields NO. Notes/50 §2d also records "inversion-currency closure impossible (X-INTERLEAVE pays every
  boundary legally)".

## Logic
Let V = the set of valid Case-2 pairs, D = T-TEL″ (every p ∈ V carries the forced mint system).
* GAP-AFFORD′ says: no p ∈ V can fund its mint system. With D, GAP-AFFORD′ ⟹ V = ∅; and V = ∅ ⟹ GAP-AFFORD′
  vacuously. So, modulo D, GAP-AFFORD′ ≡ (V = ∅): it is the whole NO answer, not a lemma on the way to it.
* Supply link S: every p ∈ V has a team T paying Inv_T(2^{m−1}) ≤ |O_m∩T| at infinitely many of T's minority
  anchors m.
  - GAP-AFFORD′ ⟹ S (mod D: V = ∅, S vacuous).
  - S ⟹ GAP-AFFORD′ is known only together with a double-duty forcing theorem X ("every p ∈ V has a double duty at
    every large minority anchor of each team"): S + X + L-DOUBLE-DUTY ⟹ V = ∅. For the residue axes X is R17
    (open); for the Theorem C family F, X is Theorem TC-L5 (proved).
* Hence:
  - On F: S_F ≡ (V_F = ∅) ≡ GAP-AFFORD′ restricted to F (mod D). Equivalent — circular as a route.
  - In general: S is formally no stronger than GAP-AFFORD′ and implies it only with R17; what S lacks is exactly
    the double-duty forcing on the general axes. As a proof target it is the same species (an inversion-currency
    payment cap), the species notes/50 §2d calls impossible to close by inversion counting (X-INTERLEAVE).
  - Neither implication can be shown strict while the answer is unknown: if NO is true, all these statements are
    true. "Weaker" here means "follows from GAP-AFFORD′, converse needs R17".
* Decision: drop the general S. New target = GAP-AFFORD′_F: no Theorem C colouring (det34 base, ε_t ≤ 1/10) is a
  valid pair, i.e. room 3's R19. By TC-L5 every valid order of F would pay ≥ |O_t∩T| + 1 at every large minority
  anchor, so what must be shown is that F cannot sustain those payments — or, failing that, find structure showing
  it can (YES evidence).

# Addendum 5 (2026-11-30, PM round 4): the mod-4 lattice corner through the chart lemma / Lopez Theorem I

## 0. What is already on record (checked before working — the core of this addendum is NOT new)
* Kasel notes/50 + notes/82: Lemma Q + Theorem ALT-DEAD [PROVED] killed the whole blockwise mod-4 lattice corner
  ("constant, alternating, ANY run law, T-SHARP-procrastinating") and all on-class punctured variants ("ANY puncture
  count"); GAP-AFFORD″-ALT was RETIRED and renamed GAP-AFFORD‴-SPLIT. Off-class bounded dust was left to GAP-N3-GROW
  and odd moduli to the Q-ODD gates.
* Project main (chart_lemma.md, 2026-11-28, from Kasel's C3 core theorem): Lemma 1 (chart lemma), Theorem 2 (Case 1
  without N3-GROW) and Corollary 3 (all moduli q, any residue r, any fixed number C of exceptions: a permutable T
  contains the class section {u ∈ B(m) : u ≡ r (mod q)} up to C exceptions for only finitely many m). Corollary 3
  removes both remaining gates (N3-GROW for bounded dust, Q-ODD for odd q).
* Room 3: R29 (W₀(N, T) with T ≥ 2N+8 is exactly Lopez et al. Theorem I, Lean) and R30 (the chart form with an
  arbitrary anchor pair a, a+d). Note: room 3's d6ff8fe records that W₀*(N, 2N+7) is FALSE (SAT for N = 7, 15, 23 and
  N ≡ 1 mod 8 except 65); the usable window is 2N+8. Our w_anchor data agree (N = 57, T = 2N+7: SAT).

## 1. Lemma OCT (one octave of a class suffices; far anchor) [PROVED from R29/R30 — two-line consequence]
Let d ≥ 1, c a residue, and a, a+d ∈ X fixed with a ≡ c (mod d). Write the class-c elements of O_t = (2^t, 2^{t+1}]
as 2^t + s, …, 2^{t+1} − s' (1 ≤ s ≤ d, 0 ≤ s' < d for t large). If a ≥ 2s + s' + 6d and X contains that whole
class section for infinitely many t, X is not permutable.
Proof: chart i = (x − a)/d. The section is i ∈ [M, M'] with M = (2^t + s − a)/d, M' = (2^{t+1} − s' − a)/d =
2M + (a − 2s − s')/d ≥ 2M + 6, so {a + d i : M ≤ i ≤ 2M+6} ⊆ X for infinitely many M; R30 (= Lopez Corollary I in
the chart) forbids this. ∎
* The anchor need not lie in any prescribed initial segment: in an ω-order every fixed pair has finitely many
  predecessors. It must only be FIXED and of size ≥ 2s + s' + 6d (≈ 9d), e.g. two consecutive class elements of
  any earlier octave in which X owns the class.
* Exact check (`w_anchor.py`, d = 4, t = 8, class a mod 4, anchors a, a+4 first): a = 1..28 SAT, a = 29..44 UNSAT —
  the switch is exactly at T − 2N = 8 (a = 29 = 2·1 + 3 + 24 for class 1).

## 2. Classification of blockwise mod-4 lattice sequences (minority team m_t, minority class set C_t) [PROVED]
Blockwise lattice = in every block O_t (t ≥ t0) every residue class mod 4 is monochromatic.
Theorem LAT4. Every blockwise mod-4 lattice colouring is invalid; both teams fail to be permutable whenever both
own a section infinitely often (which is automatic unless one team is eventually empty in whole blocks).
Proof: in each block each team owning anything owns at least one full class section; pigeonhole gives a fixed
class c owned by X in infinitely many blocks; anchors: two consecutive class-c elements of X in one such block with
a ≥ 9·4 (exists once 2^t ≥ 64); Lemma OCT. (Or main Corollary 3 with q = 4, C = 0.) ∎
Consequences for the sequence patterns:
| pattern | X's class runs | verdict |
|---|---|---|
| constant ownership, any C_t | majority owns ≥ 1 class every block; minority owns C_t every block | both dead (L-NOTAIL already kills the infinite-run case) |
| alternating owner, C_t ≠ C_{t+1} infinitely often | some runs span two octaves | both dead (already a ratio-4 run) |
| **alternating owner, same class c every block (PM's expected survivor)** | every run is exactly one octave | **both dead by Lemma OCT** (anchor a ≥ 29 inside an earlier X-octave of the class); the expectation "only up to 2N+4" assumed anchors at the bottom of the chart (a ≈ 0) |
| procrastinating / any run law | — | dead (Kasel ALT-DEAD; here by Lemma OCT, independent of B1/PIN/DIAG-DENSE) |
Anchor availability: for the ω statement any fixed pair works (§1). In a FINITE test with Π = X ∩ [1, 64] first, the
needed anchors may be missing (e.g. alternating-shift lattice, A, class 0 at h = 10: no class-0 pair of A in [33, 64],
the window is SAT) — a limitation of the finite instrument, not of the theorem.

## 3. Punctured near-lattices [PROVED where stated]
* Up to C exceptions per section (any fixed C, on-class or off-class): dead (main Corollary 3; equivalently Lemma OCT
  applied to a subclass mod 4·2^k avoiding the exceptions). This removes Kasel's GAP-N3-GROW caveat for bounded dust.
* Unbounded punctures that leave the OTHER team's sections clean: if only minority sections are punctured
  (minority values handed to the majority — Theorem C type on mod 4), the majority owns full class sections in every
  majority block ⇒ dead (both teams, since ownership alternates). Same if only majority sections are punctured.
* Survival requires that, for every modulus d, every team's class runs are eventually shorter than the Lemma OCT
  window (ratio ≈ 2 − a/u) — i.e. every class section of BOTH teams is split, at bounded log spacing, in every block.
  For gap-≥3 minorities this forces the minority to meet all four classes mod 4 in a block: the colouring is then
  2-adically split, i.e. no longer a lattice in Kasel's sense; it belongs to item 3 (GAP-AFFORD‴-SPLIT).

## 4. Non-lattice gap-≥3 minorities: not settled here
Instances settled elsewhere: det34 Theorem C colourings (room 3 R28, chart through the mod-7 class, holes not wrapping
λ = 0). Finite evidence only (REPORT §15.3): quarter-cell near-lattices (rotlin / rotlog: minority class (j+t) mod 4
in the j-th quarter of O_t, gap ≥ 3; every class run mod d ≤ 16 starting above 256 has ratio ≤ 1.75 / 1.68 up to
2^13, so Lemma OCT does not apply) still give UNSAT R18-style windows at h = 9, 10, 11
(Π = X ∩ [1,64] first), while ROT4 passes every window; no proof.

# Addendum 6 (2026-11-30, PM round 5): first look at GAP-AFFORD‴-SPLIT with the pure-order instrument

## 1. Axes (Kasel notes/83 §0, verbatim content) and the test family
(a) everywhere-split, floor f(t) = max(2, t−5); (b) window-diffuse: each team ≥ 1/4 of every (a, 2a], a ≥ 32;
(c) minority gaps ≥ 3; (d) every class mod 4 and mod 8 bichromatic in every block t ≥ 6 (ω-law: ASPLIT, all m);
(e) orbit censor (proxy, not a necessary condition).
* rotlin / rotlog (round 4) FAIL (b): deficit −1 to −1.25 just above every 2^t (17 / 20 violations, a ≤ 4096) — their
  round-4 results are outside the front.
* rot8irr (built here): 8 log-cells per octave, grid rotated by frac(t·φ), φ = golden ratio; the minority steps by 4 inside
  a cell and by 3 across a cell boundary (class c → c−1). Checked on [1, 2^13]: (a)–(d) all hold (worst (b) slack +2);
  ASPLIT also holds at m = 3, 5, 6, 7 for t ≥ 7; minority gaps ∈ {3, 4} (gap 3 only at the ~10 cell switches per block,
  so it is a rotating near-lattice, not a {3,4}-Sturmian shape); every class run mod d ≤ 16 starting above 256 has
  ratio ≤ 1.825, so Lemma OCT / Cor. 3 do not reach it. (e) not imposed.

## 2. What kills the UNSAT windows (exact MUS, r5_mus.py) [FINITE, mechanism read off the cores]
Every UNSAT window of rot8irr except one is a MAJORITY team restricted to one residue class r mod q (q = 2^{h−8} or
fixed q = 4, 8). In the chart x ↦ (x − r)/q this is a dyadic block (N, 2N] with holes = the minority cells of that
class (two cells of log-width 1/8 per mod-4 class, i.e. hole measure ≈ 1/4), and the cores use only in-class
reflectors from Π (3–7 of them, e.g. {11, 35, 51, 59} ≡ 3 mod 8 → chart {1, 4, 6, 7}).
* Core sizes grow with the chart length: fixed q = 4, r = 0: 96 APs / 45 points at N = 128 (h = 9) versus 246–351 APs /
  93–111 points at N = 256 (h = 10); the points span the whole block. So these are whole-block certificates of the
  Lopez-Theorem-I kind (room 3 R29: MUS ≈ 2.7 L), not a height-independent pattern. Stop criterion of round-4
  proposal 1 met; the R22 rigidity test is not applicable.
* The one minority window (h = 9, A, seam, mixed classes) has 473 APs on 160 points, 14 reflectors.

## 3. Conjecture W-H — round-6 version (supersedes the round-5 wording) [CONJECTURE, finite landscape below]
### 3.0 Correction to the family
rot8irr's step rule could decrement the class twice at one cell boundary (when x+3 still lay in the old cell); at
t = 14 this produced a 3-cycle of classes and a class section mod 8 with only ONE exception (r6_cor3check.py), i.e. a
configuration inside main Cor. 3's reach if it recurs. All round-5 data (t ≤ 13) have ≥ 14 exceptions per section,
but the ω-family is replaced by **rot8b** (exactly one class decrement per cell boundary): axes (a)–(d) and ASPLIT
m = 3, 5, 6, 7 hold on [1, 2^17] (worst (b) slack +1.25); minority gaps 4 except exactly 8 gaps of 3 per block; the
fewest exceptions in any class section mod 4 or 8 grows like 2^h/70 (14, 29, 59, …, 116824 at h = 9 … 22): Cor. 3
does not reach it.

### 3.1 Chart instance and ThFG form
Reflector pair z < z + 1 (same class, chart values; placed first), window x ∈ (N, T], holes = log-arcs
H_i = {x : α_i ≤ log2(x/N) < α_i + w_i} (taken mod 1, so an arc near 1 also removes the overshoot above 2N).
In a = x − N ∈ [1, L], L = T − N, reflector z gives the fan unit (2a + (N − z)) ≺ a (room 3 R27), so the pair gives
the two offsets r1 = N − z − 1, r2 = N − z: the instance is ThFG(r1, r2; L) minus the a-intervals
[N(2^{α_i} − 1), N(2^{α_i + w_i} − 1)), plus all 3-APs inside the window.

### 3.2 Finite landscape (chart_wh*.py, chart_transfer.py; exact SAT; endpoint-0 bug fixed before these runs)
* Window end (no holes; shift scan, N = 128, pairs (z, z+1), z = 0..12): UNSAT exactly when T ≥ 2N − z + c(N − z)
  with c ∈ {5, 6, 7} observed (Lopez's c(n) ≤ 8): the reflector position z is worth z units of window length. With
  z = 0 the window (N, 2N] is SAT for every R tested (e = 0 row: all SAT); with e = 8 it is UNSAT.
* Reflector count: at N = 256 the 32-phase landscapes of R = {0,1} and R = {0,3,5,6} are IDENTICAL (one hole 1/8, two
  holes 1/8 apart 1/2, one hole 1/4). |R| ≥ 3 helps only at N = 128 for width-1/4 middle holes (finite size).
  Parity matters: R = {0, 2} (even difference) is SAT everywhere; {0, 3} behaves like {0, 1}.
* Hole position decides: at N = 256, e = 8, one hole of width 1/8 is SAT exactly at the 4 phases whose arc meets
  λ ≡ 0 (k/32 = 0, 29, 30, 31); two holes 1/8 apart 1/2 are SAT exactly when one of them meets λ ≡ 0 (k = 0, 13–16,
  29–31); one hole 1/4 likewise (k/16 = 0, 13, 14, 15). The bottom matters down to single values: with the pair (8, 9)
  and T = 2N, removing x = N+1 or N+2 alone gives SAT, removing N+3 … N+20 or a top value keeps UNSAT.
* Not sufficient on its own: random 3-hole configurations (width 1/8, clear of λ ≡ 0) are UNSAT in 21/24 (R = {0,1},
  e = 8); the 3 SAT cases have holes merging into an arc wider than 1/4 (#7, #13) or a hole ending at 0.93 with T = 2N
  (#10). Hence the separation and top-clearance hypotheses below.
* Transfer: the actual rot8irr hole sets, put at chart N = 128, 256, 512 with the pair (8, 9), T = 2N, reproduce the
  colouring's own verdict in 23/24 runs (exception: one 3-hole set SAT at N = 128, UNSAT at 256 and 512).
* Candidate check: 42 random configurations satisfying the hypotheses of 3.3 (pair z ∈ {8, 12, 16}, T = 2N, two holes
  of width 0.06–0.13, gap ≥ 0.36, clearance ≥ 0.03), N = 256 (30) and 512 (12): 42/42 UNSAT.

### 3.3 Candidate statement W-H(z0, z1, δ, w, g) — for room 1's parametric prover
For N ≥ N0 and a reflector pair (z, z+1) with z0 ≤ z ≤ z1, the instance ThFG(N − z − 1, N − z; L = N) (window
x ∈ (N, 2N]) minus at most two a-intervals [N(2^{α_i} − 1), N(2^{α_i + w_i} − 1)) with
  w_i ≤ w,  α_1 ≥ δ,  α_2 ≥ α_1 + w_1 + g,  α_k + w_k ≤ 1 − δ
has no 3-AP-free order with the reflectors first.
Parameters supported by the data: z0 = 8, z1 = 20, δ = 0.03, w = 0.13, g = 0.36, N0 = 256 (one N = 128 failure).
Equivalently in x: the window must contain (N, N·2^{δ}) and (2N·2^{−δ}, 2N] in full; the fan offsets are N − z − 1 and
N − z; the reflector slack z ≥ 8 replaces Lopez's "+8" overshoot.

**Relation to main case2_frontier.md §6 (interval-chain gadget conjecture) — round 7.** Same family (fixed-anchor
interval-union gadgets in a chart), different regime; neither contains the other.
* W-H: ONE octave (N, 2N], small holes (width ≤ 0.13, ≤ 2), and the doubling overlap is O(1): the reflector pair at
  z ≥ 8 sends the bottom of the window onto 2N − z, i.e. the Lopez "+8" boundary is supplied by the slack z. Exact MUS
  (theta_mus.py, case B): 405 APs, only 4 bridges, all inside octave 0 (bottom → top), doubling depth 2.
* §6: three intervals I₁, I₂, I₃ across ≈ 2 octaves with LINEAR overlaps |2I₁ ∩ I₂|, |2I₂ ∩ I₃| ≥ γs and wide holes.
  Exact MUS of main §5's θ pair s ≈ 355 (chart [95,132] ∪ [216,292] ∪ [311,450]): 200 APs, 19 bridges split
  octave 0 → 1 (8) and 1 → 2 (11), doubling depth 3 — the three-level chain main §5 describes.
* So W-H is not a special case of §6 (its overlap 2J₁ ∩ J_top has length ≈ z, not γs), and §6 is not a case of W-H
  (more than one octave, holes ≫ 0.13). KNOWN_RESULTS C′ calls them "the same series", which is right only at the level
  of "fixed-anchor interval gadget".

### 3.4 rot8b at every height, conditional on W-H [PROVED-HUMAN modulo W-H; geometry checked h = 9..24]
Claim: in every block O_h of rot8b, at least two of the four classes r mod 4 have their majority-section holes clear of
λ ≡ 0 by δ = 1/32. Proof: the block is cut into K = 8 or 9 cells (first and last partial, total log length 1); the
minority class of cell j is c0 − j (mod 4) (one decrement per boundary). A class is spoiled only through a cell meeting
[0, δ) or (1 − δ, 1]: cell 0 (and cell 1 if cell 0 is shorter than δ) and cell K−1 (and K−2 if it is shorter than δ).
The two partial cells have lengths summing to 1/8 (K = 9) or are both full (K = 8), so not both are shorter than
δ < 1/16. Classes: K = 9 gives c0, c0 − 8 ≡ c0, and at most one of c0 − 1, c0 − 7 ≡ c0 + 1; K = 8 gives c0 and c0 + 1.
The single gap-3 values sit at cell boundaries and belong to the next cell's class, so they add nothing. Hence ≤ 2
spoiled classes. ∎ (Machine: min #clear classes = 2 for h = 9..24; clear sections have ≤ 2 arcs of width ≤ 0.13,
gaps ≥ 0.371, clearance ≥ 0.034.)
Theorem (conditional). If W-H(8, 20, 0.03, 0.13, 0.36) holds, rot8b is not a valid pair.
Proof: fix a team X; X is the majority of O_h for every h of one parity. By the claim and pigeonhole some class r is
clear for infinitely many of those h. Fix p ≡ r (mod 4) with p, p+4 ∈ X and z = (p − r)/4 ∈ [8, 20] (X owns all but
two or three cells of the class in each of its majority blocks; checked directly: for both teams and all four
classes there are pairs with z ∈ [8, 20], e.g. A r1: z ∈ {17, 18, 19}, B r3: z ∈ {8, 11, 12, 13, 17}). In the chart x ↦ (x − r)/4 the class section
of O_h is (N, 2N] with N ≈ 2^h/4 (up to the boundary values), minus the clear holes; W-H applies for every such h with
N ≥ N0, and since an ω-order has {p, p+4} before all large values, X has no valid order. Both teams. ∎
The golden rotation plays no role: the argument works for any sequence of cell phases. Exact SAT on the actual
windows agrees with "UNSAT iff clear" in 52/52 anchor tests (rot8irr q = 4, h = 9, 10; rot8irr and rot8b q = 8,
h = 11, 12; rot8b q = 4, h = 9–11).

### 3.5 Does W-H reach Lopez's θ class 0 (outside the corner)? — No (round 7) [FINITE]
θ (main scripts/toptarget.py, exact fractions): eight arcs, period L ≈ 1.5186 (log2 units), class 0 = arcs 0, 2, 4, 6
of log lengths 0.329, 0.026, 0.117, 0.180 (log density 0.429); the holes (class 1) have widths 0.266, 0.333, 0.228,
0.040. For a fixed anchor pair the chart set C ∩ (N, 2N] far above it is the phase-shifted class.
* Geometry (theta_wh.py geom, 64 phases): every octave window (N, 2N] has 2–4 holes; the maximal hole width is ≥ 0.228
  at every phase (vs W-H's 0.13); the minimal gap is 0.026 or 0.117 (vs 0.36); 0 of 64 phases satisfy the W-H
  hypotheses.
* Exact SAT (theta_wh.py sat): octave windows (N, 2N+8] with reflectors 0, 1 first: 0/64 UNSAT at N = 128 and at
  N = 256. So θ class 0 has NO W-H-type window; per the stop rule, W-H is not pursued for θ further.
* What does kill (theta_len.py, N = 128, windows (N, cN], 32 phases): c = 2.5: 1/32 UNSAT, c = 3: 9/32, c = 3.5:
  22/32, c = 4: 27/32 (cf. main §3, windows [N, 4N]). The UNSAT windows at c = 3 have 4–5 holes, widths up to 0.333,
  gaps down to 0.026, log span ≥ 1.38, and do NOT need bottom clearance (ρ = 0.344 is UNSAT with a hole at λ = 0).
* Target values for a θ-class-0 version (so a different statement, not a widened W-H): window log length
  ≥ log2 3 ≈ 1.585 (≈ one θ period, 1.519), up to 5 holes of width ≤ 1/3, gaps ≥ 0.025, no end clearance.
  Its exact MUS (theta_mus.py, case A; c = 3, ρ = 1/16): 248 APs, 7 bridges all octave 0 → 1, doubling depth 2,
  span 1.38 octaves — a third regime between W-H (depth 2 inside one octave) and §6 (depth 3).

# Addendum 7 (2026-12-01, PM round 8): structured side — Kronecker/Bohr arcs, phase mismatch, sturm34 in one frame

## 1. Objects
* Kronecker arc S(α, L, β) = {x ≥ 1 : frac(xα + β) < L}; lattice point P(x) = (x, ⌊xα + β⌋); a reflector set R is
  collinear iff its lattice points lie on a line (AGY-4 Theorem 1, audited OK: collinear R and L ≤ 1/2 ⇒ SAT forever).
* Charts of Kronecker sets are Kronecker sets: for a pair (f, g = f + q), i ↦ f + qi sends S(α, L, β) to
  S(α′, L, β′) with α′ = frac(qα), β′ = frac(fα + β). So every chart question about a Kronecker team is again a
  question about some S(α′, L, β′) — the family is closed, and the ∀-pair criterion (main Observation 5) runs over
  all α′ = frac(qα) (including α′ close to rationals with small denominators — K3-Rat5's large-M0 regime; no
  uniformity in the pair is needed, only one gadget per pair).
* sturm34 (room 3; AGY common_colourings.col_sturm34_tc): the minority is the Beatty set {round(n(3 + β))},
  β = (3 − √5)/2, i.e. a Kronecker arc with α = L = 1/(3 + β) ≈ 0.2957 < 1/2; ownership alternates by octave and a
  rotating hole of width 1/12 is cut. So each team is, octave by octave, either a minority arc (L ≈ 0.296) or a
  majority arc (1 − L ≈ 0.704 > 1/2), with an octave-dependent phase.

## 2. The two regimes (round-8 data, REPORT §19)
(a) Stationary phase (team = one S(α, L, β) everywhere): reflectors and windows share the phase. Data: for
    L ∈ [0.20, 0.49], α ∈ {1/φ, √2 − 1}, 8 phases, 672 adversarial non-collinear triples: every triple with D ≤ 8 is
    UNSAT by M ≤ 384; one D = 16 triple is undecided at M = 512 (consistent with M0 ≈ (20–50)·D). No critical L:
    Conjecture K3 looks valid for every L ∈ (0, 1/2] in this regime.
(b) Rotating / octave-coded phase (sturm34, Theorem-C-type holes, phase-flip colourings): a fixed reflector set
    lives at one phase, a window far above at another, so the relevant object is the mismatch problem
    MIS(α, L, R, δ; M): reflectors from S(α, L, 0), window S(α, L, δ) ∩ (M, 4M]. Data (1/φ, D = 1 triple, M = 128):
    all 32 δ UNSAT at L = 0.45; SAT band around δ ≈ 1/2 of 2/32 (L = 0.40), 10/32 (0.35), 12/32 (0.30), 16/32 (0.25);
    at L = 0.30 the band shrinks 12 → 10 → 8 for M = 128, 256, 512. One-octave windows (M, 2M] are SAT for every δ at
    M = 128, for L = 0.30, 0.45 and also for the majority arc 0.704 (sturm34's) with the first pair.

## 3. The kill route for rotating families (R26-type), stated as two lemmas to prove
Lemma A (mismatch gadget, CONJECTURE). For irrational α, L ∈ (0, 1/2] and a non-collinear reflector triple R there
are an interval J ⊂ [0, 1) of positive length (containing δ = 0 by K3) and M1 such that MIS(α, L, R, δ; M) is UNSAT
for all δ ∈ J and all M ≥ M1. (Data: J ⊇ [0, 0.34] ∪ [0.62, 1) at L = 0.30 for M = 128–512; J = [0, 1) at L = 0.45,
M = 128.)
Lemma B (visiting, elementary). If the window phases δ_t seen from R (t = octave index of the window) are
equidistributed mod 1 (e.g. δ_t = frac(tγ + c) with γ irrational — the rotating holes of Theorem C / sturm34 give
this), then δ_t ∈ J for infinitely many t.
Proposition (conditional). Lemma A with windows that stay inside one phase region + Lemma B ⇒ the rotating family is
not permutable. Gap: in octave-coded families the phase changes at every octave boundary, while Lemma A needs windows
of ≈ two octaves (one octave is SAT in all data). So the needed form is a SEAM version: window (M, 4M] whose two
octaves carry phases δ_t, δ_{t+1} = δ_t + γ. That is exactly AGY-4's seam problem (Theorem 3 / Conjecture SB); the
phase-flip test (§19.3: L = 0.30, δ alternating 0, 1/2) shows UNSAT at M = 192, 224, 320, 384 for the triple (1, 2, 5)
but SAT at M = 256 — so seam windows are decided by where the seam sits, and Lemma A must be stated for the
two-phase window with the seam position as a parameter.
For sturm34 the majority octaves (L ≈ 0.704 > 1/2) are killed in two-octave windows by Corollary 1b-type winding
defects already with two anchors; the minority octaves need Lemma A at L ≈ 0.296 (the shrinking-band regime).

## 4. Where L_c sits
* Stationary: no L_c in (0, 1/2] (all evidence UNSAT for non-collinear R).
* Mismatch, (M, 4M], M = 128: all-phase lock for L ≥ L_c with 0.40 < L_c ≤ 0.45; below it a SAT band around δ = 1/2
  that narrows with M (L = 0.30: 12 → 10 → 8 of 32). Whether L_c(M) → 0 as M → ∞ is open; the band's centre at
  δ ≈ 1/2 is the "half-shift" of AGY-4's Theorem 3 in Kronecker form.
* No survivor: no (α, L ≤ 0.45, phase law) found in which every finite reflector set stays SAT at every height
  (stop criterion not triggered).
