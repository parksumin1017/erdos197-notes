"""Single-command reproducibility runner for AGY-2 Mission 1 (Lopez Hole Audit).

Runs:
  1. verify_gadget_p.py           (Component A: corrected §2.2 proof c=8..40, neg control, raw SAT+RUP c=2..21)
  2. certify_hole_5H_symbolic.py  (Component B: 16-residue RUP-certified symbolic proof for all H >= 65 + neg control)
  3. certify_hole_5H_finite.py    (Component B: raw SAT+RUP for H = 1..64, closing ALL H >= 1; optional overlap/full up to 102)
  4. verify_theta_class1.py       (Component D/E: 5 strict inequalities, 216 phases, comb-type, k=6 raw SAT+RUP)

Usage:
  python3 review/code/run_all_lopez_audit.py               # complete all-H >= 1 closure (H=1..64 + symbolic H>=65)
  python3 review/code/run_all_lopez_audit.py --overlap-102 # also runs overlap cross-checks H=65,70,75,80,85,90,95,102
  python3 review/code/run_all_lopez_audit.py --full-102    # also runs contiguous H=65..102 raw SAT+RUP
"""
import argparse
from pathlib import Path
import subprocess
import sys
import time


def run_step(label, cmd):
    print(f"\n==================== {label} ====================", flush=True)
    t0 = time.time()
    res = subprocess.run(cmd)
    dt = round(time.time() - t0, 1)
    if res.returncode != 0:
        print(f"[FAIL] {label} exited with code {res.returncode} ({dt}s)", flush=True)
        sys.exit(res.returncode)
    print(f"[PASS] {label} ({dt}s)", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--overlap-102", action="store_true", help="Also run overlap raw SAT+RUP checks up to H=102")
    ap.add_argument("--full-102", action="store_true", help="Also run contiguous raw SAT+RUP for H=1..102")
    args = ap.parse_args()

    here = Path(__file__).resolve().parent
    py = sys.executable
    t_all = time.time()

    run_step("1/4 Gadget P (Component A)", [py, str(here / "verify_gadget_p.py")])
    run_step("2/4 hole_gadget_5H 16-residue symbolic RUP (H >= 65)", [py, str(here / "certify_hole_5H_symbolic.py")])
    h_hi = "102" if args.full_102 else "64"
    run_step(f"3/4 hole_gadget_5H finite raw SAT+RUP (H = 1..{h_hi})", [py, str(here / "certify_hole_5H_finite.py"), "--h-lo", "1", "--h-hi", h_hi])
    if args.overlap_102 and not args.full_102:
        run_step("3b/4 hole_gadget_5H overlap cross-checks (H=65..102)", [py, str(here / "certify_hole_5H_finite.py"), "--resume", "--extra-h", "65,70,75,80,85,90,95,102"])
    run_step("4/4 theta class 1 full verification", [py, str(here / "verify_theta_class1.py")])

    print(f"\nALL LOPEZ HOLE AUDIT STEPS PASSED in {round(time.time() - t_all, 1)}s!", flush=True)


if __name__ == "__main__":
    main()
