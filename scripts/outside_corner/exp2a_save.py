"""exp2a_save.py — Clean reproducible save of Experiment 2A (Single Lopez window (N, 2N+8], anchors (0,1)):
  - N=128: Sturmian (g=2..40), Random i.i.d. (rho=0.01..0.35), Clumped k=2 & k=4 (rho=0.04..0.35)
  - N=256: Sturmian (g=2..40)
Saves data/outside_corner/exp2a_single_window.json.
"""
import os
import sys
import json
import time
import random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_colourings as C
import exp2_heuristic_b_boundary as E2

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')
os.makedirs(DATA_DIR, exist_ok=True)


def main():
    t0 = time.time()
    assert C.validate_sat_solver()
    out = {'N128': {'sturm': [], 'rand': [], 'clump2': [], 'clump4': []}, 'N256': {'sturm': []}}

    # N = 128 full 2A
    N = 128
    lo, hi = N + 1, 2 * N + 8
    all_pts = list(range(lo, hi + 1))
    prot = set(range(lo, lo + 6)) | set(range(hi - 5, hi + 1))

    for g in (2, 3, 4, 5, 6, 8, 10, 12, 16, 24, 40):
        rho = 1.0 / (g + C.BETA)
        uu = up = 0
        for p in range(12):
            dust = E2.sturm_dust_set(lo, hi, g, phase=p / 12)
            if not C.solve_anchored([x for x in all_pts if x not in dust], (0, 1))[0]:
                uu += 1
            if not C.solve_anchored([x for x in all_pts if (x not in dust) or (x in prot)], (0, 1))[0]:
                up += 1
        out['N128']['sturm'].append(dict(g=g, rho=round(rho, 4), unsat_unprot=uu, unsat_prot=up, trials=12))

    rng = random.Random(1970 + N)
    for rho in (0.01, 0.03, 0.05, 0.08, 0.12, 0.16, 0.20, 0.25, 0.30, 0.35):
        uu = up = 0
        for _ in range(16):
            dust = {x for x in all_pts if rng.random() < rho}
            if not C.solve_anchored([x for x in all_pts if x not in dust], (0, 1))[0]:
                uu += 1
            if not C.solve_anchored([x for x in all_pts if (x not in dust) or (x in prot)], (0, 1))[0]:
                up += 1
        out['N128']['rand'].append(dict(rho=rho, unsat_unprot=uu, unsat_prot=up, trials=16))

    for k in (2, 4):
        for rho in (0.04, 0.08, 0.12, 0.16, 0.20, 0.25, 0.30, 0.35):
            uu = up = 0
            for p in range(12):
                dust = E2.clump_dust_set(lo, hi, k, rho, phase=p / 12)
                if not C.solve_anchored([x for x in all_pts if x not in dust], (0, 1))[0]:
                    uu += 1
                if not C.solve_anchored([x for x in all_pts if (x not in dust) or (x in prot)], (0, 1))[0]:
                    up += 1
            out['N128'][f'clump{k}'].append(dict(k=k, rho=rho, unsat_unprot=uu, unsat_prot=up, trials=12))

    # N = 256 Sturmian
    N = 256
    lo, hi = N + 1, 2 * N + 8
    all_pts = list(range(lo, hi + 1))
    prot = set(range(lo, lo + 6)) | set(range(hi - 5, hi + 1))
    for g in (2, 3, 4, 5, 6, 8, 10, 12, 16, 24, 40):
        rho = 1.0 / (g + C.BETA)
        uu = up = 0
        for p in range(6):
            dust = E2.sturm_dust_set(lo, hi, g, phase=p / 6)
            if not C.solve_anchored([x for x in all_pts if x not in dust], (0, 1))[0]:
                uu += 1
            if not C.solve_anchored([x for x in all_pts if (x not in dust) or (x in prot)], (0, 1))[0]:
                up += 1
        out['N256']['sturm'].append(dict(g=g, rho=round(rho, 4), unsat_unprot=uu, unsat_prot=up, trials=6))

    out['elapsed_s'] = round(time.time() - t0, 2)
    out_path = os.path.join(DATA_DIR, 'exp2a_single_window.json')
    with open(out_path, 'w') as fp:
        json.dump(out, fp, indent=2)
    print(f"Saved {out_path} in {out['elapsed_s']}s", flush=True)


if __name__ == '__main__':
    main()
