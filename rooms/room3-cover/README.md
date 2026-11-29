# ~/gapafford_lp — LP-relaxation / duality room for GAP-AFFORD′ (Erdős #197, Case 2)

Isolated work dir (does not touch ~/gapafford or the BB(6) workers).  Nothing pushed.
Findings and the formal model: NOTES.md.  Raw rows: data/*.jsonl.  Logs: logs/.

| file | what |
|---|---|
| lpcore.py | colorings (alternating MmM/mMm, gap-≥3 minority), instance, order LP (AP equalities + lazy 3-dicycle cuts, HiGHS) |
| e1_price.py | single-anchor price min max_T Inv_T: LP vs CP-SAT (exact, full transitivity) |
| e2_ledger.py | single-use value ledger on a K-block chain: modes supply / demand / fund (LP + CP-SAT) |
| e3_dual.py | dual anatomy of the price LP (which row families certify the bound) |
| e4_funddual.py | dual anatomy of the FUND LP (→ Lemma LP-BLIND) |
| e5_demand.py | forced value-demand D_j (CP-SAT) + Hall ratio = λ_LP |
| e8_chain.py / e9_prefix.py / e10_posdemand.py | K = 5 chains + prefix modes / per-team one-way constraints / position-model exact demand (HINT=1) |
| e11_hflow.py / e12_partial.py | H-role flow LP / nested transitivity relaxations |
| e13_orbit.py | lem:orbit orbits in block-alternating mod-3 colorings (exact, big integers) |
| e14_orbit_reach.py | orbit reachability over 14 blocks (test colorings + controls) |
| e15_witness.py | audit / orbit / demand on S5 witnesses (ext/, copied from Wkasel/erdos197 data) |
| e16_s5alt.py | S5-style censor search, free vs alternating ownership, gap cap |
| e17_delta_fit.py / e18_lat3_structure.py | exact δ laws and optimal displaced-set census for lat3 |
| e19_run4_orbit.py | constructive check of Lemma RUN4 (builds the orbit exactly as the proof does) |
| e20_case34.py / e21_case34_brute.py | CASE34-SWITCH local lemma: CP-SAT / exhaustive enumeration + DP |
| e22_sweep.py | Theorem C sweeping-hole colourings + controls (orbit confinement, reachability) |
| e23_check_handproof.py | verifies every arithmetic claim of the CASE34-SWITCH hand proof on all 1,652 cases |
| e24_summable.py | Theorem D check: summable holes leave exactly the uncovered log-positions alive |
| e25_bridge_payment.py | forced-predecessor (bridge payment) trees on sweep colourings vs controls |
| e26_forced_order.py | sound bridge + AP + transitivity propagation (kill-certificate search), ABJ soundness control |
| e27_bridge_cpsat.py | exact CP-SAT cross-check of a window contradiction |
| run_*.sh | batch queues (resumable: rows append) |

Reproduce a headline: `python3 e5_demand.py 12 4 rand 0.34 1 300 1`
(expect D_ip = [27, 58], Hall ratio 84/85 = 0.988).
src/ holds read-only clones of Wkasel/erdos197 and parksumin1017/erdos197-notes.
