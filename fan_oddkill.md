# Parametric ODD-KILL for Kasel's double-fan theory (toward GAP-RES / GAP-N6a)

Working note, 2026-11-28 evening. Self-reviewed only. Code: `ladder3.py` (multi-parameter prover),
`fan.py` (concrete SAT), `fanprove.py`, `fanprove3.py`, `fansweep*.py`, `fangrid.py`.

## Target

Kasel's double-fan theory ThFG(q, p; M) (notes/59 §A.0) has the following ingredients:
* the window O = [1, N] with N = 2M + 15, carrying an AP-free order;
* two attackers at offsets −q and −p, with 0 ≤ q < p ≤ M + 15 and gap g = p − q;
* the fan units (2a + r) ≺ a for r ∈ {p, q}, a ≥ 1 and 2a + r ≤ N.

This is exactly our anchor system with anchors −q and −p.

GAP-RES (notes/77 §7, notes/84) is the consolidated crux of GAP-N6a, one of the two hypotheses gating Case 2.
It asks to classify the alive pairs *uniformly in N*. Its cross-parity core ODD-KILL says that every odd-gap
pair is dead. Kasel proves this for 7q + 10g ≤ 2N (Theorem S1 + Cor. COR) and machine-checks the region
R(N) = {3q + g ≤ N − 24, 2p ≤ N − 7} at 26 windows. The rest is listed as residue: the deep corner
q ≳ (N − 24)/3, the E1 columns 2p > N − 7, and the high wing.

## Sanity check of the encoding

Concrete SAT (`fan.py`) reproduces the published shape.
* At M = 16 and M = 24, every odd-gap pair is dead.
* Alive gaps are ≡ 0 (mod 4).
* Alive pairs inside the cones used below occur only with g ≡ 0 (mod 8), for example
  M = 48, q = 32…37, g = 16.

## Multi-parameter prover (v3)

The setup has three ingredients.
* **Parameters.** t = (u, v, w) with M = 8u + r_M, q = 8v + r_q and g = 8w + r_g.
* **Region.** A convex cone given by rays. The q-rays are "large" (coefficient ≥ S). Optional g-rays are "free"
  (coefficient ≥ 0), so that the cone also contains every constant g.
* **Facts.** Anchor rule (anchors −q, −p), midpoint rule, zigzag/flood Booleans and the Quarter macro, exactly
  as in v2. A comparison is used only when its sign is determined on every ray. Points whose relative order is
  not determined on the whole cone are dropped (this is needed for soundness).

The prover was validated in three ways.
* It reproves Theorem I and fails exactly at r = 2 for [M, 2M+5], identical to v2.
* **Strong negative controls.** On the cone q/N ∈ [0.27, 0.35], g/N ∈ [0.12, 0.18], which contains concretely
  alive pairs with g ≡ 0 (mod 8), the prover does NOT prove r_g = 0. Even gaps (g = 8, 16) on the
  one-parameter cone are not proved either.

## Results (for all large parameters in each cone, all residues of M, q mod 8 and odd g mod 8; modulo
## soundness of the implementation)

Cones fully proved (256/256 residue classes, or 64/64 for constant g):

| q/N | g/N | notes |
|---|---|---|
| [0.27, 0.35] | g ∈ {1, 3, …, 15} constant | 64/64 each |
| [0.34, 0.43] | g ∈ {1, 3, …, 15} constant | 64/64 each |
| [0.27, 0.35] | [0.01, 0.10] | 256/256 |
| [0.34, 0.43] | [0.01, 0.10] | 256/256 |
| [0.27, 0.35] | free, 0 … 0.011 (all small odd g) | tested residues proved |
| [0.16, 0.25] | free 0 … 0.011; [0.01, 0.06]; [0.09, 0.14]; [0.19, 0.30] | 256/256 each |
| [0.001, 0.09] | [0.01, 0.06]; [0.05, 0.10]; [0.09, 0.14]; [0.13, 0.20] | 256/256 each |
| [0.001, 0.09], [0.08, 0.17] | free 0 … 0.011 | 248/256 each |
| [0.24, 0.33] | [0.09, 0.14] | 256/256 |

Partial or failed cells: q/N ∈ [0.08, 0.17] with g/N ∈ [0.01, 0.20] (0/256, 0/256, 76/256, 0/256);
[0.24, 0.33] × [0.01, 0.06] (0/256, although the narrower [0.27, 0.35] × [0.01, 0.10] is fully proved);
q + g near N/2 (E1 columns); q/N ∈ [0.42, 0.51] (8–16 of 64). The 0/256 cells show "anchor: 0". In wide
cones the soundness filter drops every point pair whose order varies across the cone, and with it all anchor
relations. Narrower cones are the obvious fix.

**What this covers beyond Kasel's proved COR region (7q + 10g ≤ 2N):** for example, the strip
q/N ∈ [0.27, 0.43] with any odd g ≤ 0.10·N (and all constant odd g), uniformly in N. This includes part of
the R ∖ COR cell table and part of the "deep corner" q ≳ N/3, which notes/84 lists as residue. Validity is
for all parameters past an explicit threshold S in ray coordinates, typically S ≤ 5 with rays scaled by 100,
so roughly M ≳ 10³. Smaller M would need concrete SAT. Kasel's machine data already covers many small
windows.

## Caveats

* Everything rests on the correctness of the prover implementation: rule soundness, the residue
  determination, the cone sign tests, and the point-dropping filter. Producing independently checkable
  certificates is the necessary next step.
* Constant q (q/N → 0) is not covered here; Kasel's Theorem AFF⁺ handles fixed pairs.
* GAP-RES also includes items beyond ODD-KILL: even-gap classification, ThW1′-ROBUST/-TOL, DICH-F2/CASC,
  SPLIT, LLOP, ASM′. Those are untouched.

## Update: systematic coverage run (resumable, adaptive)

`fanjobs.py`: a resumable job queue. The domain x = q/N ∈ [0.001, 0.47], y = g/N ∈ [0, 0.47 − x] minus
Kasel's COR is covered by cells of width ≈ 0.06 × 0.05 with 0.005 overlap. Each cell is run for all 256 residue
triples (M, q mod 8, odd g mod 8). Failing residues are retried on 4 sub-cells, up to depth 3, with a fast-fail
probe. `fancover.py` checks coverage on a 0.01 grid, per residue; `fanmap.py` draws the map (`fan_map.txt`).

**Status when paused:** about 82% of the (point, residue) pairs outside COR are covered by proved cells.
Uncovered regions:
* Thin strips along cell boundaries, where every neighbouring cell is proved. Examples: the vertical strip
  x ≈ 0.10–0.16, y ≈ 0.16–0.28; the row y ≈ 0.27–0.28; the column x ≈ 0.25–0.28, y ≈ 0.16–0.20; the small
  patch x ≈ 0.26, y ≈ 0.01–0.04. These look like artifacts of the point-dropping filter and should fall to
  refinement, which is still queued: about 126 sub-cells pending.
* The free-g band (y ≈ 0) for x ≈ 0.34–0.44. Sub-cells are pending.
* The top-left corner: small q, g/N > 0.42, i.e. the high wing next to the E1 edge. It fails repeatedly and may
  need different seeds.
