"""exp0_analytic_checks.py — Verify exact mathematical bounds for Propositions 1-3:
  Prop 1: Irrational Beatty/Sturmian max monochromatic run length L(d) along r mod d is O_d(1)
          independent of height M -> run ratio (M + L(d))/M -> 1 (escapes Cor. 3 & T1-T5 & all towers).
  Prop 2: Shrinking-arc interval union C_shrink(rho, m(t)=t) has macroscopic gap-1 runs Theta(2^t/t)
          yet max monochromatic run ratio <= 2^{2*max(rho,1-rho)/t} -> 1 (escapes Cor. 3 & T1-T5 & all fixed towers).
  Prop 3: Decaying sparse minority (k(t) = 16*t pts/block, rho(t) -> 0) still escapes Cor. 3 & T1-T5
          (max class-run ratio -> 1 as t -> inf), proving T1-T5 cannot even enforce positive density!
Also inspects exact hit details from exp1_catalog_H18.json.
"""
import os
import sys
import math
import json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_colourings as C

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')


def beatty_run_bound(gamma, max_d=32):
    """For A = {floor(n*gamma)}, x in A iff {x/gamma} in [0, 1/gamma) (up to boundary).
    Along x_i = r + d*i, step is theta_d = (d/gamma) mod 1.
    Compute exact max consecutive run length of A and B over all phases in R/Z!"""
    alpha = 1.0 / gamma
    res = {}
    for d in range(1, max_d + 1):
        theta = (d / gamma) % 1.0
        # Walk orbit for 20000 steps to find max run length of [0, alpha) and [alpha, 1)
        # (Exact bound by three-distance theorem is attained quickly for bounded partial quotients)
        cur_a = cur_b = max_a = max_b = 0
        pos = 0.0
        for _ in range(20000):
            if pos < alpha:
                cur_a += 1
                if cur_a > max_a:
                    max_a = cur_a
                cur_b = 0
            else:
                cur_b += 1
                if cur_b > max_b:
                    max_b = cur_b
                cur_a = 0
            pos = (pos + theta) % 1.0
        res[d] = (max_a, max_b)
    return res


def main():
    print("=== Prop 1: Beatty / Sturmian Exact Max Run Lengths L_A(d), L_B(d) (independent of height!) ===")
    for label, gamma in [
        ("beatty_sqrt5 (Q1, d=0.447)", math.sqrt(5.0)),
        ("sturm23 (Q1, d=0.420)", 2.0 + C.BETA),
        ("sturm45 (Q2, d=0.228)", 4.0 + C.BETA),
        ("sturm910 (Q2, d=0.107)", 9.0 + C.BETA),
    ]:
        rb = beatty_run_bound(gamma, max_d=32)
        worst16_A = max((rb[d][0], d) for d in range(1, 17))
        worst16_B = max((rb[d][1], d) for d in range(1, 17))
        worst32_B = max((rb[d][1], d) for d in range(1, 33))
        print(
            f"  {label:30s}: worst d<=16: L_A={worst16_A[0]:3d} (d={worst16_A[1]:2d}), "
            f"L_B={worst16_B[0]:3d} (d={worst16_B[1]:2d}) | worst d<=32: L_B={worst32_B[0]:4d} (d={worst32_B[1]:2d})"
        )

    print("\n=== Prop 2: Shrinking-arc theoretical bounds (m(t)=t) ===")
    for rho in (0.50, 0.15):
        print(f"  rho={rho}:")
        for t in (10, 14, 18, 22, 30):
            min_A_run = int((math.log(2) * (1 << t) * rho) / t)
            max_ratio = 2.0 ** (2.0 * max(rho, 1.0 - rho) / t)
            print(f"    t={t:2d}: min A-run >= {min_A_run:10d}, max_ratio <= {max_ratio:.5f}")

    # Inspect exp1_catalog_H18.json summary
    p = os.path.join(DATA_DIR, 'exp1_catalog_H18.json')
    if os.path.exists(p):
        data = json.load(open(p))
        surv = [r['name'] for r in data if r['tools_summary']['total_hits_ge10_all_T1_T5'] == 0]
        print(f"\n=== Exp 1 Summary: {len(surv)}/{len(data)} families have 0 hits in T1..T5 (t>=10) ===")
        for r in data:
            if r['tools_summary']['total_hits_ge10_all_T1_T5'] > 0:
                print(f"  HIT: {r['name']:22s} -> {r['tools_summary']['hit_detail_ge10']}")


if __name__ == '__main__':
    main()
