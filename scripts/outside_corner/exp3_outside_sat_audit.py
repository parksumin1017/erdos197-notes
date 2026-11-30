"""exp3_outside_sat_audit.py — Deep SAT obstruction audit BEYOND T1-T5 on all 26 families
(both teams A and B):
  Battery A: forall-pair SAT test (Observation 5: {2,3,4,6} + Sigma(C(f,g) cap [2,X]), X<=400, |C|<=240)
  Battery B: Fixed-anchor far-window [M, 4M] SAT test across charts d in {1,2,3,4} (M in {32..96}, |P|<=240)
  Battery C: Room-4 style Pi-first / W-H residue-class dyadic block test (q=4 at h=9,10; q=8 at h=10,11)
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


def battery_A_forall_pair(col, N, X, seed=197, n_each=5):
    """Test 3*n_each pairs (f, g) in team X across small/med/large s = f/(g-f)."""
    rng = random.Random(seed + X * 1000)
    pairs = []

    # 1. Small/low pairs (including smallest consecutive/near pairs)
    xs_low = [v for v in range(1, 200) if col[v] == X]
    found_low = 0
    for i in range(len(xs_low)):
        if found_low >= n_each:
            break
        f = xs_low[i]
        for j in range(i + 1, min(i + 6, len(xs_low))):
            g = xs_low[j]
            if f + 360 * (g - f) <= N:
                pairs.append(('low', f, g))
                found_low += 1
                break

    # 2. Medium s in [2, 30]
    tries = 0
    med_cnt = 0
    while med_cnt < n_each and tries < 2000:
        tries += 1
        q = rng.randint(1, 40)
        s = rng.uniform(2.0, 30.0)
        f = max(1, int(s * q))
        g = f + q
        if f + 360 * q <= N and col[f] == X and col[g] == X:
            pairs.append(('med', f, g))
            med_cnt += 1

    # 3. Large s in [40, 220]
    tries = 0
    hi_cnt = 0
    while hi_cnt < n_each and tries < 3000:
        tries += 1
        q = rng.randint(1, 80)
        s = rng.uniform(40.0, 220.0)
        f = max(1, int(s * q))
        g = f + q
        if f + 360 * q <= N and col[f] == X and col[g] == X:
            pairs.append(('large', f, g))
            hi_cnt += 1

    kill_2346 = 0
    kill_sat = 0
    sat_surv = 0
    cap_skip = 0
    for kind, f, g in pairs:
        q = g - f
        if all((f + q * k <= N and col[f + q * k] == X) for k in (2, 3, 4, 6)):
            kill_2346 += 1
            continue
        killed = False
        tested_any = False
        for Xmax in (60, 180, 360):
            if f + q * Xmax > N:
                Xmax = (N - f) // q
            P = [i for i in range(2, Xmax + 1) if col[f + q * i] == X]
            if len(P) > 150:
                P = P[:150]
            if len(P) < 4:
                continue
            tested_any = True
            sat, _, _ = C.solve_anchored(P, (0, 1))
            if not sat:
                kill_sat += 1
                killed = True
                break
            if len(P) >= 150:
                break
        if not killed:
            if tested_any:
                sat_surv += 1
            else:
                cap_skip += 1

    return dict(
        tested=len(pairs),
        kill_2346=kill_2346,
        kill_sat=kill_sat,
        total_unsat=kill_2346 + kill_sat,
        sat_surv=sat_surv,
    )


def battery_B_far_windows(col, N, X):
    """Fixed-anchor far windows [M, 4M] across charts d in {1, 2, 3, 4}."""
    total = 0
    unsat = 0
    by_d = {}
    for d in (1, 2, 3, 4):
        a = None
        for cand in range(1, 256):
            if cand + d <= N and col[cand] == X and col[cand + d] == X:
                a = cand
                break
        if a is None:
            by_d[f'd{d}'] = "no_anchor"
            continue
        d_tot = 0
        d_uns = 0
        for M in (32, 48, 64):
            hi = 4 * M
            if a + d * hi > N:
                continue
            P = [i for i in range(M, hi + 1) if col[a + d * i] == X]
            if len(P) > 155:
                P = P[:155]
            if len(P) < 8:
                continue
            d_tot += 1
            sat, _, _ = C.solve_anchored(P, (0, 1))
            if not sat:
                d_uns += 1
        total += d_tot
        unsat += d_uns
        by_d[f'd{d}'] = f"{d_uns}/{d_tot}"
    return dict(unsat=unsat, tested=total, by_d=by_d)


def battery_C_wh_residue(col, N, X):
    """Room 4 style Pi-first / W-H residue-class dyadic block test:
    Pi = X cap [1, 64] first, test X cap (r mod q) cap O_h for:
      (q=4, h=9), (q=8, h=10), (q=8, h=11) [chart N=128..256].
    """
    total = 0
    unsat = 0
    detail = {}
    for q, h in ((4, 9), (8, 10), (8, 11)):
        lo = (1 << h) + 1
        hi = 1 << (h + 1)
        if hi > N:
            continue
        qh_tot = 0
        qh_uns = 0
        for r in range(q):
            anc = [(v - r) // q for v in range(1, 65) if v % q == r and col[v] == X]
            if len(anc) < 2:
                continue
            v0 = lo + ((r - lo) % q)
            P = [(v - r) // q for v in range(v0, hi + 1, q) if col[v] == X]
            if len(P) < 8 or len(P) > 180:
                continue
            qh_tot += 1
            sat, _, _ = C.solve_anchored(P, tuple(anc))
            if not sat:
                qh_uns += 1
        total += qh_tot
        unsat += qh_uns
        detail[f'q{q}_h{h}'] = f"{qh_uns}/{qh_tot}"
    return dict(unsat=unsat, tested=total, detail=detail)


def main():
    H = 16  # N = 65,536 is plenty for pairs up to 400*q and h<=11; fast generation!
    N = 1 << H
    t0 = time.time()
    assert C.validate_sat_solver()
    catalog = C.build_catalog(H)

    results = []
    print(
        f"{'Name':22s} | {'Quad':11s} | {'A:∀pair':10s} | {'B:∀pair':10s} | "
        f"{'A:[M,4M]':9s} | {'B:[M,4M]':9s} | {'A:Π-WH':8s} | {'B:Π-WH':8s} | {'Verdict'}",
        flush=True,
    )
    print("-" * 125, flush=True)

    for name, quad, desc, col in catalog:
        ts = time.time()
        aA = battery_A_forall_pair(col, N, 0)
        aB = battery_A_forall_pair(col, N, 1)
        bA = battery_B_far_windows(col, N, 0)
        bB = battery_B_far_windows(col, N, 1)
        cA = battery_C_wh_residue(col, N, 0)
        cB = battery_C_wh_residue(col, N, 1)

        # Classify SAT survival
        A_hit = (aA['total_unsat'] > 0) or (bA['unsat'] > 0) or (cA['unsat'] > 0)
        B_hit = (aB['total_unsat'] > 0) or (bB['unsat'] > 0) or (cB['unsat'] > 0)
        A_all_pair = (aA['tested'] > 0 and aA['sat_surv'] == 0)
        B_all_pair = (aB['tested'] > 0 and aB['sat_surv'] == 0)
        if (bA['unsat'] == 0 and cA['unsat'] == 0 and aA['sat_surv'] > 0) and (
            bB['unsat'] == 0 and cB['unsat'] == 0 and aB['sat_surv'] > 0
        ):
            verdict = "BOTH-SURVIVE-ALL-SAT"
        elif (bA['unsat'] == 0 and cA['unsat'] == 0 and not A_all_pair) and (
            bB['unsat'] == 0 and cB['unsat'] == 0 and not B_all_pair
        ):
            verdict = "BOTH-PARTIAL-SURV"
        else:
            parts = []
            if A_all_pair or bA['unsat'] > 0 or cA['unsat'] > 0:
                parts.append(f"A-hit(P:{aA['total_unsat']}/{aA['tested']},W:{bA['unsat']},WH:{cA['unsat']})")
            else:
                parts.append("A-SURV")
            if B_all_pair or bB['unsat'] > 0 or cB['unsat'] > 0:
                parts.append(f"B-hit(P:{aB['total_unsat']}/{aB['tested']},W:{bB['unsat']},WH:{cB['unsat']})")
            else:
                parts.append("B-SURV")
            verdict = " ; ".join(parts)

        rec = dict(
            name=name,
            quad=quad,
            description=desc,
            A=dict(forall_pair=aA, far_win=bA, wh_res=cA),
            B=dict(forall_pair=aB, far_win=bB, wh_res=cB),
            verdict=verdict,
            elapsed_s=round(time.time() - ts, 2),
        )
        results.append(rec)
        print(
            f"{name:22s} | {quad:11s} | {aA['total_unsat']:2d}/{aA['tested']:2d}({aA['kill_2346']:2d}) | "
            f"{aB['total_unsat']:2d}/{aB['tested']:2d}({aB['kill_2346']:2d}) | "
            f"{bA['unsat']:2d}/{bA['tested']:2d}    | {bB['unsat']:2d}/{bB['tested']:2d}    | "
            f"{cA['unsat']:2d}/{cA['tested']:2d}   | {cB['unsat']:2d}/{cB['tested']:2d}   | {verdict} ({rec['elapsed_s']:.1f}s)",
            flush=True,
        )

    out_path = os.path.join(DATA_DIR, 'exp3_outside_sat_audit.json')
    with open(out_path, 'w') as fp:
        json.dump(results, fp, indent=2)
    print(f"\nSaved Experiment 3 results to {out_path} in {time.time() - t0:.1f}s", flush=True)


if __name__ == '__main__':
    main()
