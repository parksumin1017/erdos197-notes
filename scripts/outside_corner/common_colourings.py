"""common_colourings.py — Shared colouring library, SPLIT axes (a)-(d), T1-T5 scope checker,
and validated lazy-transitivity SAT solver for Erdős #197 outside-the-corner experiments.

Conventions match:
- rooms/room2-doubling/code/r18_scope.py & r19_scope.py (axes a-d, T1-T5, H=18)
- case2_frontier.md (Sigma(P), Observation 5, lazy.py)
- rooms/room4-cex/REPORT.md §17.2 (fixed endpoint-0 AP enumeration)
"""
import math
import random
from pysat.solvers import Cadical195

# =============================================================================
# 1. Validated Lazy-Transitivity SAT Solver (anchors R before P)
# =============================================================================

class _PooledOrderSolver:
    """Reusable Cadical195 transitive-tournament solver of capacity M.
    Avoids rebuilding O(M^3) transitivity clauses on every call by activating
    each query's AP/anchor clauses under a fresh assumption literal `act`,
    then permanently deactivating with `[-act]`. Resets every 250 calls.
    """
    def __init__(self, M):
        self.M = M
        self.off = [i * M - (i * (i + 1)) // 2 - i for i in range(M)]
        self._reset()

    def _reset(self):
        M = self.M
        self.top = (M * (M - 1)) // 2
        self.s = Cadical195()
        for i in range(M - 2):
            oi = self.off[i]
            buf = []
            for j in range(i + 1, M - 1):
                a = oi + j
                oj = self.off[j]
                for k in range(j + 1, M):
                    b = oj + k
                    c = oi + k
                    buf.append((-a, -b, c))
                    buf.append((a, b, -c))
            self.s.append_formula(buf)
        self.calls = 0

    def solve(self, P, anchors=(0, 1)):
        if self.calls >= 250:
            self.s.delete()
            self._reset()
        n = len(P)
        self.top += 1
        act = self.top
        idx = {x: i for i, x in enumerate(P)}
        S = set(P)
        off = self.off
        cl = []
        for r in anchors:
            for x in P:
                if x > r:
                    y = 2 * x - r
                    if y in S and y != x:
                        i, j = idx[y], idx[x]
                        cl.append([-act, off[i] + j if i < j else -(off[j] + i)])
        for a in range(n):
            pa = P[a]
            for c in range(a + 1, n):
                sm = pa + P[c]
                if (sm & 1) == 0 and (sm >> 1) in S:
                    b = idx[sm >> 1]
                    v_ab = off[a] + b
                    v_bc = off[b] + c
                    cl.append([-act, -v_ab, -v_bc])
                    cl.append([-act, v_ab, v_bc])
        self.s.append_formula(cl)
        sat = self.s.solve(assumptions=[act])
        order = None
        if sat:
            m = self.s.get_model()
            mlen = len(m)
            out = [0] * n
            for i in range(n):
                oi = off[i]
                for j in range(i + 1, n):
                    vid = oi + j
                    if vid <= mlen and m[vid - 1] > 0:
                        out[i] += 1
                    else:
                        out[j] += 1
            order = [P[i] for i in sorted(range(n), key=lambda i: -out[i])]
        self.s.add_clause([-act])
        self.calls += 1
        return sat, 1, order


_POOLS = {}


def solve_anchored(P, anchors=(0, 1), max_iter=100000):
    """Exact check: does P admit a 3-AP-free linear order such that for every
    anchor r in `anchors` and every x in P with r < x and 2x - r in P,
    we have (2x - r) before x?
    Uses bucketed pooled Cadical195 eager transitivity (15-30x faster than rebuilding).
    Returns (is_sat: bool, iters: int, order: list or None).
    """
    P = sorted(set(P))
    n = len(P)
    if n <= 1:
        return True, 0, list(P)
    # Pick smallest bucket >= n
    cap = None
    for b in (64, 112, 160, 212, 270, 330):
        if n <= b:
            cap = b
            break
    if cap is None:
        cap = n
    pool = _POOLS.get(cap)
    if pool is None:
        pool = _PooledOrderSolver(cap)
        _POOLS[cap] = pool
    return pool.solve(P, anchors)


def verify_order(order, anchors=(0, 1)):
    """Independently verify that `order` satisfies Sigma(P, anchors)."""
    pos = {x: i for i, x in enumerate(order)}
    S = set(order)
    for r in anchors:
        for x in order:
            if x > r:
                y = 2 * x - r
                if y in S and y != x:
                    if not (pos[y] < pos[x]):
                        return False, f"anchor fail: r={r}, x={x}, y={y}"
    P = sorted(order)
    n = len(P)
    for a in range(n):
        for c in range(a + 1, n):
            sm = P[a] + P[c]
            if (sm & 1) == 0 and (sm >> 1) in S:
                b = sm >> 1
                pa, pb, pc = pos[P[a]], pos[b], pos[P[c]]
                if (pa < pb < pc) or (pc < pb < pa):
                    return False, f"AP fail: {(P[a], b, P[c])}"
    return True, "ok"


def validate_sat_solver():
    """Sanity checks against known ground truth (Lopez Thm I, {2,3,4,6}, N=121)."""
    # 1. {2,3,4,6} UNSAT
    sat, _, _ = solve_anchored([2, 3, 4, 6], anchors=(0, 1))
    assert not sat, "{2,3,4,6} must be UNSAT"
    # 2. Lopez [8, 22] UNSAT, [8, 21] SAT
    sat1, _, _ = solve_anchored(list(range(8, 23)), anchors=(0, 1))
    sat2, _, ord2 = solve_anchored(list(range(8, 22)), anchors=(0, 1))
    assert not sat1, "[8,22] must be UNSAT"
    assert sat2 and verify_order(ord2, (0, 1))[0], "[8,21] must be SAT with valid order"
    # 3. Room 4 endpoint-0 check: N=121, (N, 2N+7] SAT, (N, 2N+8] UNSAT
    sat3, _, ord3 = solve_anchored(list(range(122, 250)), anchors=(0, 1))
    sat4, _, _ = solve_anchored(list(range(122, 251)), anchors=(0, 1))
    assert sat3 and verify_order(ord3, (0, 1))[0], "N=121 2N+7 must be SAT"
    assert not sat4, "N=121 2N+8 must be UNSAT"
    # 4. Control permutable set S1 = U [4^k, 1.26 * 4^k]
    P_ctrl = []
    for k in range(1, 6):
        lo, hi = 4 ** k, int(1.26 * (4 ** k))
        P_ctrl.extend(range(lo, min(hi + 1, 260)))
    sat5, _, ord5 = solve_anchored([x for x in P_ctrl if x >= 2], anchors=(0, 1))
    assert sat5 and verify_order(ord5, (0, 1))[0], "Control S1 must be SAT"
    return True


# =============================================================================
# 2. Exact SPLIT Axes (a)-(d) + ASPLIT + T1-T5 Scope Checker (verbatim from r18/r19)
# =============================================================================

TOWER = {
    3: (32, 3, 8),
    4: (17, 4, 361),
    5: (9, 4, 626),
    6: (5, 4, 2510),
    7: (3, 4, 946),
}


def blk(x):
    return x.bit_length() - 1 if (x & (x - 1)) else x.bit_length() - 2


def check_axes(col, H):
    """Check Kasel notes/83 §0 SPLIT axes (a)-(d) and ASPLIT(3,5,6,7) up to N = 2^H.
    col: list/array of length N+1 with col[v] in (0, 1) where 0='A', 1='B' (1-indexed).
    """
    N = 1 << H
    fails = dict(a=0, b=0, c=0, d=0, asplit_odd=0)
    worst_b = None
    min_b_ratio = 1.0
    max_b_ratio = 0.0
    min_blk_density = 1.0
    min_minority_gap = None

    for t in range(5, H):
        lo = (1 << t) + 1
        hi = 1 << (t + 1)
        size = 1 << t
        f = max(2, t - 5)
        cA = sum(1 for v in range(lo, hi + 1) if col[v] == 0)
        if not (f <= cA <= size - f):
            fails['a'] += 1
        frac = min(cA, size - cA) / size
        if frac < min_blk_density:
            min_blk_density = frac

        half = size / 2
        cands = [0] if cA < half else ([1] if cA > half else [0, 1])
        ok_c = False
        best_gap_t = 0
        for mt in cands:
            prev = None
            mg = size
            for v in range(lo, hi + 1):
                if col[v] == mt:
                    if prev is not None:
                        g = v - prev
                        if g < mg:
                            mg = g
                    prev = v
            if mg > best_gap_t:
                best_gap_t = mg
            if mg >= 3:
                ok_c = True
        if not ok_c:
            fails['c'] += 1
        if min_minority_gap is None or best_gap_t < min_minority_gap:
            min_minority_gap = best_gap_t

        if t >= 6:
            for md in (4, 8):
                for r in range(md):
                    # first v >= lo with v % md == r
                    v0 = lo + ((r - lo) % md)
                    cnt = 0
                    sA = 0
                    for v in range(v0, hi + 1, md):
                        cnt += 1
                        if col[v] == 0:
                            sA += 1
                    if cnt >= 2 and (sA == 0 or sA == cnt):
                        fails['d'] += 1
        if t >= 7:
            for md in (3, 5, 6, 7):
                for r in range(md):
                    v0 = lo + ((r - lo) % md)
                    cnt = 0
                    sA = 0
                    for v in range(v0, hi + 1, md):
                        cnt += 1
                        if col[v] == 0:
                            sA += 1
                    if cnt >= 2 and (sA == 0 or sA == cnt):
                        fails['asplit_odd'] += 1

    # Prefix sums for axis (b)
    pa = [0] * (N + 1)
    acc = 0
    for v in range(1, N + 1):
        if col[v] == 0:
            acc += 1
        pa[v] = acc
    for a in range(32, N // 2 + 1):
        g = a // 4
        cA = pa[2 * a] - pa[a]
        sl = min(cA - g, a - g - cA)
        if worst_b is None or sl < worst_b:
            worst_b = sl
        if sl < 0:
            fails['b'] += 1
        rat = min(cA, a - cA) / a
        if rat < min_b_ratio:
            min_b_ratio = rat
        if rat > max_b_ratio:
            max_b_ratio = rat

    return dict(
        fails=fails,
        worst_b_slack=worst_b,
        min_window_density=round(min_b_ratio, 4),
        min_block_density=round(min_blk_density, 4),
        min_minority_gap=min_minority_gap,
    )


def check_tools_T1_T5(col, H, t_lo=9, max_d=16, extra_ratio_d=32):
    """Exact T1-T5 checker matching r18_scope.py and r19_scope.py,
    plus max class-run ratio up to d <= extra_ratio_d and min class exceptions at top block."""
    N = 1 << H
    res = {}
    maxratio_16 = {0: 1.0, 1: 1.0}
    maxratio_ext = {0: 1.0, 1: 1.0}
    best_all = {}

    for X in (0, 1):
        Xname = 'A' if X == 0 else 'B'
        best = {}
        for d in range(1, extra_ratio_d + 1):
            for c in range(d):
                # Max class-run ratio for x >= 2^9
                v0 = c if c > 0 else d
                if v0 < 512:
                    v0 += ((512 - v0 + d - 1) // d) * d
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
                if mr > maxratio_ext[X]:
                    maxratio_ext[X] = mr
                if d <= max_d and mr > maxratio_16[X]:
                    maxratio_16[X] = mr

                if d > max_d:
                    continue

                # Largest fixed anchor pair a, a+d in X with a < 2^9, a == c (mod d)
                a = None
                start_a = c if c > 0 else d
                for cand in range(start_a, 512, d):
                    if cand + d <= N and col[cand] == X and col[cand + d] == X:
                        a = cand
                if a is None:
                    continue

                L = (N - a) // d
                inX = [col[a + d * i] == X for i in range(L + 1)]
                R = [0] * (L + 2)
                R[L + 1] = L
                nxt = L
                for i in range(L, -1, -1):
                    if not inX[i]:
                        nxt = i - 1
                    R[i] = nxt

                hits = {'T1': set(), 'T2': set(), 'T3': set(), 'T5': set()}
                for k in TOWER:
                    hits[f'T4_{k}'] = set()

                # T1: [M, 2M+6]
                for M in range(8, L // 2):
                    if 2 * M + 6 <= L and R[M] >= 2 * M + 6:
                        hits['T1'].add(blk(a + d * M))
                # T2: {cc, cc+1} U [2cc-1, 3cc+20]
                for cc in range(8, L // 3):
                    s = 2 * cc - 1
                    if 3 * cc + 20 <= L and inX[cc] and inX[cc + 1] and R[s] >= 3 * cc + 20:
                        hits['T2'].add(blk(a + d * s))
                # T3: chart j=i+1, [cc, cc+3] U [floor(3cc/2)-13, 2cc+20]
                for cc in range(40, L // 2):
                    i0 = cc - 1
                    s = (3 * cc) // 2 - 14
                    e = 2 * cc + 19
                    if e <= L and inX[i0] and inX[i0 + 1] and inX[i0 + 2] and inX[i0 + 3] and R[s] >= e:
                        hits['T3'].add(blk(a + d * s))
                # T4_k: doubling towers k=3..7
                for k, (p, q, A0) in TOWER.items():
                    mult = 1 << (k - 1)
                    for A in range(A0, L):
                        l = -(-p * A // 128) + q
                        if mult * (A + l) > L:
                            break
                        if all(R[(1 << j) * (A - 1) + 1] >= (1 << j) * (A + l) for j in range(k)):
                            hits[f'T4_{k}'].add(blk(a + d * (mult * (A - 1) + 1)))
                # T5: [M, 2M+5], M != 2 mod 8, M not in {8,16,24}
                for M in range(8, (L - 5) // 2 + 1):
                    if M % 8 == 2 or M in (8, 16, 24):
                        continue
                    if R[M] >= 2 * M + 5:
                        hits['T5'].add(blk(a + d * M))

                for T, hs_raw in hits.items():
                    hs = {t for t in hs_raw if t_lo <= t <= H - 2}
                    if T not in best or len(hs) > best[T][0]:
                        best[T] = (len(hs), d, c, a, sorted(hs))

        for T, v in best.items():
            best_all[f'{Xname}_{T}'] = dict(
                blocks_hit=v[0],
                of=H - 2 - t_lo + 1,
                d=v[1],
                c=v[2],
                anchor=v[3],
                heights=v[4],
                hit_gt9=len([h for h in v[4] if h >= 10]),
            )

    # Also check min exception count in top block O_{H-1} across d in (1,2,3,4,5,7,8)
    lo = (1 << (H - 1)) + 1
    hi = 1 << H
    min_exc = {}
    for d in (1, 2, 3, 4, 5, 7, 8):
        me = hi
        for r in range(d):
            v0 = lo + ((r - lo) % d)
            cA = 0
            cnt = 0
            for v in range(v0, hi + 1, d):
                cnt += 1
                if col[v] == 0:
                    cA += 1
            me = min(me, cA, cnt - cA)
        min_exc[f'd{d}'] = me

    res['tools'] = best_all
    res['max_ratio_d16'] = {'A': round(maxratio_16[0], 4), 'B': round(maxratio_16[1], 4)}
    res['max_ratio_d32'] = {'A': round(maxratio_ext[0], 4), 'B': round(maxratio_ext[1], 4)}
    res['top_block_min_exc'] = min_exc

    # Classify survival: hits at height >= 10 (ignoring t=9 small-scale anchor advantage)
    t1_5_gt9 = sum(v['hit_gt9'] for v in best_all.values())
    t1_4_5_gt9 = sum(
        v['hit_gt9'] for k, v in best_all.items()
        if not (k.endswith('_T2') or k.endswith('_T3'))
    )
    res['total_hits_ge10_all_T1_T5'] = t1_5_gt9
    res['total_hits_ge10_proved_T1_T4_T5'] = t1_4_5_gt9
    return res


# =============================================================================
# 3. Colouring Family Generators (return 1-indexed bytearray of 0/1, length N+1)
# =============================================================================

PHI = (1.0 + 5.0 ** 0.5) / 2.0
BETA = (3.0 - 5.0 ** 0.5) / 2.0  # 1 - 1/PHI ≈ 0.381966
THETA_ARCS = [
    2502 / 7603, 949 / 3573, 254 / 9897, 3283 / 9867,
    428 / 3665, 1763 / 7719, 1735 / 9617, 394 / 9865,
]


def _make_arr(N, fn):
    arr = bytearray(N + 1)
    for v in range(1, N + 1):
        arr[v] = fn(v)
    return arr


def col_theta(N, phase=0.0):
    L = sum(THETA_ARCS)
    cum = [0.0]
    for x in THETA_ARCS:
        cum.append(cum[-1] + x)
    arr = bytearray(N + 1)
    for v in range(1, N + 1):
        p = (math.log2(v) + phase) % L
        i = 7
        for j in range(8):
            if p < cum[j + 1]:
                i = j
                break
        arr[v] = i & 1
    return arr


def col_rot4(N):
    """Exact ROT4 control (room 3/4 tc_common.rot4): quarter-cells rotating with the octave,
    A owns (q - t) % 4 in (0, 1) (half-block arcs of ratio 1.714)."""
    arr = bytearray(N + 1)
    for v in range(1, N + 1):
        t = v.bit_length() - 1 if (v & (v - 1)) else v.bit_length() - 2
        q = min(3, (4 * (v - (1 << t) - 1)) // (1 << t)) if t >= 2 else 0
        arr[v] = 0 if ((q - t) % 4 in (0, 1)) else 1
    return arr


def col_sturm34_tc(N, eps=1.0 / 12.0):
    """Room 3's sturm34 with rotating hole eps=1/12 (INSIDE corner control)."""
    S = set()
    n = 1
    while True:
        p = math.floor(n * (3.0 + BETA) + 0.5)
        if p > N:
            break
        if p >= 1:
            S.add(p)
        n += 1
    arr = bytearray(N + 1)
    for v in range(1, min(9, N + 1)):
        arr[v] = 0 if (v & 1) else 1
    ph = {0: 0.0, 1: 0.5}
    H = N.bit_length()
    for t in range(3, H):
        lo = (1 << t) + 1
        hi = min(1 << (t + 1), N)
        if lo > N:
            break
        own = 0 if (t & 1) else 1
        oth = 1 - own
        phi = ph[own]
        for v in range(lo, hi + 1):
            in_hole = (t >= 6) and (((math.log2(v) % 1.0) - phi) % 1.0 < eps)
            arr[v] = own if (v in S and not in_hole) else oth
        if t >= 6:
            ph[own] = (ph[own] + eps / 2.0) % 1.0
    return arr


def col_beatty_stationary(N, gamma):
    """Stationary Beatty sequence A = {floor(n * gamma)}, B = Z+ \\ A."""
    arr = bytearray([1]) * (N + 1)
    arr[0] = 0
    n = 1
    while True:
        v = math.floor(n * gamma)
        if v > N:
            break
        if v >= 1:
            arr[v] = 0
        n += 1
    return arr


def col_sturm_gap_alt(N, g_lo, eps=1.0 / 12.0, slope=BETA):
    """Alternating ownership with Sturmian {g_lo, g_lo+1} minority and rotating hole eps."""
    S = set()
    x = 1
    k = 0
    while x <= N:
        S.add(x)
        step = g_lo + (math.floor((k + 1) * slope) - math.floor(k * slope))
        x += step
        k += 1
    arr = bytearray(N + 1)
    for v in range(1, min(9, N + 1)):
        arr[v] = 0 if (v & 1) else 1
    ph = {0: 0.0, 1: 0.5}
    H = N.bit_length()
    for t in range(3, H):
        lo = (1 << t) + 1
        hi = min(1 << (t + 1), N)
        if lo > N:
            break
        own = 0 if (t & 1) else 1
        oth = 1 - own
        phi = ph[own]
        for v in range(lo, hi + 1):
            in_hole = (t >= 6) and (eps > 0) and (((math.log2(v) % 1.0) - phi) % 1.0 < eps)
            arr[v] = own if (v in S and not in_hole) else oth
        if t >= 6 and eps > 0:
            ph[own] = (ph[own] + eps / 2.0) % 1.0
    return arr


def col_rand_gap_stationary(N, gaps, seed=197):
    """Stationary random-gap sequence A (gaps chosen i.i.d. from `gaps`)."""
    rng = random.Random(seed)
    arr = bytearray([1]) * (N + 1)
    arr[0] = 0
    x = 1
    while x <= N:
        arr[x] = 0
        x += rng.choice(gaps)
    return arr


def col_clump_sturm_balanced(N, r_lo, r_hi, slope=BETA):
    """Balanced micro-clumps: alternating runs of A and B whose lengths follow
    Sturmian {r_lo, r_hi}."""
    arr = bytearray(N + 1)
    x = 1
    k = 0
    color = 0
    while x <= N:
        run = r_lo if (math.floor((k + 1) * slope) == math.floor(k * slope)) else r_hi
        end = min(x + run, N + 1)
        for v in range(x, end):
            arr[v] = color
        x = end
        color ^= 1
        k += 1
    return arr


def col_clump_sparse(N, clump_len, gap_lo, slope=BETA):
    """Sparse micro-clumps of length `clump_len` for A, separated by Sturmian {gap_lo, gap_lo+1} B-runs."""
    arr = bytearray([1]) * (N + 1)
    arr[0] = 0
    x = 1
    k = 0
    while x <= N:
        for j in range(clump_len):
            if x + j <= N:
                arr[x + j] = 0
        gap = gap_lo + (math.floor((k + 1) * slope) - math.floor(k * slope))
        x += clump_len + gap
        k += 1
    return arr


def col_thue_morse(N):
    arr = bytearray(N + 1)
    for v in range(1, N + 1):
        arr[v] = v.bit_count() & 1
    return arr


def col_rudin_shapiro(N):
    arr = bytearray(N + 1)
    for v in range(1, N + 1):
        arr[v] = (v & (v >> 1)).bit_count() & 1
    return arr


def col_paperfolding(N):
    """Regular paperfolding sequence: color(v) = ((v >> v2(v)) >> 1) & 1."""
    arr = bytearray(N + 1)
    for v in range(1, N + 1):
        odd = v // (v & -v)
        arr[v] = (odd >> 1) & 1
    return arr


def col_log_periodic(N, arcs, phase=0.0):
    L = sum(arcs)
    cum = [0.0]
    for a in arcs:
        cum.append(cum[-1] + a)
    k = len(arcs)
    arr = bytearray(N + 1)
    for v in range(1, N + 1):
        p = (math.log2(v) + phase) % L
        idx = k - 1
        for j in range(k):
            if p < cum[j + 1]:
                idx = j
                break
        arr[v] = idx & 1
    return arr


def col_log_sturmian(N, w0, w1, slope=BETA, asym_ratio=0.5):
    """Aperiodic log-Sturmian interval union!
    In log2-space, consecutive alternating arcs of A and B have widths chosen from
    Sturmian modulation; if asym_ratio != 0.5, A-arcs are scaled by 2*asym_ratio
    and B-arcs by 2*(1-asym_ratio).
    """
    max_log = math.log2(N) + 2.0
    # Build arc endpoints up to max_log
    ends = [0.0]
    cols = []
    cur = 0.0
    k = 0
    color = 0
    while cur < max_log:
        base_w = w0 if (math.floor((k + 1) * slope) == math.floor(k * slope)) else w1
        scale = (2.0 * asym_ratio) if color == 0 else (2.0 * (1.0 - asym_ratio))
        cur += base_w * scale
        ends.append(cur)
        cols.append(color)
        color ^= 1
        k += 1
    # Assign each v in [1, N] by binary search / monotonic scan (log2(v) is increasing!)
    arr = bytearray(N + 1)
    j = 0
    for v in range(1, N + 1):
        lv = math.log2(v)
        while j + 1 < len(cols) and lv >= ends[j + 1]:
            j += 1
        arr[v] = cols[j]
    return arr


def col_shrinking_arc(N, rho=0.5, freq_mode='linear'):
    """Shrinking-arc interval union: dyadic block t is divided into m(t) cycles,
    each cycle having an A-arc of relative width rho and a B-arc of width 1-rho,
    with golden-ratio phase offset per block.
    Arc lengths grow like Theta(2^t / m(t)) -> inf (gap 1 everywhere!),
    while max arc ratio 2^{1/m(t)} -> 1 (escapes ALL fixed-ratio tools T1-T5 & all towers!).
    """
    arr = bytearray(N + 1)
    for v in range(1, min(9, N + 1)):
        arr[v] = 0 if (v & 1) else 1
    H = N.bit_length()
    for t in range(3, H):
        lo = (1 << t) + 1
        hi = min(1 << (t + 1), N)
        if lo > N:
            break
        if freq_mode == 'linear':
            m = max(2, t)
        elif freq_mode == 'sqrt':
            m = max(2, int(round(2.0 * math.sqrt(t))))
        else:
            m = max(2, 2 * t)
        phase = (t * PHI) % 1.0
        for v in range(lo, hi + 1):
            frac = math.log2(v) - t  # in (0, 1]
            u = ((frac + phase) * m) % 1.0
            arr[v] = 0 if u < rho else 1
    return arr


def col_decaying_sparse(N, c_mult=16):
    """Zero-density decaying minority: in block O_t, place ~c_mult * t minority points
    with irrational/jittered spacing (Alternating ownership so BOTH teams have zero
    density on alternate blocks, or stationary A has density -> 0!).
    Here we make it ALTERNATING so both teams are sparse in alternate blocks AND
    still escape Cor 3 / T1-T5 because c_mult * t -> infinity!
    """
    arr = bytearray(N + 1)
    for v in range(1, min(33, N + 1)):
        arr[v] = 0 if (v & 1) else 1
    H = N.bit_length()
    for t in range(5, H):
        lo = (1 << t) + 1
        hi = min(1 << (t + 1), N)
        if lo > N:
            break
        size = 1 << t
        own = 0 if (t & 1) else 1
        oth = 1 - own
        for v in range(lo, hi + 1):
            arr[v] = oth
        # Number of minority points in O_t: cap at size//4 for small t, else c_mult * t
        k = min(size // 4, c_mult * t)
        # Irrational quasi-uniform placement in [lo, hi]
        step = size / k
        for j in range(k):
            jitter = ((j * PHI + t * math.sqrt(2.0)) % 1.0) * 0.6 * step
            pos = lo + int(j * step + jitter)
            if pos > hi:
                pos = hi
            arr[pos] = own
    return arr


def col_hybrid_arc_dust(N, dust_gamma=9.0 + BETA):
    """Hybrid: skewed log-periodic 8-arc (theta) where B-arcs are punctured by
    sparse Beatty A-dust (density ~ 0.107). Violates (b) and (c), has BOTH
    macroscopic A-arcs AND diffuse dust inside B-arcs."""
    base = col_theta(N, phase=0.0)
    dust = col_beatty_stationary(N, dust_gamma)
    arr = bytearray(N + 1)
    for v in range(1, N + 1):
        arr[v] = 0 if (base[v] == 0 or dust[v] == 0) else 1
    return arr


def col_hybrid_two_sided(N, dust_gamma=7.0 + BETA):
    """Two-sided hybrid: ROT4 macro-arcs punctured on BOTH sides by sparse Beatty dust
    (density ~ 0.135), so neither team ever holds a clean macro-interval!
    Wait: minority in each block has BOTH gap 1 (inside macro-arcs) AND sparse dust."""
    base = col_rot4(N)
    dustA = col_beatty_stationary(N, dust_gamma)
    dustB = col_beatty_stationary(N, dust_gamma + math.sqrt(2.0) - 1.0)
    arr = bytearray(N + 1)
    for v in range(1, N + 1):
        if base[v] == 0:
            arr[v] = 1 if dustB[v] == 0 else 0
        else:
            arr[v] = 0 if dustA[v] == 0 else 1
    return arr


def build_catalog(H):
    """Return ordered list of (name, quadrant, description, col_array) up to N=2^H."""
    N = 1 << H
    # Balanced 12-arc log-periodic (all arcs <= 0.145, period ~ 1.373)
    arcs_12_bal = [
        0.113, 0.121, 0.089, 0.137, 0.104, 0.097,
        0.131, 0.109, 0.093, 0.141, 0.118, 0.120,
    ]
    catalog = [
        # Controls
        ("ctrl_sturm34_tc", "IN (b✓,c✓)", "Room 3/2 baseline inside corner (gap {3,4}, rot hole 1/12)",
         col_sturm34_tc(N, eps=1.0 / 12.0)),
        ("ctrl_rot4", "OUT (b✗,c✗)", "ROT4 control (4 log-arcs/octave, T2 hit)",
         col_rot4(N)),
        ("ctrl_theta_ph0", "OUT (b✗,c✗)", "Lopez A3 theta (8-arc log-periodic, phase 0)",
         col_theta(N, phase=0.0)),

        # Quadrant I: ¬(c), (b) — diffusion >= 1/4, minority gap < 3
        ("q1_sturm23_stat", "OUT (b✓,c✗)", "Stationary Sturmian {2,3} Beatty (gamma=2+beta, d~0.42)",
         col_beatty_stationary(N, 2.0 + BETA)),
        ("q1_beatty_sqrt5", "OUT (b✓,c✗)", "Stationary Beatty sqrt(5) (gap {2,3}, d~0.447)",
         col_beatty_stationary(N, math.sqrt(5.0))),
        ("q1_sturm23_alt", "OUT (b✓,c✗)", "Alternating Sturmian {2,3} + rot hole 1/12",
         col_sturm_gap_alt(N, 2, eps=1.0 / 12.0)),
        ("q1_rand23_stat", "OUT (b✓,c✗)", "Stationary i.i.d. random {2,3} gaps (d~0.40)",
         col_rand_gap_stationary(N, [2, 3], seed=197)),
        ("q1_clump2_bal", "OUT (b✓,c✗)", "Balanced Sturmian micro-clumps len {2,3} (gap 1, d~0.50)",
         col_clump_sturm_balanced(N, 2, 3)),
        ("q1_clump3_bal", "OUT (b✓,c✗)", "Balanced Sturmian micro-clumps len {3,4} (gap 1, d~0.50)",
         col_clump_sturm_balanced(N, 3, 4)),
        ("q1_thue_morse", "OUT (b✓,c✗)", "Thue-Morse automatic sequence (gap 1, d=0.50)",
         col_thue_morse(N)),
        ("q1_rudin_shapiro", "OUT (b✓,c✗)", "Rudin-Shapiro automatic sequence (gap 1, d=0.50)",
         col_rudin_shapiro(N)),
        ("q1_paperfolding", "OUT (b✓,c✗)", "Paperfolding automatic sequence (gap 1, d=0.50)",
         col_paperfolding(N)),
        ("q1_log12_bal", "OUT (b✓,c✗)", "Balanced 12-arc log-periodic (macro intervals, d~0.50)",
         col_log_periodic(N, arcs_12_bal, phase=0.17)),
        ("q1_log_sturm_bal", "OUT (b✓,c✗)", "Aperiodic log-Sturmian intervals (w=0.08/0.13, d~0.50)",
         col_log_sturmian(N, 0.08, 0.13, asym_ratio=0.5)),
        ("q1_shrink_arc_bal", "OUT (b✓,c✗)", "Shrinking-arc intervals (m(t)=t cycles/octave, rho=0.50)",
         col_shrinking_arc(N, rho=0.50, freq_mode='linear')),
        ("q1_hybrid_rot4_dust", "OUT (b✓,c✗)", "Two-sided hybrid: ROT4 arcs punctured by sparse Beatty dust",
         col_hybrid_two_sided(N, dust_gamma=7.0 + BETA)),

        # Quadrant II: (c), ¬(b) — gap >= 3, window diffusion < 1/4
        ("q2_sturm45_stat", "OUT (b✗,c✓)", "Stationary Sturmian {4,5} Beatty (d~0.228 < 1/4)",
         col_beatty_stationary(N, 4.0 + BETA)),
        ("q2_sturm56_alt", "OUT (b✗,c✓)", "Alternating Sturmian {5,6} + rot hole 1/12 (d~0.186)",
         col_sturm_gap_alt(N, 5, eps=1.0 / 12.0)),
        ("q2_sturm910_stat", "OUT (b✗,c✓)", "Stationary sparse Sturmian {9,10} (d~0.107 << 1/4)",
         col_beatty_stationary(N, 9.0 + BETA)),
        ("q2_rand_sparse10", "OUT (b✗,c✓)", "Stationary random {9,10,11} gaps (d~0.10)",
         col_rand_gap_stationary(N, [9, 10, 11], seed=2026)),
        ("q2_decay_sparse", "OUT (b✗,c✓)", "Decaying zero-density minority (16t jittered pts/block, rho->0)",
         col_decaying_sparse(N, c_mult=16)),
        ("q2_sturm34_widehole", "OUT (b✗,c✓)", "Sturmian {3,4} with wide rotating hole eps=0.40",
         col_sturm34_tc(N, eps=0.40)),

        # Quadrant III: ¬(b), ¬(c) — violates BOTH (b) and (c)
        ("q3_clump2_sparse", "OUT (b✗,c✗)", "Sparse micro-clumps len 2, Sturmian {11,12} gap (d~0.15)",
         col_clump_sparse(N, 2, 11)),
        ("q3_log_sturm_skew", "OUT (b✗,c✗)", "Skewed aperiodic log-Sturmian intervals (rho=0.18)",
         col_log_sturmian(N, 0.08, 0.13, asym_ratio=0.18)),
        ("q3_shrink_arc_skew", "OUT (b✗,c✗)", "Skewed shrinking-arc intervals (m(t)=t, rho=0.15)",
         col_shrinking_arc(N, rho=0.15, freq_mode='linear')),
        ("q3_hybrid_theta_dust", "OUT (b✗,c✗)", "Hybrid: theta arcs + sparse Beatty A-dust inside B-arcs",
         col_hybrid_arc_dust(N, dust_gamma=9.0 + BETA)),
    ]
    return catalog
