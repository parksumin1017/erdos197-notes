"""exp6_stress_survivors.py — Heavy stress test on the BOTH-SURVIVE-ALL-SAT outside-the-corner
candidates found in Experiment 3:
  1. Larger 2-octave windows [M, 4M] at M = 80, 100, 128 (|P| up to 240)
  2. 3-octave windows [M, 8M] at M = 32, 48, 64 (allowing depth-3 doubling chains!)
  3. Multi-reflector Pi = X cap [1, 128] first on raw (256, 512] and residue classes q=4, h=10
  4. Independent verification of every SAT witness linear ordering!
"""
import os
import sys
import json
import time
import random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_colourings as C

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')
os.makedirs(DATA_DIR, exist_ok=True)


def stress_family(name, col, N):
    res = {}
    for X, Xn in ((0, 'A'), (1, 'B')):
        # Find smallest anchor pair a, a+1 (or d=2)
        d = 1
        a = next((v for v in range(1, 200) if col[v] == X and col[v + 1] == X), None)
        if a is None:
            d = 2
            a = next((v for v in range(1, 200) if col[v] == X and col[v + 2] == X), None)
        if a is None:
            continue

        # 1. Large 2-octave [M, 4M] for M in (80, 100, 128) across d in (1, 2)
        w2_uns = 0
        w2_tot = 0
        for dd in (1, 2):
            aa = next((v for v in range(1, 256) if col[v] == X and col[v + dd] == X), None)
            if aa is None:
                continue
            for M in (80, 100, 128):
                if aa + dd * 4 * M > N:
                    continue
                P = [i for i in range(M, 4 * M + 1) if col[aa + dd * i] == X]
                if len(P) > 220:
                    P = P[:220]
                if len(P) < 10:
                    continue
                w2_tot += 1
                sat, _, order = C.solve_anchored(P, (0, 1))
                if sat:
                    ok, msg = C.verify_order(order, (0, 1))
                    assert ok, f"Order check failed: {msg}"
                else:
                    w2_uns += 1

        # 2. 3-octave [M, 8M] for M in (24, 32, 48, 64)
        w3_uns = 0
        w3_tot = 0
        for dd in (1, 2):
            aa = next((v for v in range(1, 256) if col[v] == X and col[v + dd] == X), None)
            if aa is None:
                continue
            for M in (24, 32, 48, 64):
                if aa + dd * 8 * M > N:
                    continue
                P = [i for i in range(M, 8 * M + 1) if col[aa + dd * i] == X]
                if len(P) > 220:
                    P = P[:220]
                if len(P) < 10:
                    continue
                w3_tot += 1
                sat, _, order = C.solve_anchored(P, (0, 1))
                if sat:
                    ok, msg = C.verify_order(order, (0, 1))
                    assert ok, f"Order check failed: {msg}"
                else:
                    w3_uns += 1

        # 3. Heavy Pi = X cap [1, 128] first on raw (256, 512] and q=4, h=10 (N=256 chart!)
        anc_raw = tuple(v for v in range(1, 129) if col[v] == X)
        P_raw = [v for v in range(257, 513) if col[v] == X]
        if len(P_raw) <= 220 and len(anc_raw) >= 2:
            sat_raw, _, ord_raw = C.solve_anchored(P_raw, anc_raw)
            if sat_raw:
                assert C.verify_order(ord_raw, anc_raw)[0]
            pi_raw = 'SAT' if sat_raw else 'UNSAT'
        else:
            pi_raw = f'SKIP({len(P_raw)})'

        wh_uns = 0
        wh_tot = 0
        for r in range(4):
            anc_r = tuple((v - r) // 4 for v in range(1, 129) if v % 4 == r and col[v] == X)
            if len(anc_r) < 2:
                continue
            lo, hi = 1025, 2048
            v0 = lo + ((r - lo) % 4)
            P_r = [(v - r) // 4 for v in range(v0, hi + 1, 4) if col[v] == X]
            if len(P_r) > 220 or len(P_r) < 10:
                continue
            wh_tot += 1
            sat_r, _, ord_r = C.solve_anchored(P_r, anc_r)
            if sat_r:
                assert C.verify_order(ord_r, anc_r)[0]
            else:
                wh_uns += 1

        res[Xn] = dict(
            w2_big=f"{w2_uns}/{w2_tot}",
            w3_oct=f"{w3_uns}/{w3_tot}",
            pi128_raw=pi_raw,
            pi128_q4h10=f"{wh_uns}/{wh_tot}",
        )
    return res


def main():
    H = 16
    N = 1 << H
    t0 = time.time()
    assert C.validate_sat_solver()

    # Load Exp 3 results if present to pick all BOTH-SURVIVE + notable candidates
    e3_path = os.path.join(DATA_DIR, 'exp3_outside_sat_audit.json')
    cat = {nm: col for nm, _, _, col in C.build_catalog(H)}
    # Also add Bernoulli(0.50) and clump4_bal for comparison
    rng = random.Random(501)
    cat['d50_bernoulli'] = bytearray([0] + [0 if rng.random() < 0.5 else 1 for _ in range(N)])
    cat['d50_clump4_bal'] = C.col_clump_sturm_balanced(N, 4, 5)
    cat['d50_clump8_bal'] = C.col_clump_sturm_balanced(N, 8, 9)
    cat['d50_clump16_bal'] = C.col_clump_sturm_balanced(N, 16, 17)
    # Exact half-circle Kronecker colourings: A = {x : {x*alpha} < 0.5}
    for tag, alpha in [('kron_invphi', 1.0 / C.PHI), ('kron_sqrt2', (2.0 ** 0.5) - 1.0), ('kron_021', 1.0 / (4.0 + 2 * C.BETA))]:
        arr = bytearray(N + 1)
        for v in range(1, N + 1):
            arr[v] = 0 if ((v * alpha) % 1.0) < 0.5 else 1
        cat[tag] = arr

    targets = []
    if os.path.exists(e3_path):
        e3 = json.load(open(e3_path))
        for r in e3:
            if 'SURV' in r['verdict']:
                targets.append(r['name'])
    for extra in ('q1_clump2_bal', 'q1_clump3_bal', 'd50_clump4_bal', 'd50_clump8_bal', 'd50_clump16_bal',
                  'kron_invphi', 'kron_sqrt2', 'kron_021',
                  'q1_rudin_shapiro', 'q1_thue_morse', 'q1_shrink_arc_bal', 'q1_log_sturm_bal',
                  'd50_bernoulli', 'ctrl_sturm34_tc', 'ctrl_theta_ph0'):
        if extra not in targets and extra in cat:
            targets.append(extra)

    out = {}
    print(f"{'Name':22s} | {'A:2oct':7s} {'A:3oct':7s} {'A:Π128':9s} {'A:q4h10':7s} | {'B:2oct':7s} {'B:3oct':7s} {'B:Π128':9s} {'B:q4h10':7s}", flush=True)
    print("-" * 105, flush=True)
    for nm in targets:
        ts = time.time()
        r = stress_family(nm, cat[nm], N)
        out[nm] = r
        rA, rB = r.get('A', {}), r.get('B', {})
        print(
            f"{nm:22s} | {rA.get('w2_big','-'):7s} {rA.get('w3_oct','-'):7s} {rA.get('pi128_raw','-'):9s} {rA.get('pi128_q4h10','-'):7s} | "
            f"{rB.get('w2_big','-'):7s} {rB.get('w3_oct','-'):7s} {rB.get('pi128_raw','-'):9s} {rB.get('pi128_q4h10','-'):7s} ({time.time()-ts:.1f}s)",
            flush=True,
        )

    out_path = os.path.join(DATA_DIR, 'exp6_stress_survivors.json')
    with open(out_path, 'w') as fp:
        json.dump(out, fp, indent=2)
    print(f"\nSaved Experiment 6 to {out_path} in {time.time() - t0:.1f}s", flush=True)


if __name__ == '__main__':
    main()
