# gapafford_cex — witness-colouring reverse engineering for GAP-AFFORD‴-SPLIT

Room: counterexample / witness side (Erdős #197, Case 2). Work only in this
directory. No push. Context sources (read-only clones): `ref/erdos197-notes`
(수민's notes), `ref/kasel` (Wkasel/erdos197, notes 54, 62, 70, 79, 81, 83).

## Running (repo layout)
Run from `rooms/room4-cex/` as `python3 code/<script>.py ...`; scripts resolve paths relative to their own
location (data in `../data/`: `results.jsonl`, `logs/`, `witness/`). Needs `python-sat`.

## Finite model W(M, L, desig)  (`cex.py`, class `Model`)
* values (M, M·2^L], blocks B_i = (M2^i, M2^{i+1}], i = 0..L−1
* two teams A/B partition the values; each team has a linear order with no
  monotone 3-AP among its own values (all APs in the range, both directions)
* ownership: `desig[i]` = minority team of B_i; alternating ABAB… ("mMm"/"MmM")
  - minority count ≤ ⌊|B_i|/2⌋, minority gaps ≥ 3 inside B_i (Kasel axis (iii))
  - `diffuse`: minority ≥ ⌈|B_i|/4⌉ (block-level proxy for window-diffuseness (b))
  - `asplit m`: every residue class mod m is bichromatic in every block whose
    class sections have ≥ 4 elements (HSPLIT proxy, axis (d); m=3 is the
    Q-g/ASPLIT proxy for odd moduli — conditional at ω, Kasel's Q-ODD gates)
* seams: inverted pair of team T at seam i = (u ∈ B_i, w ∈ B_{i+1}, w ≺_T u);
  u = displaced value (P3), w = advanced value
* ledger: `single_use` = no value is a high member at seam i−1 and a low
  member at seam i (L-DOUBLE-DUTY value-disjointness); budgets on #displaced
  values via cardinality constraints
* `payer_only`: at seam i only team desig[i] (minority of B_i) may invert
* `eager`: full transitivity clauses (fast for n ≤ ~250); otherwise lazy 3-cycle cuts
* every SAT witness is re-checked by `audit()` (pure Python, no SAT)

`cex2.py` = chunked variant: ALSO bans skip inversions across a non-paying
seam (stronger "no-skip" model). Not equivalent to cex.Model — see results.

## Files
* `results.jsonl` — every run, one JSON row (append-only)
* `witness/` — audited witnesses (colouring string + per-team orders)
* `logs/` — raw logs of queued runs
* `validate.py` (s4core reproduction), `payment.py` (minimise #displaced),
  `chain.py` / `chain2.py` (single decision runs), `inspect_w.py`
* `REPORT.md` — findings
