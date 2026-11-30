"""exp5_deep_analysis.py — Follow-up deep analysis:
1. Exact MUS (Minimal Unsatisfiable Subset) extraction for key outside-the-corner kills
   (e.g., Thue-Morse, balanced 12-arc, log-Sturmian, sparse Sturmian, shrinking-arc skew).
2. Large-horizon H=20 (N=1,048,576) verification of top outside-the-corner survivors:
   max class-run ratios (d<=32) in top blocks O_16..O_19 and min class exceptions.
3. Explicit SAT witness verification (3-AP-free linear order verified independently!) on
   large windows (N=256, |P| up to 220) for top survivors.
"""
import os
import sys
import json
import math
import time
from pysat.solvers import Cadical195

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_colourings as C

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_DIR = os.path.join(ROOT, 'data', 'outside_corner')
os.makedirs(DATA_DIR, exist_ok=True)


def extract_mus(P, anchors=(0, 1)):
    """Exact MUS over APs and anchor units for an UNSAT instance (P, anchors)."""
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
    # Anchor units
    for r in anchors:
        for x in P:
            if x > r:
                y = 2 * x - r
                if y in S and y != x:
                    top += 1
                    groups[top] = ('anc', (r, x, y))
                    s.add_clause([-top, lt(idx[y], idx[x])])

    # 3-APs inside P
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

    assert not s.solve(assumptions=list(groups)), "Instance is SAT, cannot extract MUS"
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
    refs_used = sorted({r for r, _, _ in anc_used})
    pts = sorted({x for _, x, y in anc_used for x in (x, y)} | {v for t in aps_used for v in t})
    return dict(
        core_size=len(core),
        n_anc=len(anc_used),
        n_refs=len(refs_used),
        refs_used=refs_used,
        n_ap=len(aps_used),
        n_pts=len(pts),
        min_pt=pts[0] if pts else None,
        max_pt=pts[-1] if pts else None,
        anc_used=anc_used[:12],
        aps_sample=aps_used[:12],
    )


def check_H20_asymptotics(names):
    """Verify max class-run ratio (d<=32) in high blocks O_16..O_19 (x >= 2^16)
    and min exception counts in O_19 for top survivors at H=20 (N=1,048,576)."""
    H = 20
    N = 1 << H
    x_lo = 1 << 16  # 65,536 -> measure asymptotic ratio in O_16..O_19!
    lo19, hi19 = (1 << 19) + 1, 1 << 20
    builders = {
        'q1_sturm23_stat': lambda: C.col_beatty_stationary(N, 2.0 + C.BETA),
        'q1_beatty_sqrt5': lambda: C.col_beatty_stationary(N, math.sqrt(5.0)),
        'q1_rand23_stat': lambda: C.col_rand_gap_stationary(N, [2, 3], seed=197),
        'q1_clump2_bal': lambda: C.col_clump_sturm_balanced(N, 2, 3),
        'q1_rudin_shapiro': lambda: C.col_rudin_shapiro(N),
        'q1_thue_morse': lambda: C.col_thue_morse(N),
        'q1_shrink_arc_bal': lambda: C.col_shrinking_arc(N, rho=0.50, freq_mode='linear'),
        'q1_log_sturm_bal': lambda: C.col_log_sturmian(N, 0.08, 0.13, asym_ratio=0.5),
        'q2_sturm45_stat': lambda: C.col_beatty_stationary(N, 4.0 + C.BETA),
        'q2_decay_sparse': lambda: C.col_decaying_sparse(N, c_mult=16),
        'q3_clump2_sparse': lambda: C.col_clump_sparse(N, 2, 11),
        'q3_shrink_arc_skew': lambda: C.col_shrinking_arc(N, rho=0.15, freq_mode='linear'),
        'd50_bernoulli': lambda: (lambda rng: bytearray([0] + [0 if rng.random() < 0.5 else 1 for _ in range(N)]))(
            __import__('random').Random(501)
        ),
    }

    out = {}
    print("\n=== H=20 (N=1,048,576) Asymptotic Class-Run Ratios (x >= 2^16, d<=32) & O_19 Min Exceptions ===", flush=True)
    for name in names:
        col = builders[name]()
        mr16 = {0: 1.0, 1: 1.0}
        mr32 = {0: 1.0, 1: 1.0}
        for X in (0, 1):
            for d in range(1, 33):
                for c in range(d):
                    v0 = c if c > 0 else d
                    if v0 < x_lo:
                        v0 += ((x_lo - v0 + d - 1) // d) * d
                    run_lo = None
                    mr = 1.0
                    for x in range(v0, N + 1, d):
                        if col[x] == X:
                            if run_lo is None:
                                run_lo = x
                            r = x / run_lo
                            if r > mr:
                                mr = r
                        else:
                            run_lo = None
                    if mr > mr32[X]:
                        mr32[X] = mr
                    if d <= 16 and mr > mr16[X]:
                        mr16[X] = mr
        # Min exceptions in O_19 for d in (1, 4, 7, 8, 16)
        min_exc = {}
        for d in (1, 4, 7, 8, 16):
            me = hi19
            for r in range(d):
                v0 = lo19 + ((r - lo19) % d)
                cA = 0
                cnt = 0
                for v in range(v0, hi19 + 1, d):
                    cnt += 1
                    if col[v] == 0:
                        cA += 1
                me = min(me, cA, cnt - cA)
            min_exc[f'd{d}'] = me
        out[name] = dict(
            maxR16_hi={'A': round(mr16[0], 5), 'B': round(mr16[1], 5)},
            maxR32_hi={'A': round(mr32[0], 5), 'B': round(mr32[1], 5)},
            O19_min_exc=min_exc,
        )
        print(
            f"  {name:20s}: maxR16_hi=({mr16[0]:.4f}, {mr16[1]:.4f})  "
            f"maxR32_hi=({mr32[0]:.4f}, {mr32[1]:.4f})  O19_exc(d16)={min_exc['d16']}",
            flush=True,
        )
    return out


def check_large_window_witnesses_and_mus():
    """Extract MUS on interesting UNSAT cases and verify explicit SAT orders on survivors."""
    N = 1 << 16
    out = {'mus': {}, 'sat_witnesses': {}}

    print("\n=== Explicit MUS & SAT Witness Verification ===", flush=True)
    # 1. Thue-Morse: check [M, 4M] and low pairs!
    tm = C.col_thue_morse(N)
    for X in (0, 1):
        # find smallest consecutive pair a, a+1 in X
        a = next(v for v in range(1, 100) if tm[v] == X and tm[v + 1] == X)
        P = [i for i in range(2, 161) if tm[a + i] == X]
        sat, _, order = C.solve_anchored(P, (0, 1))
        print(f"  thue_morse X={X} anchor=({a},{a+1}) |P|={len(P)} => {'SAT' if sat else 'UNSAT'}", flush=True)
        if not sat:
            m = extract_mus(P, (0, 1))
            out['mus'][f'thue_morse_X{X}_a{a}'] = m
            print(f"    MUS: {m['n_pts']} pts, {m['n_ap']} APs, {m['n_anc']} anc, range=[{m['min_pt']},{m['max_pt']}]", flush=True)
        else:
            ok, msg = C.verify_order(order, (0, 1))
            out['sat_witnesses'][f'thue_morse_X{X}_a{a}'] = dict(n_pts=len(P), verified=ok)

    # 2. Check key outside-corner families on raw [64, 256] (anchors 0,1)
    test_fams = [
        ('q1_beatty_sqrt5', C.col_beatty_stationary(N, math.sqrt(5.0))),
        ('q1_sturm23_stat', C.col_beatty_stationary(N, 2.0 + C.BETA)),
        ('q1_clump2_bal', C.col_clump_sturm_balanced(N, 2, 3)),
        ('q1_rudin_shapiro', C.col_rudin_shapiro(N)),
        ('q1_shrink_arc_bal', C.col_shrinking_arc(N, rho=0.50, freq_mode='linear')),
        ('q1_log_sturm_bal', C.col_log_sturmian(N, 0.08, 0.13, asym_ratio=0.5)),
        ('q2_sturm45_stat', C.col_beatty_stationary(N, 4.0 + C.BETA)),
        ('q2_decay_sparse', C.col_decaying_sparse(N, c_mult=16)),
        ('q3_shrink_arc_skew', C.col_shrinking_arc(N, rho=0.15, freq_mode='linear')),
    ]
    for name, col in test_fams:
        for X in (0, 1):
            a = next((v for v in range(1, 256) if col[v] == X and col[v + 1] == X), None)
            d = 1
            if a is None:
                d = 2
                a = next((v for v in range(1, 256) if col[v] == X and col[v + 2] == X), None)
            if a is None:
                d = 3
                a = next((v for v in range(1, 256) if col[v] == X and col[v + 3] == X), None)
            if a is None:
                continue
            P = [i for i in range(64, 257) if a + d * i <= N and col[a + d * i] == X]
            if len(P) > 210:
                P = P[:210]
            sat, _, order = C.solve_anchored(P, (0, 1))
            tag = f"{name}_X{X}_d{d}_a{a}"
            if sat:
                ok, msg = C.verify_order(order, (0, 1))
                assert ok, f"Order verification failed for {tag}: {msg}"
                out['sat_witnesses'][tag] = dict(n_pts=len(P), verified=True, range=[P[0], P[-1]])
                print(f"  {tag:32s} |P|={len(P):3d} => SAT (order independently verified!)", flush=True)
            else:
                m = extract_mus(P, (0, 1))
                out['mus'][tag] = m
                print(
                    f"  {tag:32s} |P|={len(P):3d} => UNSAT! MUS: {m['n_pts']} pts, "
                    f"{m['n_ap']} APs, {m['n_anc']} anc, range=[{m['min_pt']},{m['max_pt']}]",
                    flush=True,
                )

    # 3. Multi-reflector Pi-first MUS for Kronecker / micro-clump (where 2-anchor [M,8M] was 100% SAT!)
    print("\n=== Multi-Reflector Pi-first MUS for 2-Anchor Survivors (clump2_bal, kron_021) ===", flush=True)
    alpha021 = 1.0 / (4.0 + 2.0 * C.BETA)
    kron021 = bytearray([0] + [0 if ((v * alpha021) % 1.0) < 0.5 else 1 for v in range(1, N + 1)])
    for label, col in [('q1_clump2_bal', C.col_clump_sturm_balanced(N, 2, 3)), ('kron_021', kron021)]:
        for X in (0, 1):
            anc = tuple(v for v in range(1, 65) if col[v] == X)
            P = [v for v in range(129, 257) if col[v] == X]
            sat, _, _ = C.solve_anchored(P, anc)
            tag = f"{label}_X{X}_Pi64_W128"
            if not sat:
                m = extract_mus(P, anc)
                refs_used = sorted({r for r, _, _ in m['anc_used']})
                # Re-extract ALL refs used in core (m['anc_used'] was sliced to 12; let's note n_anc)
                out['mus'][tag] = m
                print(
                    f"  {tag:28s} |P|={len(P):3d} |Pi|={len(anc):2d} => UNSAT! MUS: {m['n_pts']} pts, "
                    f"{m['n_ap']} APs, {m['n_anc']} anc-units, sample_refs={refs_used}",
                    flush=True,
                )
            else:
                print(f"  {tag:28s} |P|={len(P):3d} |Pi|={len(anc):2d} => SAT", flush=True)
    return out


def main():
    t0 = time.time()
    assert C.validate_sat_solver()
    names = [
        'q1_sturm23_stat', 'q1_beatty_sqrt5', 'q1_rand23_stat', 'q1_clump2_bal',
        'q1_rudin_shapiro', 'q1_thue_morse', 'q1_shrink_arc_bal', 'q1_log_sturm_bal',
        'q2_sturm45_stat', 'q2_decay_sparse', 'q3_clump2_sparse', 'q3_shrink_arc_skew',
        'd50_bernoulli',
    ]
    h20 = check_H20_asymptotics(names)
    mw = check_large_window_witnesses_and_mus()
    out_path = os.path.join(DATA_DIR, 'exp5_deep_analysis.json')
    with open(out_path, 'w') as fp:
        json.dump(dict(H20=h20, mus_and_witnesses=mw, elapsed_s=round(time.time() - t0, 2)), fp, indent=2)
    print(f"\nSaved Experiment 5 to {out_path} in {time.time() - t0:.1f}s", flush=True)


if __name__ == '__main__':
    main()
