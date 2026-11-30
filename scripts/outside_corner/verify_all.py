"""verify_all.py — Cross-check all saved JSON outputs from Round 1 (Exp 1-7)
and Round 2 (Exp 8, 8b, 9, 10) and verify completeness & key summary statistics.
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

    if 'exp8b_kernel_and_3ref.json' in loaded:
        print("\n=== Round 2 Winding-Number Kernel Theorem Checks ===")
        for r in loaded['exp8b_kernel_and_3ref.json']['kernel_theorem_verification']:
            print(f"  {r['label']:20s}: N1={r['N1']} I0={r['I0']:3d} |P|={r['nP']:3d} ap_eqs={r['eq_ap_verified']:5d} ok={r['order_verified']}")

    if 'exp10_pincer_evasion.json' in loaded:
        d10 = loaded['exp10_pincer_evasion.json']
        print(f"\n=== Round 2 Exp 10 Adversarial Pincer Evasion ({len(d10['results'])} fams + {len(d10['controls'])} controls) ===")
        for r in d10['results']:
            sA, sB = r['sat']['A'], r['sat']['B']
            print(
                f"  {r['name']:17s}: T1..5={r['T1_5_ge10']} | "
                f"A(2o={sA['w2_unsat']}, Π256={sA['pi256_O9']}, Comb={sA['comb_Pi64_128_512']}/{sA['comb_Pi32_160_640']}/{sA['comb_Pi128_256_768']}) | "
                f"B(2o={sB['w2_unsat']}, Π256={sB['pi256_O9']}, Comb={sB['comb_Pi64_128_512']}/{sB['comb_Pi32_160_640']}/{sB['comb_Pi128_256_768']})"
            )


if __name__ == '__main__':
    main()
