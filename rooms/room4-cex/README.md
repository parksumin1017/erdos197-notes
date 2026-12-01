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

## 재현 (rounds 5–6; run from `rooms/room4-cex/`, needs python3 + python-sat)
- R39 axes of rot8irr / rot8b: `cd code && python3 -c "import r4_alt,split_axes; print(split_axes.report(r4_alt.make('rot8b',13),13)['ok'])"`
- R40 R18-style windows: `python3 code/r4_alt.py rot8irr 9 11 --sub`; fixed modulus: `python3 code/r5_fixedq.py rot8irr 4 9 10 mus`
- R41 exact MUS: `python3 code/r5_mus.py rot8irr 11 B sub8r3`
- R43 h = 12: `LIMIT=500 TEAM=A python3 code/r5_fixedq.py rot8irr 8 12 12`; anchors: `python3 code/r6_anchor.py rot8b 8 11 12`
- R44 Cor. 3 reach: `python3 code/r6_cor3check.py rot8b 9 16`
- R45 chart landscape: `python3 code/chart_wh.py shift 128`; `python3 code/chart_wh.py fine 256 A2`; `python3 code/chart_wh2.py`; `python3 code/chart_wh3.py 256 30`; table: `python3 code/chart_wh_table.py 128`
- R47 clear classes: `KIND=rot8b python3 code/r6_clear.py 9 24 0.03125`
Outputs append to `data/logs/*.jsonl`.

## 재현 (rounds 7–8)
- R49 θ class 0: `python3 code/theta_wh.py sat 128 8`; `python3 code/theta_len.py 128 2.5,3,3.5,4`; MUS comparison `python3 code/theta_mus.py`
- R51 W-H at N = 768: `python3 code/wh_n1024.py 768` (lazy transitivity, `code/lazy_order.py`)
- R53 Kronecker sweep: `python3 code/kron_sweep.py invphi 0.30 64,128,256`
- R54 phase mismatch: `RTYPE=D1 python3 code/kron_mismatch.py invphi 0.30 128 4`
- R55 phase flip: `python3 code/kron_flip.py invphi 0.3 A 64,128,192,256`
