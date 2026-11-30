"""exp9_meso_mus.py — Mission 2 (Round 2): Exact MUS dissection of meso_sqrt (k(t) ~ 2^{t/2})
and meso_2t (k(t) = 2t) on 2-anchor [M, 4M] (M = 32, 48, 64, 80, 100), both teams A and B.

Measures:
  1. Exact MUS size (pts, APs, e=0 vs e=1 anchor units, coordinate span)
  2. Clump (maximal consecutive run) decomposition: how many clumps touched, lengths,
     ratios (end/start), dyadic block O_t span, and whether k(t) != k(t+1) straddling is essential
  3. 4-way controlled ablation at M=64, 80, 100 isolating:
     (A) const_k (continuous fixed k across octaves)
     (B) seam_phase_shift (same k, forced phase/color reset at 2^{t+1})
     (C) meso_sqrt_jump (k -> round(sqrt(2)*k) at 2^{t+1})
     (D) double_2k (k -> 2*k at 2^{t+1}, exact log-periodic)
"""
import os
import sys
import math
import json
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_colourings as C
import exp5_deep_analysis as E5
import exp7_mesoscopic_clumps as E7

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')
os.makedirs(DATA_DIR, exist_ok=True)


def get_runs(col, X, lo, hi):
    """Return list of maximal consecutive runs (start, end) of color X in [lo, hi]."""
    runs = []
    cur = None
    for v in range(lo, hi + 1):
        if col[v] == X:
            if cur is None:
                cur = v
        else:
            if cur is not None:
                runs.append((cur, v - 1))
                cur = None
    if cur is not None:
        runs.append((cur, hi))
    return runs


def dissect_mus(col, X, a, P, m):
    """Analyze exact MUS m (chart coords i -> orig v = a + i) against clumps & dyadic blocks."""
    pts_chart = sorted(
        {z for _, x, y in m['anc_used'] for z in (x, y)}
        | {v for t in m['aps_sample'] for v in t}
    )
    # Wait: m['anc_used'] and m['aps_sample'] were truncated to 12 in E5.extract_mus!
    # So we use our own full MUS extractor below that keeps ALL core items!
    return pts_chart


def extract_full_mus(P, anchors=(0, 1)):
    """Exact MUS returning ALL core anchor units and ALL core 3-APs (no truncation)."""
    from pysat.solvers import Cadical195
    P = sorted(set(P))
    n = len(P)
    idx = {x: i for i, x in enumerate(P)}
    S = set(P)
    off = [i * n - (i * (i + 1)) // 2 - i for i in range(n)]
    top = (n * (n - 1)) // 2

    def lt(i, j):
        return (off[i] + j) if i < j else -(off[j] + i)

    s = Cadical195()
    add = s.append_formula
    for i in range(n - 2):
        oi = off[i]
        buf = []
        for j in range(i + 1, n - 1):
            a = oi + j
            oj = off[j]
            for k in range(j + 1, n):
                b = oj + k
                c = oi + k
                buf.append((-a, -b, c))
                buf.append((a, b, -c))
        add(buf)

    groups = {}
    for r in anchors:
        for x in P:
            if x > r:
                y = 2 * x - r
                if y in S and y != x:
                    top += 1
                    groups[top] = ('anc', (r, x, y))
                    s.add_clause([-top, lt(idx[y], idx[x])])

    for a in range(n):
        pa = P[a]
        for c in range(a + 1, n):
            sm = pa + P[c]
            if (sm & 1) == 0 and (sm >> 1) in S:
                b = idx[sm >> 1]
                top += 1
                groups[top] = ('ap', (pa, sm >> 1, P[c]))
                v_ab = off[a] + b
                v_bc = off[b] + c
                s.add_clause([-top, -v_ab, -v_bc])
                s.add_clause([-top, v_ab, v_bc])

    assert not s.solve(assumptions=list(groups)), "Instance is SAT!"
    core = list(s.get_core())
    for _ in range(4):
        if s.solve(assumptions=core):
            break
        nc = list(s.get_core())
        if len(nc) >= len(core):
            break
        core = nc
    i = 0
    while i < len(core):
        trial = core[:i] + core[i + 1:]
        if s.solve(assumptions=trial):
            i += 1
        else:
            c2 = set(s.get_core())
            core = [g for g in trial if g in c2]
    s.delete()

    anc_used = [groups[g][1] for g in core if groups[g][0] == 'anc']
    aps_used = [groups[g][1] for g in core if groups[g][0] == 'ap']
    pts = sorted({z for _, x, y in anc_used for z in (x, y)} | {v for t in aps_used for v in t})
    e0 = sum(1 for r, _, _ in anc_used if r == 0)
    e1 = sum(1 for r, _, _ in anc_used if r == 1)
    return dict(
        core_size=len(core),
        n_pts=len(pts),
        n_ap=len(aps_used),
        n_anc=len(anc_used),
        n_anc_e0=e0,
        n_anc_e1=e1,
        pts=pts,
        anc_used=anc_used,
        aps_used=aps_used,
    )


def analyze_clump_geometry(col, X, a, mus):
    """Map MUS chart points i -> orig v = a + i, find all maximal clumps of X touched,
    dyadic blocks spanned, and cross-block AP/anchor statistics."""
    orig_pts = [a + i for i in mus['pts']]
    v_lo, v_hi = orig_pts[0], orig_pts[-1]
    # Expand search slightly to capture full endpoints of boundary clumps
    scan_lo = max(1, v_lo - 100)
    scan_hi = min(len(col) - 1, v_hi + 100)
    runs = get_runs(col, X, scan_lo, scan_hi)
    orig_set = set(orig_pts)

    touched = []
    for r0, r1 in runs:
        hit = [v for v in range(r0, r1 + 1) if v in orig_set]
        if hit:
            touched.append(dict(
                start=r0,
                end=r1,
                length=r1 - r0 + 1,
                ratio=round(r1 / r0, 4),
                mus_pts=len(hit),
                fill=round(len(hit) / (r1 - r0 + 1), 3),
                block_lo=C.blk(r0),
                block_hi=C.blk(r1),
            ))

    blocks_spanned = sorted({C.blk(v) for v in orig_pts})
    # Count APs that are intra-clump vs inter-clump vs inter-block
    pt_to_clump = {}
    for ci, cinfo in enumerate(touched):
        for v in range(cinfo['start'], cinfo['end'] + 1):
            if v in orig_set:
                pt_to_clump[v] = ci

    ap_same_clump = 0
    ap_cross_clump = 0
    ap_cross_block = 0
    for p1, p2, p3 in mus['aps_used']:
        v1, v2, v3 = a + p1, a + p2, a + p3
        if pt_to_clump[v1] == pt_to_clump[v2] == pt_to_clump[v3]:
            ap_same_clump += 1
        else:
            ap_cross_clump += 1
        if len({C.blk(v1), C.blk(v2), C.blk(v3)}) > 1:
            ap_cross_block += 1

    # Count anchor edges crossing blocks
    anc_cross_block = 0
    for r, x, y in mus['anc_used']:
        if C.blk(a + x) != C.blk(a + y):
            anc_cross_block += 1

    return dict(
        orig_range=[v_lo, v_hi],
        chart_range=[mus['pts'][0], mus['pts'][-1]],
        blocks_spanned=blocks_spanned,
        n_clumps_touched=len(touched),
        max_clump_len=max(c['length'] for c in touched),
        max_clump_ratio=max(c['ratio'] for c in touched),
        min_clump_ratio=min(c['ratio'] for c in touched),
        ap_same_clump=ap_same_clump,
        ap_cross_clump=ap_cross_clump,
        ap_cross_block=ap_cross_block,
        anc_cross_block=anc_cross_block,
        clumps=touched,
    )


def make_ablation_colouring(N, k_lo, mode, seam_t=7):
    """Controlled 4-way ablation around seam S = 2^{seam_t} (e.g. S = 128 for M=64..100):
      - 'const_k': continuous Sturmian runs {k_lo, k_lo+1} everywhere (no seam discontinuity)
      - 'seam_reset_same_k': same k_lo below and above S, but reset phase/color at S+1
      - 'seam_shift_half': same k_lo, shift phase by k_lo//2 at S+1 (same color or flipped)
      - 'meso_sqrt_jump': k_lo below S, round(sqrt(2)*k_lo) above S (like meso_sqrt)
      - 'double_2k': k_lo below S, 2*k_lo above S (exact log-periodic doubling)
    """
    arr = bytearray(N + 1)
    S = 1 << seam_t
    if mode == 'const_k':
        return C.col_clump_sturm_balanced(N, k_lo, k_lo + 1)
    # Build below S+1 using continuous Sturmian {k_lo, k_lo+1}
    base = C.col_clump_sturm_balanced(N, k_lo, k_lo + 1)
    for v in range(1, min(S + 1, N + 1)):
        arr[v] = base[v]

    if mode == 'seam_reset_same_k':
        k_hi = k_lo
        step_idx = 19
        color = 1 - arr[S]
    elif mode == 'seam_shift_half':
        k_hi = k_lo
        step_idx = 0
        color = arr[S]
        # Advance first run by k_lo // 2
        x = S + 1
        end = min(x + max(1, k_lo // 2), N + 1)
        for v in range(x, end):
            arr[v] = color
        x = end
        color ^= 1
        while x <= N:
            run = k_hi if (math.floor((step_idx + 1) * C.BETA) == math.floor(step_idx * C.BETA)) else (k_hi + 1)
            end = min(x + run, N + 1)
            for v in range(x, end):
                arr[v] = color
            x = end
            color ^= 1
            step_idx += 1
        return arr
    elif mode == 'meso_sqrt_jump':
        k_hi = max(k_lo + 1, int(round(k_lo * math.sqrt(2.0))))
        step_idx = 23
        color = 1 - arr[S]
    elif mode == 'double_2k':
        k_hi = 2 * k_lo
        step_idx = 0
        color = 1 - arr[S]
    else:
        raise ValueError(mode)

    x = S + 1
    while x <= N:
        run = k_hi if (math.floor((step_idx + 1) * C.BETA) == math.floor(step_idx * C.BETA)) else (k_hi + 1)
        end = min(x + run, N + 1)
        for v in range(x, end):
            arr[v] = color
        x = end
        color ^= 1
        step_idx += 1
    return arr


def main():
    t0 = time.time()
    assert C.validate_sat_solver()
    N = 1 << 14

    fams = [
        ('meso_sqrt', E7.col_meso_clumps(N, 'sqrt')),
        ('meso_2t', E7.col_meso_clumps(N, 'lin')),
    ]

    mus_records = []
    print("=== Mission 2A: Exact MUS Dissection of meso_sqrt & meso_2t on 2-Anchor [M, 4M] ===", flush=True)
    print(
        f"{'Fam':10s} {'X':1s} {'M':3s} {'a':3s} {'|P|':3s} | {'pts':3s} {'AP':3s} {'anc(0/1)':9s} | "
        f"{'clumps':6s} {'maxL':4s} {'maxR':6s} | {'blks':12s} | {'AP_same/xCl/xBlk':16s} {'anc_xBlk':8s}",
        flush=True,
    )
    print("-" * 115, flush=True)

    for name, col in fams:
        for X, Xn in ((0, 'A'), (1, 'B')):
            a = next(v for v in range(1, 200) if col[v] == X and col[v + 1] == X)
            for M in (32, 48, 64, 80, 100):
                P = [i for i in range(M, 4 * M + 1) if col[a + i] == X]
                sat, _, order = C.solve_anchored(P, (0, 1))
                if sat:
                    ok, msg = C.verify_order(order, (0, 1))
                    assert ok, msg
                    print(f"{name:10s} {Xn} {M:3d} {a:3d} {len(P):3d} | SAT (verified)", flush=True)
                    mus_records.append(dict(fam=name, team=Xn, M=M, a=a, nP=len(P), status='SAT'))
                    continue
                m = extract_full_mus(P, (0, 1))
                geo = analyze_clump_geometry(col, X, a, m)
                rec = dict(
                    fam=name, team=Xn, M=M, a=a, nP=len(P), status='UNSAT',
                    n_pts=m['n_pts'], n_ap=m['n_ap'], n_anc=m['n_anc'],
                    n_anc_e0=m['n_anc_e0'], n_anc_e1=m['n_anc_e1'],
                    geometry=geo,
                )
                mus_records.append(rec)
                print(
                    f"{name:10s} {Xn} {M:3d} {a:3d} {len(P):3d} | {m['n_pts']:3d} {m['n_ap']:3d} "
                    f"{m['n_anc']:2d}({m['n_anc_e0']:2d}/{m['n_anc_e1']:2d}) | "
                    f"{geo['n_clumps_touched']:6d} {geo['max_clump_len']:4d} {geo['max_clump_ratio']:6.3f} | "
                    f"{str(geo['blocks_spanned']):12s} | "
                    f"{geo['ap_same_clump']:3d}/{geo['ap_cross_clump']:3d}/{geo['ap_cross_block']:3d}      | "
                    f"{geo['anc_cross_block']:8d}",
                    flush=True,
                )

    # Mission 2B: Controlled 4-way seam ablation!
    print("\n=== Mission 2B: Controlled Seam Ablation (seam at S=128 & S=256, [M, 4M]) ===", flush=True)
    ablation = []
    modes = ['const_k', 'seam_shift_half', 'seam_reset_same_k', 'meso_sqrt_jump', 'double_2k']
    for seam_t, k_lo, M_list in ((7, 8, (48, 64, 80, 100)), (8, 12, (64, 80, 100, 120))):
        print(f"  [Seam S={1<<seam_t}, k_lo={k_lo}]", flush=True)
        for mode in modes:
            col = make_ablation_colouring(N, k_lo, mode, seam_t=seam_t)
            row = dict(seam_S=1 << seam_t, k_lo=k_lo, mode=mode, results={})
            summary_parts = []
            for X, Xn in ((0, 'A'), (1, 'B')):
                a = next(v for v in range(1, 100) if col[v] == X and col[v + 1] == X)
                uns = 0
                tot = 0
                per_M = {}
                for M in M_list:
                    P = [i for i in range(M, 4 * M + 1) if col[a + i] == X]
                    if len(P) > 220:
                        P = P[:220]
                    sat, _, order = C.solve_anchored(P, (0, 1))
                    if sat:
                        assert C.verify_order(order, (0, 1))[0]
                    else:
                        uns += 1
                    tot += 1
                    per_M[str(M)] = 'SAT' if sat else 'UNSAT'
                row['results'][Xn] = dict(a=a, unsat=uns, tested=tot, per_M=per_M)
                summary_parts.append(f"{Xn}:{uns}/{tot}({per_M})")
            ablation.append(row)
            print(f"    {mode:20s}: {'  |  '.join(summary_parts)}", flush=True)

    out_path = os.path.join(DATA_DIR, 'exp9_meso_mus.json')
    with open(out_path, 'w') as fp:
        json.dump(dict(mus_records=mus_records, ablation=ablation, elapsed_s=round(time.time() - t0, 2)), fp, indent=2)
    print(f"\nSaved Mission 2 results to {out_path} in {time.time() - t0:.1f}s", flush=True)


if __name__ == '__main__':
    main()
