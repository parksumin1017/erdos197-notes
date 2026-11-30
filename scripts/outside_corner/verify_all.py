"""verify_all.py — Cross-check all saved JSON outputs from Experiments 1-7
and verify completeness & key summary statistics for docs/OUTSIDE_CORNER_REPORT.md.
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
]


def main():
    loaded = {}
    for fn in FILES:
        p = os.path.join(DATA_DIR, fn)
        if os.path.exists(p):
            loaded[fn] = json.load(open(p))
            print(f"[OK] {fn} ({os.path.getsize(p):,} bytes)")
        else:
            print(f"[MISSING] {fn}")

    if 'exp2bc_results.json' in loaded:
        print("\n=== 2C Macroscopic Clear-Hole Thresholds (last UNSAT -> first SAT) ===")
        for label, d in loaded['exp2bc_results.json']['macro_holes_2C'].items():
            for mode in ('1hole_mid', '2holes_sep', '4holes_sep'):
                rows = d[mode]
                last_u = max((r['w'] for r in rows if not r['sat']), default=None)
                first_s = min((r['w'] for r in rows if r['sat']), default=None)
                print(f"  {label:16s} {mode:11s}: last_UNSAT w={last_u}, first_SAT w={first_s}")


if __name__ == '__main__':
    main()
