#!/usr/bin/env python3
"""
e62_entropy_container.py — Round 18 (Mission 0 + Mission 1)

Reproduces:
  1. r36_fix: Mission 0 tightening of R36 (period-48 hole alignment + seam drop {2M+1, 2M+2}).
  2. dp_entropy: Exact bitmask DP counting of #(3-AP-free orders) and #(Sigma-valid orders)
     on complete intervals [1..n], Bern(p) subsets, and [M, 4M] anchor windows.
  3. rigidity: Adversarial SAT macro-parity separation (min_eo_dev, cut_exc, min_z1),
     sampled mod-4 & Zigzag o1/o2 metrics on [M, 2M] (M=16..64), p=0.50 sandwich witness,
     and cut-forbidden pattern (ABBA, 7-point A_AAABB_B, 3-zone hybrid) checks.
  4. r39_check: Numerical verification of Theorem R39 witness densities (|A*_s|/M, min|P(a)|/M)
     on W_dom(M) for M=256, 1024, 4096.

Usage:
  python3 code/e62_entropy_container.py [r36_fix|dp_entropy|rigidity|r39_check|all]
"""

import json
import math
import os
import random
import sys
import time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(os.path.dirname(HERE), "data", "e62_entropy_container.jsonl")


def log_row(row):
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    with open(DATA_PATH, "a") as f:
        f.write(json.dumps(row) + "\n")


# ---------------------------------------------------------------------------
# SAT utilities (3-AP-free orders & Sigma(W) with anchors {0, 1})
# ---------------------------------------------------------------------------

def build_apfree_cnf(W, anchors=False):
    """Exact CNF for 3-AP-free linear orders on sorted list W.
    If anchors=True, also enforces Anchor-0 (2a < a) and Anchor-1 (2a-1 < a).
    """
    n = len(W)
    vid = {}
    nxt = 1
    for i in range(n):
        for j in range(i + 1, n):
            vid[(i, j)] = nxt
            nxt += 1

    def lt(i, j):
        return vid[(i, j)] if i < j else -vid[(j, i)]

    clauses = []
    # Transitivity
    for i in range(n):
        for j in range(n):
            if j == i:
                continue
            for k in range(n):
                if k == i or k == j:
                    continue
                clauses.append([-lt(i, j), -lt(j, k), lt(i, k)])

    pos = {x: i for i, x in enumerate(W)}
    # 3-AP-free
    for i in range(n):
        for k in range(i + 1, n):
            s = W[i] + W[k]
            if (s & 1) == 0:
                j = pos.get(s >> 1)
                if j is not None:
                    clauses.append([-lt(i, j), -lt(j, k)])
                    clauses.append([-lt(k, j), -lt(j, i)])

    if anchors:
        for i, a in enumerate(W):
            j0 = pos.get(2 * a)
            if j0 is not None:
                clauses.append([lt(j0, i)])
            j1 = pos.get(2 * a - 1)
            if j1 is not None:
                clauses.append([lt(j1, i)])

    return clauses, vid, nxt - 1


def extract_order(W, model, vid):
    n = len(W)

    def lt_val(i, j):
        if i < j:
            return model[vid[(i, j)] - 1] > 0
        return model[vid[(j, i)] - 1] < 0

    ranks = []
    for i in range(n):
        r = sum(1 for j in range(n) if j != i and lt_val(j, i))
        ranks.append((r, W[i]))
    ranks.sort()
    return [x for _, x in ranks]


def order_metrics(order):
    n = len(order)
    half = n // 2
    e1 = sum(1 for x in order[:half] if (x & 1) == 0)
    eo_bias = abs(e1 / half - 0.5) if half > 0 else 0.0

    tot_e = sum(1 for x in order if (x & 1) == 0)
    tot_o = n - tot_e
    best_exc = n
    pe = po = 0
    for k in range(n + 1):
        best_exc = min(best_exc, po + (tot_e - pe), pe + (tot_o - po))
        if k < n:
            if (order[k] & 1) == 0:
                pe += 1
            else:
                po += 1
    cut_exc = best_exc / n if n > 0 else 0.0

    def sub_cut_exc(seq, mod_val, r0):
        m = len(seq)
        if m == 0:
            return 0.0
        t0 = sum(1 for x in seq if x % mod_val == r0)
        t1 = m - t0
        best = m
        p0 = p1 = 0
        for k in range(m + 1):
            best = min(best, p1 + (t0 - p0), p0 + (t1 - p1))
            if k < m:
                if seq[k] % mod_val == r0:
                    p0 += 1
                else:
                    p1 += 1
        return best / m

    evens = [x for x in order if (x & 1) == 0]
    odds = [x for x in order if (x & 1) == 1]
    m4_e_exc = sub_cut_exc(evens, 4, 0)
    m4_o_exc = sub_cut_exc(odds, 4, 1)

    pos_idx = {x: idx for idx, x in enumerate(order)}
    Wset = set(order)
    z1_pairs = [(x, x + 1) for x in Wset if (x + 1) in Wset]
    if z1_pairs:
        a0 = sum(1 for x, y in z1_pairs if (pos_idx[x] < pos_idx[y]) == ((x & 1) == 0))
        z1 = max(a0, len(z1_pairs) - a0) / len(z1_pairs)
    else:
        z1 = None

    def z2_score(pairs, r0):
        if not pairs:
            return None
        a0 = sum(1 for x, y in pairs if (pos_idx[x] < pos_idx[y]) == (x % 4 == r0))
        return max(a0, len(pairs) - a0) / len(pairs)

    z2e = z2_score([(x, x + 2) for x in Wset if (x & 1) == 0 and (x + 2) in Wset], 0)
    z2o = z2_score([(x, x + 2) for x in Wset if (x & 1) == 1 and (x + 2) in Wset], 1)

    return dict(
        n=n,
        eo_bias=round(eo_bias, 4),
        cut_exc=round(cut_exc, 4),
        m4_e_exc=round(m4_e_exc, 4),
        m4_o_exc=round(m4_o_exc, 4),
        z1=round(z1, 4) if z1 is not None else None,
        z2e=round(z2e, 4) if z2e is not None else None,
        z2o=round(z2o, 4) if z2o is not None else None,
    )


def min_eo_and_z1_bsearch(W, check_z1=True):
    """Adversarial SAT lower bounds on interior parity bias |f_EO - 0.5| and Zigzag o1 agreement."""
    lo_x = W[0] + 0.2 * (W[-1] - W[0])
    hi_x = W[0] + 0.8 * (W[-1] - W[0])
    ev = [i for i, x in enumerate(W) if lo_x <= x <= hi_x and (x & 1) == 0]
    od = [i for i, x in enumerate(W) if lo_x <= x <= hi_x and (x & 1) == 1]
    clauses, vid, top = build_apfree_cnf(W, anchors=False)
    lits = [vid[(i, j)] if i < j else -vid[(j, i)] for i in ev for j in od]
    total = len(lits)
    if total == 0:
        return 0.0, 0.0, None

    grid = [round(0.05 * k, 2) for k in range(1, 11)]
    lo, hi = 0, len(grid) - 1
    ans_d = 0.5
    ans_exc = 0.0
    while lo <= hi:
        mid = (lo + hi) // 2
        d = grid[mid]
        lb = int((0.5 - d) * total)
        ub = int((0.5 + d) * total)
        c1 = CardEnc.atleast(lits=lits, bound=lb, top_id=top, encoding=EncType.totalizer)
        t2 = max(top, c1.nv)
        c2 = CardEnc.atmost(lits=lits, bound=ub, top_id=t2, encoding=EncType.totalizer)
        with Cadical153(bootstrap_with=clauses + c1.clauses + c2.clauses) as s:
            if s.solve():
                ans_d = d
                order = extract_order(W, s.get_model(), vid)
                ans_exc = order_metrics(order)["cut_exc"]
                hi = mid - 1
            else:
                lo = mid + 1

    min_z1 = None
    if check_z1:
        pos = {x: i for i, x in enumerate(W)}
        zlits = []
        for x in W:
            if (x + 1) in pos:
                i, j = pos[x], pos[x + 1]
                # Even-first polarity: x < x+1 iff x even
                lit = vid[(i, j)] if (x & 1) == 0 else -vid[(i, j)]
                zlits.append(lit)
        ztot = len(zlits)
        if ztot > 0:
            zgrid = [round(0.5 + 0.05 * k, 2) for k in range(1, 11)]
            zlo, zhi = 0, len(zgrid) - 1
            min_z1 = 1.0
            while zlo <= zhi:
                mid = (zlo + zhi) // 2
                zg = zgrid[mid]
                lb = int((1.0 - zg) * ztot)
                ub = int(zg * ztot)
                c1 = CardEnc.atleast(lits=zlits, bound=lb, top_id=top, encoding=EncType.totalizer)
                t2 = max(top, c1.nv)
                c2 = CardEnc.atmost(lits=zlits, bound=ub, top_id=t2, encoding=EncType.totalizer)
                with Cadical153(bootstrap_with=clauses + c1.clauses + c2.clauses) as s:
                    if s.solve():
                        min_z1 = zg
                        zhi = mid - 1
                    else:
                        zlo = mid + 1

    return ans_d, ans_exc, min_z1


# ---------------------------------------------------------------------------
# 1. Mission 0: R36 micro-gap sealing (period-48 + seam drop {2M+1, 2M+2})
# ---------------------------------------------------------------------------

def run_r36_fix():
    print("=== [1] Mission 0: R36 period-48 alignment + seam-sealed dom_mM_hole ===", flush=True)
    # Verify period-48 hole phase for eps = 1/12: phi_t = (t // 2) * (1/12) mod 1 (or team-specific)
    # In export/theoremC.py: phi_A(t) = (((t - 7) // 2) / 12) % 1 (A-minority = odd t >= 7,
    # Wait: in e60 / theoremC: idx = t // 2 for each parity; period of t is 2 * 12 = 24,
    # and if we also fix t mod 2 (team parity) and hole alignment, period is 24 (and 48 fixes t mod 48).
    # Verify exact phi_t = ((t // 2) % 12) / 12 for A (odd t) and B (even t):
    for team, parity in [("A_min_odd_t", 1), ("B_min_even_t", 0)]:
        # Find residue class t0 mod 24 with top hole phi_t = 11/12
        matches = [t for t in range(1, 49) if t % 2 == parity and ((t // 2) % 12) == 11]
        print(f"  {team}: top-hole phi=11/12 at t mod 24 in {[t % 24 for t in matches[:1]]} (examples: {matches})", flush=True)

    p1, p2 = 0.285, 0.713
    n_trials = 30
    for M in [16, 24, 32, 48]:
        t0 = time.time()
        hole_lo = int(math.ceil(M * (2.0 ** (11.0 / 12.0))))
        unsat = 0
        for trial in range(n_trials):
            rng = random.Random(62000 + M * 100 + trial)
            W1 = [x for x in range(M, hole_lo) if rng.random() < p1]
            # Seam-sealed: drop {2M+1, 2M+2} so distance from 2^{t+1}+1+U_{t+1} is >= 50
            W2 = [x for x in range(2 * M + 3, 4 * M + 1) if rng.random() < p2]
            W = W1 + W2
            clauses, _, _ = build_apfree_cnf(W, anchors=True)
            with Cadical153(bootstrap_with=clauses) as s:
                if not s.solve():
                    unsat += 1
        dt = round(time.time() - t0, 2)
        row = dict(exp="r36_seam_sealed", M=M, hole_lo=hole_lo, seam_drop=[2*M+1, 2*M+2],
                   p1=p1, p2=p2, trials=n_trials, unsat=unsat, frac=round(unsat / n_trials, 4), sec=dt)
        log_row(row)
        print(f"  seam-sealed dom_mM_hole M={M:2d} (hole=[{hole_lo},{2*M}], drop {{{2*M+1},{2*M+2}}}): "
              f"{unsat}/{n_trials} UNSAT ({100*unsat/n_trials:.1f}%) [{dt}s]", flush=True)


# ---------------------------------------------------------------------------
# 2. Mission 1.1: Exact Bitmask DP counting of 3-AP-free & Sigma-valid orders
# ---------------------------------------------------------------------------

def count_orders_dp(W, anchors=False):
    """Exact count of 3-AP-free (and optionally anchor-constrained) linear orders of W
    using top-down bitmask DP (valid for |W| <= 24).
    """
    n = len(W)
    pos = {x: i for i, x in enumerate(W)}
    # For each element v, list of pairs (u, w) with u < v < w and u + w = 2v (3-AP midpoint)
    # Wait: placing x next (when `placed` is the bitmask of already-placed elements):
    # (1) 3-AP check: x cannot be the 3rd element of a 3-AP whose first two are in `placed`!
    #     Specifically, if a, b in `placed` and 2b - a = x? No: the order of a and b matters!
    #     WAIT! A simpler exact condition: when placing x, x CANNOT complete a monotone 3-AP
    #     a < b < x! That requires knowing whether a < b!
    #     Instead, check when placing the MIDDLE element b? No: b is placed AFTER a and BEFORE c!
    #     Wait: if we place elements in order, when placing `c`, `a < b < c` was violated iff
    #     at the moment `b` was placed, `a` was ALREADY placed and `c` was NOT YET placed!!
    #     YES!! When placing `b` (middle of 3-AP (a, b, c) with a + c = 2b):
    #     `a` placed and `c` unplaced ==> forbidden!
    #     `c` placed and `a` unplaced ==> forbidden!
    #     Equivalently: when placing `b`, for EVERY 3-AP (a, b, c) with midpoint `b`,
    #     `a` and `c` MUST either BOTH be in `placed` or NEITHER be in `placed`!!
    #     THAT DEPENDS ONLY ON THE BITMASK `placed` (ZERO HISTORY DEPENDENCE)!!
    ap_pairs = [[] for _ in range(n)]
    for i in range(n):
        for k in range(i + 1, n):
            s = W[i] + W[k]
            if (s & 1) == 0:
                j = pos.get(s >> 1)
                if j is not None:
                    ap_pairs[j].append((1 << i, 1 << k))

    # Anchor constraints: 2a < a and 2a-1 < a mean `req_before[a]` must be a subset of `placed`
    req_before = [0] * n
    if anchors:
        for i, a in enumerate(W):
            j0 = pos.get(2 * a)
            if j0 is not None:
                req_before[i] |= (1 << j0)
            j1 = pos.get(2 * a - 1)
            if j1 is not None:
                req_before[i] |= (1 << j1)

    full = (1 << n) - 1
    memo = {full: 1}

    def dfs(mask):
        res = memo.get(mask)
        if res is not None:
            return res
        rem = full ^ mask
        total = 0
        while rem:
            bit = rem & -rem
            v = bit.bit_length() - 1
            rem ^= bit
            if (mask & req_before[v]) != req_before[v]:
                continue
            ok = True
            for bi, bk in ap_pairs[v]:
                # Forbidden if exactly one of bi, bk is in mask
                if bool(mask & bi) != bool(mask & bk):
                    ok = False
                    break
            if ok:
                total += dfs(mask | bit)
        memo[mask] = total
        return total

    return dfs(0)


def run_dp_entropy():
    print("\n=== [2] Mission 1.1: Exact Bitmask DP Entropy Scaling ===", flush=True)
    # 2a. Complete interval [1..n], n=4..24 (step 2)
    print("  -- Complete interval [1..n] --", flush=True)
    for n in range(4, 25, 2):
        t0 = time.time()
        W = list(range(1, n + 1))
        cnt = count_orders_dp(W, anchors=False)
        rate = math.log2(cnt) / n
        fact_rate = math.lgamma(n + 1) / (math.log(2) * n)
        dt = round(time.time() - t0, 3)
        row = dict(exp="dp_complete", n=n, count=cnt, log2_per_n=round(rate, 4),
                   log2_fact_per_n=round(fact_rate, 4), sec=dt)
        log_row(row)
        print(f"    [1..{n:2d}]: count={cnt:12d}  log2(cnt)/n={rate:.4f}  log2(n!)/n={fact_rate:.4f}  [{dt}s]", flush=True)

    # 2b. Random Bern(p) subsets conditioned on fixed |W| in {10, 14, 18}
    print("  -- Bern(p) on [1..L] with |W|=n fixed (5 trials each) --", flush=True)
    for p in [1.0, 0.85, 0.713, 0.60, 0.50, 0.35]:
        for n in [10, 14, 18]:
            if p < 0.65 and n == 18:
                continue  # sparse n=18 has more reachable masks
            L = max(n, int(round(n / p)))
            rates = []
            trials = 1 if p == 1.0 else 5
            for tr in range(trials):
                rng = random.Random(62100 + int(p * 1000) * 10 + n * 7 + tr)
                W = sorted(rng.sample(range(1, L + 1), n))
                cnt = count_orders_dp(W, anchors=False)
                rates.append(math.log2(cnt) / n)
            avg_r = sum(rates) / len(rates)
            row = dict(exp="dp_bern", p=p, n=n, L=L, trials=trials,
                       avg_log2_per_n=round(avg_r, 4), rates=[round(x, 4) for x in rates])
            log_row(row)
            print(f"    p={p:.3f} n={n:2d} (L={L:2d}): avg log2(cnt)/n = {avg_r:.4f}  (trials={[round(x,3) for x in rates]})", flush=True)

    # 2c. [M, 4M] anchor survival: #(AP-free) vs #(Sigma-valid)
    print("  -- [M, 4M] Anchor survival (#Sigma / #AP-free vs 2^{-#edges}) --", flush=True)
    for model_name, p1, p2, M in [("W_dom", 0.285, 0.713, 10), ("W_dom", 0.285, 0.713, 12), ("bern50", 0.50, 0.50, 10)]:
        for tr in range(5):
            rng = random.Random(62200 + M * 50 + int(p1 * 1000) + tr)
            W1 = [x for x in range(M, 2 * M + 1) if rng.random() < p1]
            W2 = [x for x in range(2 * M + 1, 4 * M + 1) if rng.random() < p2]
            W = W1 + W2
            if len(W) > 20 or len(W) < 10:
                continue
            Wset = set(W)
            a0 = sum(1 for a in W if (2 * a) in Wset)
            a1 = sum(1 for a in W if (2 * a - 1) in Wset)
            c_ap = count_orders_dp(W, anchors=False)
            c_sig = count_orders_dp(W, anchors=True)
            surv = c_sig / c_ap if c_ap > 0 else 0.0
            naive = 2.0 ** (-(a0 + a1))
            row = dict(exp="dp_anchor_surv", model=model_name, M=M, trial=tr, n=len(W),
                       a0=a0, a1=a1, c_ap=c_ap, c_sig=c_sig, surv=surv, naive_2pow=naive)
            log_row(row)
            print(f"    {model_name:6s} M={M:2d} tr={tr} |W|={len(W):2d} (a0={a0},a1={a1}): "
                  f"AP={c_ap:10d} -> Sig={c_sig:7d} (surv={surv:.2e} vs 2^-{a0+a1}={naive:.2e})", flush=True)


# ---------------------------------------------------------------------------
# 3. Mission 1.1-1.2: Macro-parity / mod-4 / Zigzag rigidity & cut lemmas
# ---------------------------------------------------------------------------

def run_rigidity():
    print("\n=== [3] Mission 1.1-1.2: Macro-Parity, Mod-4, Zigzag Rigidity & Cut Checks ===", flush=True)

    # 3a. Sampled SAT solutions on Bern(p) on [M, 2M], M=16,24,32,48,64
    print("  -- 3a. Unconstrained SAT order metrics on Bern(p) on [M, 2M] (5 seeds each) --", flush=True)
    for p in [0.713, 0.50]:
        for M in [16, 24, 32, 48, 64]:
            res = []
            for seed in range(5):
                rng = random.Random(int(p * 10000) + M * 100 + seed)
                W = [x for x in range(M, 2 * M + 1) if rng.random() < p]
                clauses, vid, _ = build_apfree_cnf(W, anchors=False)
                with Cadical153(bootstrap_with=clauses) as s:
                    assert s.solve()
                    order = extract_order(W, s.get_model(), vid)
                    res.append(order_metrics(order))

            def avg(k):
                vals = [r[k] for r in res if r[k] is not None]
                return round(sum(vals) / len(vals), 4) if vals else None

            row = dict(exp="sampled_metrics", p=p, M=M, avg_n=avg("n"), eo_bias=avg("eo_bias"),
                       cut_exc=avg("cut_exc"), m4_e_exc=avg("m4_e_exc"), m4_o_exc=avg("m4_o_exc"),
                       z1=avg("z1"), z2e=avg("z2e"), z2o=avg("z2o"))
            log_row(row)
            print(f"    p={p:.3f} M={M:2d} (|W|~{avg('n'):4.1f}): eo_bias={avg('eo_bias'):.3f} "
                  f"cut_exc={avg('cut_exc'):.3f} m4_e={avg('m4_e_exc'):.3f} m4_o={avg('m4_o_exc'):.3f} "
                  f"z1={avg('z1'):.3f} z2e={avg('z2e'):.3f} z2o={avg('z2o'):.3f}", flush=True)

    # 3b. Adversarial min_eo_dev, cut_exc, min_z1 across p and L
    print("  -- 3b. Adversarial min_eo_dev & cut_exc scaling (3 trials each) --", flush=True)
    grid_spec = [
        (0.713, [32, 48, 64, 80]),
        (0.600, [32, 48, 64, 80, 96]),
        (0.500, [32, 48, 64, 80, 96, 112]),
        (0.400, [64, 96, 128]),
        (0.350, [96, 128]),
    ]
    for p, Ls in grid_spec:
        for L in Ls:
            t0 = time.time()
            ds, excs, z1s, ns = [], [], [], []
            for trial in range(3):
                rng = random.Random(int(p * 100000) + L * 100 + trial)
                W = [x for x in range(1, L + 1) if rng.random() < p]
                d, exc, mz1 = min_eo_and_z1_bsearch(W, check_z1=(L <= 96))
                ds.append(d)
                excs.append(exc)
                z1s.append(mz1)
                ns.append(len(W))
            dt = round(time.time() - t0, 2)
            row = dict(exp="adversarial_mp", p=p, L=L, p2L=round(p * p * L, 2), ns=ns,
                       min_eo_dev=ds, avg_eo_dev=round(sum(ds) / 3, 4),
                       cut_exc=excs, avg_cut_exc=round(sum(excs) / 3, 4),
                       min_z1=z1s, sec=dt)
            log_row(row)
            print(f"    p={p:.3f} L={L:3d} (p^2 L={p*p*L:5.1f}, |W|={ns}): "
                  f"min_eo_dev={ds} (avg={sum(ds)/3:.3f}) cut_exc={excs} min_z1={z1s} [{dt}s]", flush=True)

    # 3c. Spatial split & 3-zone hybrid cut UNSAT verification (7-point lemma verification)
    print("  -- 3c. Spatial split & 3-zone hybrid UNSAT checks --", flush=True)
    for L in [12, 16, 20, 24]:
        W = list(range(1, L + 1))
        clauses, vid, _ = build_apfree_cnf(W, anchors=False)
        A = list(range(L // 2, L))
        B = list(range(0, L // 2))
        extra = [[vid[(b, a)] * -1] for a in A for b in B]  # a < b (since b < a in index)
        with Cadical153(bootstrap_with=clauses + extra) as s:
            sat_sp = s.solve()
        A3 = list(range(2 * L // 3, L))
        B3 = list(range(0, L // 3))
        extra3 = [[-vid[(b, a)]] for a in A3 for b in B3]
        with Cadical153(bootstrap_with=clauses + extra3) as s:
            sat_3z = s.solve()
        row = dict(exp="cut_forbidden", L=L, spatial_half_sat=sat_sp, three_zone_sat=sat_3z)
        log_row(row)
        print(f"    L={L:2d}: spatial(half) SAT={sat_sp}, 3-zone(1/3 vs 1/3) SAT={sat_3z}", flush=True)


# ---------------------------------------------------------------------------
# 4. Theorem R39 witness density check on W_dom(M)
# ---------------------------------------------------------------------------

def run_r39_check():
    print("\n=== [4] Theorem R39 witness density check on W_dom(M) ===", flush=True)
    p1, p2 = 0.285, 0.713
    for M in [256, 1024, 4096]:
        rng = random.Random(62900 + M)
        hole_lo = int(math.ceil(M * (2.0 ** (11.0 / 12.0))))
        W1 = set(x for x in range(M, hole_lo) if rng.random() < p1)
        W2 = set(x for x in range(2 * M + 3, 4 * M + 1) if rng.random() < p2)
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
                    sum(1 for b in range(2 * M + 3, 2 * M + a // 2 + 1)
                        if (b % 8 == r_early) and (b in W2) and ((2 * b - a) in W2))
                    for a in A_star
                ) if A_star else 0
                stats[f"r{r}_s{s}"] = dict(A_star_frac=round(len(A_star) / M, 4),
                                           min_P_frac=round(min_p / M, 4))
        row = dict(exp="r39_wdom", M=M, W1_frac=round(len(W1) / M, 4),
                   W2_frac=round(len(W2) / M, 4), stats=stats)
        log_row(row)
        summary = " ".join(f"{k}:A*={v['A_star_frac']:.4f},P={v['min_P_frac']:.4f}" for k, v in stats.items())
        print(f"  W_dom M={M:4d} (|W1|/M={len(W1)/M:.3f}, |W2|/M={len(W2)/M:.3f}): {summary}", flush=True)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("r36_fix", "all"):
        run_r36_fix()
    if mode in ("dp_entropy", "all"):
        run_dp_entropy()
    if mode in ("rigidity", "all"):
        run_rigidity()
    if mode in ("r39_check", "all"):
        run_r39_check()


if __name__ == "__main__":
    main()
