"""exp2bc_fast.py — Fast direct runner for Experiment 2B (two-octave (N, 4N] phase transition)
and Experiment 2C (macroscopic clear holes W-H regime), saving to exp2bc_results.json.
"""
import os
import sys
import json
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_colourings as C
import exp2_heuristic_b_boundary as E2

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')
os.makedirs(DATA_DIR, exist_ok=True)


def main():
    t0 = time.time()
    assert C.validate_sat_solver()
    b = E2.run_2B_two_octave()
    c = E2.run_2C_macro_holes()
    out_path = os.path.join(DATA_DIR, 'exp2bc_results.json')
    with open(out_path, 'w') as fp:
        json.dump(dict(two_octave_2B=b, macro_holes_2C=c, elapsed_s=round(time.time() - t0, 2)), fp, indent=2)
    print(f"\nSaved 2B+2C to {out_path} in {time.time() - t0:.1f}s", flush=True)


if __name__ == '__main__':
    main()
