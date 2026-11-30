"""exp4_heuristic_c_probe.py — Controlled matched-density ablation of Kasel notes/46 §5
Heuristic (c) (minority pair-sparsity, gap >= 3) at fixed densities rho = 0.50 and rho = 0.30:
  Sweeps structure from isolated gap>=3 -> gap 2 -> micro-clumps k=2,4,8,16 -> Bernoulli ->
  shrinking arcs -> macroscopic log-Sturmian arcs (w=0.05, 0.10, 0.20).
Measures: (1) max class-run ratio d<=16, (2) {2,3,4,6} & Sigma forall-pair kill rate,
(3) fixed-anchor [M, 4M] window UNSAT rate, (4) Pi-first raw & mod-4 dyadic UNSAT rate.
"""
import os
import sys
import math
import json
import time
import random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_colourings as C
import exp3_outside_sat_audit as E3

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')
os.makedirs(DATA_DIR, exist_ok=True)


def col_bernoulli(N, p, seed=197):
    rng = random.Random(seed)
    arr = bytearray(N + 1)
    for v in range(1, N + 1):
        arr[v] = 0 if rng.random() < p else 1
    return arr


def col_mixed_gap2_d030(N, seed=197):
    """Isolated points (no gap 1!) with gaps from {2, 4, 4} (avg 3.33 => density 0.30),
    violating axis (c) via gap 2 while matching sturm34 density ~0.30."""
    rng = random.Random(seed)
    arr = bytearray([1]) * (N + 1)
    arr[0] = 0
    x = 1
    while x <= N:
        arr[x] = 0
        x += rng.choice([2, 4, 4])
    return arr


def col_clump_at_density(N, k, rho):
    """Clumps of length k for A separated by Sturmian gaps to match density rho."""
    avg_gap = k * (1.0 - rho) / rho
    g_lo = max(1, int(math.floor(avg_gap)))
    slope = avg_gap - g_lo
    if slope < 1e-6 or slope > 1 - 1e-6:
        slope = C.BETA
    return C.col_clump_sparse(N, k, g_lo, slope=slope)


def col_clump_balanced(N, k):
    """Alternating runs of A and B of length {k, k+1} via Sturmian modulation (density 0.50)."""
    return C.col_clump_sturm_balanced(N, k, k + 1)


def raw_pi_first_test(col, N, X):
    """Test Pi = X cap [1, 64] first on raw windows X cap (M, 2M] for M in {128, 192, 256}
    (only if |P| <= 260)."""
    anc = tuple(v for v in range(1, 65) if col[v] == X)
    if len(anc) < 2:
        return dict(unsat=0, tested=0)
    uns = 0
    tot = 0
    for M in (96, 128, 160):
        if 2 * M > N:
            continue
        P = [v for v in range(M + 1, 2 * M + 1) if col[v] == X]
        if len(P) < 8 or len(P) > 175:
            continue
        tot += 1
        sat, _, _ = C.solve_anchored(P, anc)
        if not sat:
            uns += 1
    return dict(unsat=uns, tested=tot)


def main():
    H = 16
    N = 1 << H
    t0 = time.time()
    assert C.validate_sat_solver()

    suite = [
        # --- Group 1: Matched density rho ~ 0.30 (same as INSIDE corner sturm34!) ---
        ("d30_sturm34_IN", 0.30, "gap {3,4} stationary Sturmian (INSIDE c✓)"),
        ("d30_gap2_mix", 0.30, "gap {2,4,4} random (gap 2 only, c✗)"),
        ("d30_bernoulli", 0.30, "i.i.d. Bernoulli(0.30) (gap 1, c✗)"),
        ("d30_clump2", 0.30, "clumps k=2, Sturmian gaps (gap 1, c✗)"),
        ("d30_clump4", 0.30, "clumps k=4, Sturmian gaps (gap 1, c✗)"),
        ("d30_clump8", 0.30, "clumps k=8, Sturmian gaps (gap 1, c✗)"),
        ("d30_clump16", 0.30, "clumps k=16, Sturmian gaps (gap 1, c✗)"),
        ("d30_shrink_t", 0.30, "shrinking arcs m(t)=t, rho=0.30 (macro Θ(2^t/t))"),
        ("d30_macro_w006", 0.30, "log-Sturmian arcs w~0.06, rho=0.30"),
        ("d30_macro_w012", 0.30, "log-Sturmian arcs w~0.12, rho=0.30"),
        ("d30_macro_w022", 0.30, "log-Sturmian arcs w~0.22, rho=0.30"),

        # --- Group 2: Matched density rho ~ 0.50 (balanced outside-corner!) ---
        ("d50_bernoulli", 0.50, "i.i.d. Bernoulli(0.50) (gap 1, c✗)"),
        ("d50_clump2", 0.50, "balanced Sturmian clumps k={2,3}"),
        ("d50_clump4", 0.50, "balanced Sturmian clumps k={4,5}"),
        ("d50_clump8", 0.50, "balanced Sturmian clumps k={8,9}"),
        ("d50_clump16", 0.50, "balanced Sturmian clumps k={16,17}"),
        ("d50_shrink_t", 0.50, "shrinking arcs m(t)=t, rho=0.50"),
        ("d50_macro_w005", 0.50, "log-Sturmian arcs w~0.05, rho=0.50"),
        ("d50_macro_w010", 0.50, "log-Sturmian arcs w~0.10, rho=0.50"),
        ("d50_macro_w020", 0.50, "log-Sturmian arcs w~0.20, rho=0.50"),
    ]

    makers = {
        "d30_sturm34_IN": lambda: C.col_beatty_stationary(N, 3.0 + C.BETA),
        "d30_gap2_mix": lambda: col_mixed_gap2_d030(N),
        "d30_bernoulli": lambda: col_bernoulli(N, 0.30, seed=301),
        "d30_clump2": lambda: col_clump_at_density(N, 2, 0.30),
        "d30_clump4": lambda: col_clump_at_density(N, 4, 0.30),
        "d30_clump8": lambda: col_clump_at_density(N, 8, 0.30),
        "d30_clump16": lambda: col_clump_at_density(N, 16, 0.30),
        "d30_shrink_t": lambda: C.col_shrinking_arc(N, rho=0.30, freq_mode='linear'),
        "d30_macro_w006": lambda: C.col_log_sturmian(N, 0.05, 0.08, asym_ratio=0.30),
        "d30_macro_w012": lambda: C.col_log_sturmian(N, 0.10, 0.15, asym_ratio=0.30),
        "d30_macro_w022": lambda: C.col_log_sturmian(N, 0.18, 0.27, asym_ratio=0.30),

        "d50_bernoulli": lambda: col_bernoulli(N, 0.50, seed=501),
        "d50_clump2": lambda: col_clump_balanced(N, 2),
        "d50_clump4": lambda: col_clump_balanced(N, 4),
        "d50_clump8": lambda: col_clump_balanced(N, 8),
        "d50_clump16": lambda: col_clump_balanced(N, 16),
        "d50_shrink_t": lambda: C.col_shrinking_arc(N, rho=0.50, freq_mode='linear'),
        "d50_macro_w005": lambda: C.col_log_sturmian(N, 0.04, 0.065, asym_ratio=0.50),
        "d50_macro_w010": lambda: C.col_log_sturmian(N, 0.08, 0.13, asym_ratio=0.50),
        "d50_macro_w020": lambda: C.col_log_sturmian(N, 0.16, 0.25, asym_ratio=0.50),
    }

    print(
        f"{'Name':18s} | {'rho':4s} | {'A:∀pair(2346)':13s} | {'B:∀pair(2346)':13s} | "
        f"{'A:[M,4M]':8s} | {'B:[M,4M]':8s} | {'A:Πraw':6s} | {'B:Πraw':6s} | {'A:Π-WH':6s} | {'B:Π-WH':6s}",
        flush=True,
    )
    print("-" * 115, flush=True)

    results = []
    for name, rho, desc in suite:
        col = makers[name]()
        aA = E3.battery_A_forall_pair(col, N, 0)
        aB = E3.battery_A_forall_pair(col, N, 1)
        bA = E3.battery_B_far_windows(col, N, 0)
        bB = E3.battery_B_far_windows(col, N, 1)
        rA = raw_pi_first_test(col, N, 0)
        rB = raw_pi_first_test(col, N, 1)
        cA = E3.battery_C_wh_residue(col, N, 0)
        cB = E3.battery_C_wh_residue(col, N, 1)

        rec = dict(
            name=name, rho=rho, desc=desc,
            A=dict(forall_pair=aA, far_win=bA, pi_raw=rA, wh_res=cA),
            B=dict(forall_pair=aB, far_win=bB, pi_raw=rB, wh_res=cB),
        )
        results.append(rec)
        print(
            f"{name:18s} | {rho:4.2f} | {aA['total_unsat']:2d}/{aA['tested']:2d} ({aA['kill_2346']:2d})   | "
            f"{aB['total_unsat']:2d}/{aB['tested']:2d} ({aB['kill_2346']:2d})   | "
            f"{bA['unsat']:2d}/{bA['tested']:2d}   | {bB['unsat']:2d}/{bB['tested']:2d}   | "
            f"{rA['unsat']:2d}/{rA['tested']:2d}  | {rB['unsat']:2d}/{rB['tested']:2d}  | "
            f"{cA['unsat']:2d}/{cA['tested']:2d}  | {cB['unsat']:2d}/{cB['tested']:2d}",
            flush=True,
        )

    out_path = os.path.join(DATA_DIR, 'exp4_heuristic_c_probe.json')
    with open(out_path, 'w') as fp:
        json.dump(results, fp, indent=2)
    print(f"\nSaved Experiment 4 results to {out_path} in {time.time() - t0:.1f}s", flush=True)


if __name__ == '__main__':
    main()
