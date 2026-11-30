#!/usr/bin/env python3
"""
e63_sturm34_macro.py — Round 18 (Mission 2: sturm34 q=1 local vs global macro rigidity)

Reproduces:
  1. local_hole: Tests whether pointwise Hole-Tolerant Zigzag (o1(x-2) = not o1(x+1)
     across a single hole x of sturm34 S_comp) is locally forced in windows [x-R, x+R]
     for R=10, 20, 30. (Negative result: 0/8 holes forced.)
  2. global_mp: Measures global adversarial min_eo_dev, cut_exc, and min_z1 on:
     (a) sturm34 q=1 majority octaves WITH 1/12 hole (A and B),
     (b) sturm34 S_comp WITHOUT hole (max run = 3) for L=32, 48, 64, 80, 96,
     (c) Level-2 subprogressions S_comp cap (3 mod 4) and S_comp cap (2 mod 4)
         (rotation slope 4*theta mod 1) for L_sub=32, 48, 64, 80.
  3. r39_sturm: Verifies Theorem R39 deterministic witness densities |A*_s|/M and
     min|P(a)|/M for sturm34 q=1 (both teams A=(18,19), B=(11,12), with and without
     the 1/12 minority hole) at M = 2^6, 2^8, 2^10, 2^12 against Weyl lower bounds.

Usage:
  python3 code/e63_sturm34_macro.py [local_hole|global_mp|r39_sturm|all]
"""

import json
import math
import os
import sys
import time
from pysat.solvers import Cadical153

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from e62_entropy_container import build_apfree_cnf, min_eo_and_z1_bsearch

DATA_PATH = os.path.join(os.path.dirname(HERE), "data", "e63_sturm34_macro.jsonl")
THETA = (9.0 + math.sqrt(5.0)) / 38.0  # ~0.29568600...


def log_row(row):
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    with open(DATA_PATH, "a") as f:
        f.write(json.dumps(row) + "\n")


def sturm_is_base(x):
    """Exact equivalence from R38: x in S_base iff {theta*(x+1/2)} in (0, theta),
    equivalently floor((x+1)*theta) > floor(x*theta) up to phase shift 1/2.
    Uses the exact R38 formula {THETA * (x + 0.5)} < THETA.
    """
    return ((THETA * (x + 0.5)) % 1.0) < THETA


def sturm_is_comp(x):
    return not sturm_is_base(x)


# ---------------------------------------------------------------------------
# 1. Negative local check: Hole-Tolerant Zigzag across single holes of S_comp
# ---------------------------------------------------------------------------

def run_local_hole():
    print("=== [1] Mission 2: Local Hole-Tolerant Zigzag test on sturm34 S_comp ===", flush=True)
    # Find 8 isolated holes x not in S_comp (i.e. x in S_base) around [100, 150]
    holes = [x for x in range(100, 150) if sturm_is_base(x) and sturm_is_comp(x - 2)
             and sturm_is_comp(x - 1) and sturm_is_comp(x + 1) and sturm_is_comp(x + 2)][:8]
    for R in [10, 20, 30]:
        t0 = time.time()
        forced = 0
        sizes = []
        for h in holes:
            W = [y for y in range(h - R, h + R + 1) if sturm_is_comp(y)]
            sizes.append(len(W))
            pos = {y: i for i, y in enumerate(W)}
            clauses, vid, _ = build_apfree_cnf(W, anchors=False)
            # Check if o1(h-2) == o1(h+1) is SAT (meaning hole-tolerant anti-alignment is NOT forced)
            # o1(a) = (a < a+1). In complete interval, o1(h-2) and o1(h+1) have opposite signs (3 steps apart).
            v1 = vid[(pos[h - 2], pos[h - 1])]
            v2 = vid[(pos[h + 1], pos[h + 2])]
            # Test if v1 == v2 is achievable (both True or both False)
            can_same = False
            with Cadical153(bootstrap_with=clauses + [[v1], [v2]]) as s:
                if s.solve():
                    can_same = True
            if not can_same:
                with Cadical153(bootstrap_with=clauses + [[-v1], [-v2]]) as s:
                    if s.solve():
                        can_same = True
            if not can_same:
                forced += 1
        dt = round(time.time() - t0, 2)
        row = dict(exp="local_hole_zigzag", R=R, holes=holes, sizes=sizes,
                   forced=forced, total=len(holes), sec=dt)
        log_row(row)
        print(f"  R={R:2d} (win len {2*R+1}, |W|~{sum(sizes)/len(sizes):.1f}): "
              f"forced={forced}/{len(holes)} [{dt}s]", flush=True)


# ---------------------------------------------------------------------------
# 2. Global macro-parity rigidity on sturm34 S_comp (level 1 & level 2 mod 4)
# ---------------------------------------------------------------------------

def run_global_mp():
    print("\n=== [2] Mission 2: Global Macro-Parity Rigidity on sturm34 S_comp ===", flush=True)

    # 2a. Level-1 S_comp without hole (max run = 3) for L = 32, 48, 64, 80, 96
    print("  -- 2a. Level-1 S_comp (no hole, max run = 3) on [65..64+L] --", flush=True)
    for L in [32, 48, 64, 80, 96]:
        t0 = time.time()
        W = [x for x in range(65, 65 + L) if sturm_is_comp(x)]
        max_run = 0
        cur = 0
        for x in range(65, 65 + L):
            if sturm_is_comp(x):
                cur += 1
                max_run = max(max_run, cur)
            else:
                cur = 0
        d, exc, mz1 = min_eo_and_z1_bsearch(W, check_z1=(L <= 80))
        dt = round(time.time() - t0, 2)
        row = dict(exp="sturm_level1_nohole", L=L, n=len(W), max_run=max_run,
                   min_eo_dev=d, cut_exc=exc, min_z1=mz1, sec=dt)
        log_row(row)
        print(f"    L={L:2d} |W|={len(W):2d} max_run={max_run}: "
              f"min_eo_dev={d:.2f} cut_exc={exc:.4f} min_z1={mz1} [{dt}s]", flush=True)

    # 2b. Level-1 WITH opponent's 1/12 hole added (making a solid run of length ~7)
    print("  -- 2b. Level-1 WITH opponent's 1/12 hole added (O_6 = [65..128]) --", flush=True)
    for label, start, hole_frac in [("A_O6_with_hole", 65, 0.5), ("B_O7half_with_hole", 129, 0.25)]:
        t0 = time.time()
        L = 64
        h0 = start + int(hole_frac * L)
        h1 = h0 + int(math.ceil(L * (2.0 ** (1.0 / 12.0) - 1.0)))
        W = [x for x in range(start, start + L) if sturm_is_comp(x) or (h0 <= x < h1)]
        d, exc, mz1 = min_eo_and_z1_bsearch(W, check_z1=True)
        dt = round(time.time() - t0, 2)
        row = dict(exp="sturm_level1_with_hole", label=label, L=L, n=len(W),
                   hole=[h0, h1], min_eo_dev=d, cut_exc=exc, min_z1=mz1, sec=dt)
        log_row(row)
        print(f"    {label:20s} |W|={len(W):2d} hole=[{h0},{h1}): "
              f"min_eo_dev={d:.2f} cut_exc={exc:.4f} min_z1={mz1} [{dt}s]", flush=True)

    # 2c. Level-2 subprogressions S_comp cap (3 mod 4) and (2 mod 4) (slope 4*theta mod 1)
    print("  -- 2c. Level-2 subprogressions S_comp cap (r mod 4), r in {2, 3} --", flush=True)
    for res_mod4 in [3, 2]:
        for Lsub in [32, 48, 64, 80]:
            t0 = time.time()
            # Map k in [1..Lsub] -> x = 64 + 4*k + res_mod4; work in chart coordinates k!
            W = [k for k in range(1, Lsub + 1) if sturm_is_comp(64 + 4 * k + res_mod4)]
            max_run = 0
            cur = 0
            for k in range(1, Lsub + 1):
                if sturm_is_comp(64 + 4 * k + res_mod4):
                    cur += 1
                    max_run = max(max_run, cur)
                else:
                    cur = 0
            d, exc, mz1 = min_eo_and_z1_bsearch(W, check_z1=(Lsub <= 64))
            dt = round(time.time() - t0, 2)
            row = dict(exp="sturm_level2_mod4", res_mod4=res_mod4, Lsub=Lsub, n=len(W),
                       max_run=max_run, min_eo_dev=d, cut_exc=exc, min_z1=mz1, sec=dt)
            log_row(row)
            print(f"    mod4={res_mod4} Lsub={Lsub:2d} |W|={len(W):2d} max_run={max_run}: "
                  f"min_eo_dev={d:.2f} cut_exc={exc:.4f} min_z1={mz1} [{dt}s]", flush=True)


# ---------------------------------------------------------------------------
# 3. Theorem R39 deterministic counts on sturm34 q=1 (A=(18,19), B=(11,12))
# ---------------------------------------------------------------------------

def run_r39_sturm():
    print("\n=== [3] Mission 2: Theorem R39 deterministic witness densities on sturm34 q=1 ===", flush=True)
    weyl_A_lb_nohole = (0.8 / 4.0) * (THETA / 2.0)
    weyl_A_lb_hole = ((0.8 - (2.0 - 2.0 ** (11.0 / 12.0))) / 4.0) * (THETA / 2.0)
    weyl_P_lb = (0.6 / 8.0) * (1.0 - 1.5 * THETA)
    print(f"  Weyl uniform lower bounds: |A*|/M >= {weyl_A_lb_nohole:.4f} (no hole) / "
          f"{weyl_A_lb_hole:.4f} (1/12 hole); min|P(a)|/M >= {weyl_P_lb:.4f}", flush=True)

    for team, f_X in [("A", 18), ("B", 11)]:
        for with_hole in [False, True]:
            for t in [8, 10, 12]:
                M = 1 << t
                # Chart coordinate i corresponds to x = f_X + i in N.
                # Minority octave [M, 2M] (with top 1/12 hole if with_hole), majority (2M, 4M]
                hole_lo = int(math.ceil(M * (2.0 ** (11.0 / 12.0)))) if with_hole else (2 * M + 1)
                W1 = set(i for i in range(M, hole_lo) if sturm_is_base(f_X + i))
                W2 = set(i for i in range(2 * M + 1, 4 * M + 1) if sturm_is_comp(f_X + i))
                stats = {}
                for r, e, base in [(0, 1, 3), (1, 0, 2)]:
                    for s in [0, 1]:
                        r_late = base + 4 * (1 - s)
                        r_early = base + 4 * s
                        A_star = [
                            a for a in W1
                            if a >= int(1.2 * M) and (a % 2 == r)
                            and (2 * a - e) in W2 and ((2 * a - e) % 8 == r_late)
                        ]
                        min_p = min(
                            sum(1 for b in range(2 * M + 1, 2 * M + a // 2 + 1)
                                if (b % 8 == r_early) and (b in W2) and ((2 * b - a) in W2))
                            for a in A_star
                        ) if A_star else 0
                        stats[f"r{r}_s{s}"] = dict(A_star_frac=round(len(A_star) / M, 4),
                                                   min_P_frac=round(min_p / M, 4))
                row = dict(exp="r39_sturm", team=team, f_X=f_X, with_hole=with_hole,
                           M=M, W1_frac=round(len(W1) / M, 4), W2_frac=round(len(W2) / M, 4),
                           stats=stats)
                log_row(row)
                tag = "hole" if with_hole else "nohl"
                summary = " ".join(f"{k}:A*={v['A_star_frac']:.4f},P={v['min_P_frac']:.4f}" for k, v in stats.items())
                print(f"  {team}(f={f_X:2d},{tag}) M={M:4d}: {summary}", flush=True)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("local_hole", "all"):
        run_local_hole()
    if mode in ("global_mp", "all"):
        run_global_mp()
    if mode in ("r39_sturm", "all"):
        run_r39_sturm()


if __name__ == "__main__":
    main()
