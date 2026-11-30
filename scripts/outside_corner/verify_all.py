"""verify_all.py — Cross-check all saved JSON outputs from Round 1 (Exp 1-7),
Round 2 (Exp 8, 8b, 9, 10), and Round 3 (Exp 11, 11b, 12, 12b), and verify
completeness & key summary statistics.
"""
import os
import json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')

FILES = [
    'exp1_catalog_H18.json',
    'exp2a_single_window.json',
    'exp2bc_results.json',
    'exp3_outside_sat_audit.json',
    'exp4_heuristic_c_probe.json',
    'exp5_deep_analysis.json',
    'exp6_stress_survivors.json',
    'exp7_mesoscopic_clumps.json',
    'exp8_kron_scaling.json',
    'exp8b_kernel_and_3ref.json',
    'exp9_meso_mus.json',
    'exp10_pincer_evasion.json',
    'exp11_k3_adversarial.json',
    'exp11b_k3_2d_proof.json',
    'exp12_seam_break.json',
    'exp12b_width_threshold.json',
]


def main():
    loaded = {}
    missing = 0
    for fn in FILES:
        p = os.path.join(DATA_DIR, fn)
        if os.path.exists(p):
            loaded[fn] = json.load(open(p))
            print(f"[OK] {fn:28s} ({os.path.getsize(p):,} bytes)")
        else:
            print(f"[MISSING] {fn}")
            missing += 1

    if 'exp11b_k3_2d_proof.json' in loaded:
        d11b = loaded['exp11b_k3_2d_proof.json']
        print("\n=== Round 3 Exp 11b: 2D Symbolic Ladder Prover & Theorem 2 Witness Checks ===")
        for st in d11b['prover_2d_symbolic_tests']:
            print(
                f"  {st['label']:22s}: R={str(st['R']):12s} pts={st['n_pts']:3d} "
                f"F={st['F']:4d} Q={st['Q']:3d} prover={st['prover_result']} thm2={st['thm2_explicit_witness_verified']}"
            )

    if 'exp12_seam_break.json' in loaded:
        d12 = loaded['exp12_seam_break.json']
        print(f"\n=== Round 3 Exp 12: Zero-Defect Singular Shift Checks ({len(d12['part_12B_zero_defect_proof_checks'])} cases) ===")
        assert all(c['ok'] for c in d12['part_12B_zero_defect_proof_checks'])
        print("  All periodic s in {-1, 0, +1} zero-defect non-SAT checks: OK!")

    if 'exp12b_width_threshold.json' in loaded:
        d12b = loaded['exp12b_width_threshold.json']
        print("\n=== Round 3 Exp 12b: Arc-Width L = 1/2 Threshold ===")
        for aname, rows in d12b['sweep'].items():
            summary = [(r['L'], r['first_unsat_M']) for r in rows]
            print(f"  {aname:12s}: (L -> first_UNSAT_M) = {summary}")

    assert missing == 0, f"{missing} JSON files missing!"
    print(f"\nAll {len(FILES)} JSON files verified OK.")


if __name__ == '__main__':
    main()
