"""r17_checks.py -- Round 17 review computations (room 3 R28/R29, room 4 OCT/LAT4).  Own det34 implementation.

K1  class-run lemma extended: r in {t, t+3} (mod 7) is in X on O_{t-1} ∪ O_t ∪ O_{t+1} except X's own hole in O_t,
    and the run stops at O_{t-2}, O_{t+2} (r is NOT in X there except by the other team's holes).  Random per-block
    phases, eps in {0.1, 0.5, 0.9}, t = 6..17.
K2  R29 identification: the relations that Pi' = {0,1} placed first forces on (N, 2N+8] are exactly the eight
    relations of Lean Erdos197Interval.gadget with M = N+1 (enumerated, N = 7..200).
K3  R28 delta_t: for non-wrapping holes with phi >= delta_t (bottom) or phi+eps <= 1-delta_{t+1} (top), an integer
    M >= 8 with a + 7[M, 2M+6] inside the hole-free run exists (t = 8..60, worst-case anchor a = r (smallest), and
    a grid of (phi, eps)); also the boundary phi = delta_t exactly.
K4  'Not covered' claim of R28 (wrap-around holes): windows a + 7[M, 2M+6] inside the X-MAJORITY block O_s (whole class
    r not in {s, s+3}) for a fixed anchor pair a, a+7 in X with a >= 56 -- exist for every s (t up to 200), checked
    by integer arithmetic; membership of every window value and both anchors in X verified on actual colourings with
    WRAPPING holes (phi = 0.95, eps = 0.1 / phi = 0.97, eps = 0.05 / random wrapping arcs) for s = 8..17.
K5  Room 4 Lemma OCT threshold a >= 2s + s' + 6d: integer check of M' - 2M = (a - 2s - s')/d for d = 2..16, t = 6..40.
"""
import math, random, json, os
random.seed(17)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'r17_checks.json')


def colour(K, eps, phases, hole_from=6):
    col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}
    holes = {}
    for t in range(3, K):
        owner = 'A' if t % 2 else 'B'; other = 'B' if owner == 'A' else 'A'
        H = set()
        for v in range(2 ** t + 1, 2 ** (t + 1) + 1):
            mino = v % 7 in (t % 7, (t + 3) % 7)
            if mino and t >= hole_from and ((math.log2(v) % 1.0 - phases[t]) % 1.0) < eps:
                mino = False; H.add(v)
            col[v] = owner if mino else other
        holes[t] = H
    return col, holes


out = {}
# ---------- K1
viol = 0; checked = 0; stop_ok = 0; stop_bad = 0
for eps in (0.1, 0.5, 0.9):
    for trial in range(60):
        phases = {t: random.random() for t in range(0, 21)}
        col, holes = colour(20, eps, phases)
        for t in range(7, 18):
            X = 'A' if t % 2 else 'B'
            for r in (t % 7, (t + 3) % 7):
                for x in range(2 ** (t - 1) + 1, 2 ** (t + 2) + 1):
                    if x % 7 != r: continue
                    checked += 1
                    if col[x] != X and x not in holes[t]:
                        viol += 1
                # run stops: O_{t-2} and O_{t+2} (X-minority blocks with residues {t-2,t+1}, {t+2,t+5}) exclude r
                for s in (t - 2, t + 2):
                    if s < 3 or s >= 20: continue
                    if r in (s % 7, (s + 3) % 7): stop_bad += 1
                    else: stop_ok += 1
out['K1_class_run_3oct'] = dict(checked=checked, violations=viol, run_stops_ok=stop_ok, run_stops_bad=stop_bad)

# ---------- K2
mism = 0
for N in range(7, 201):
    M = N + 1; T = 2 * N + 8
    forced = set()
    for z in (0, 1):
        for x in range(N + 1, T + 1):
            y = 2 * x - z
            if N < y <= T and y != x:
                forced.add((y, x))           # y before x
    lean = {(2 * (M + j) - a, M + j) for j in range(4) for a in range(2)}
    # other APs meeting {0,1}: (0,1,2) only (2 not in window for N >= 2); anchors never a middle with window ends
    extra = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in [2 * b - a] if a < b and N < c <= T]
    if forced != lean or extra or T != 2 * M + 6:
        mism += 1
out['K2_R29_identification'] = dict(N_range=[7, 200], mismatches=mism)

# ---------- K3  (exact: 80-digit Decimal; float log2(1+x) underflows for t >= 53)
from decimal import Decimal, getcontext
getcontext().prec = 80
LN2 = Decimal(2).ln()
def D2(x): return (Decimal(x) * LN2).exp()          # 2**x
def dlt(t): return (1 + Decimal(56) / (Decimal(2) ** t)).ln() / LN2
def window_exists(lo_excl, hi_bound, a, strict_hi):
    """integer M >= 8 with a + 7M > lo_excl and a + 7(2M+6) < hi (strict) or <= hi."""
    M = max(8, (lo_excl - a) // 7 + 1)
    top = a + 7 * (2 * M + 6)
    return (Decimal(top) < hi_bound) if strict_hi else (Decimal(top) <= hi_bound)
fail = 0; tested = 0; boundary_fail = 0; fails = []
for t in range(8, 61):
    dt = dlt(t); dt1 = dlt(t + 1)
    for r in range(7):
        a = r if r > 0 else 7          # smallest positive anchor of the class (worst case)
        for k in range(0, 200, 4):
            phi = dt + (1 - dt) * k / 200
            tested += 1
            if not window_exists(2 ** (t - 1), D2(t + phi), a, True):
                fail += 1; fails.append(('bottom', t, r, k))
            eps_max = 1 - dt1 - phi
            if eps_max > 0:
                tested += 1
                start = D2(t + phi + eps_max)
                lo = int(start.to_integral_value(rounding='ROUND_CEILING')) - 1
                if not window_exists(lo, Decimal(2) ** (t + 2), a, False):
                    fail += 1; fails.append(('top', t, r, k))
        if not window_exists(2 ** (t - 1), D2(t + dt), a, True): boundary_fail += 1
out['K3_delta_t'] = dict(tested=tested, failures=fail, first_failures=fails[:5],
                         boundary_phi_eq_delta_failures=boundary_fail)
# ---------- K4
arith_fail = 0
for s in range(8, 201):
    for a in (56, 63, 70, 77, 100):
        M = (2 ** s - a) // 7 + 1                       # smallest M with a + 7M > 2^s
        if not (a + 7 * M > 2 ** s and a + 7 * (2 * M + 6) <= 2 ** (s + 1) and M >= 8):
            arith_fail += 1
memb = dict(windows=0, bad_values=0, anchors_found=0, no_anchor=0)
for (phi0, eps) in ((0.95, 0.1), (0.97, 0.05), ('rand', 0.1)):
    for trial in range(10 if phi0 == 'rand' else 1):
        phases = {t: (random.uniform(0.91, 0.999) if phi0 == 'rand' else phi0) for t in range(0, 21)}
        col, holes = colour(20, eps, phases)
        for s in range(8, 18):
            X = 'B' if s % 2 else 'A'          # X-MAJORITY in O_s (the minority owner is the other team)
            for r in range(7):
                if r in (s % 7, (s + 3) % 7): continue
                # fixed anchor pair a, a+7 in X, a = r (7), 56 <= a < 2^8 (any earlier block)
                pair = next(((a, a + 7) for a in range(56, 256) if a % 7 == r and col[a] == X and col[a + 7] == X), None)
                if pair is None:
                    memb['no_anchor'] += 1; continue
                memb['anchors_found'] += 1
                a = pair[0]; M = (2 ** s - a) // 7 + 1
                vals = [a + 7 * i for i in range(M, 2 * M + 7)]
                assert vals[0] > 2 ** s and vals[-1] <= 2 ** (s + 1)
                memb['windows'] += 1
                memb['bad_values'] += sum(col[v] != X for v in vals)
out['K4_wrap_holes_majority_block'] = dict(arith_s_8_200_failures=arith_fail, **memb)

# ---------- K5
oct_fail = 0
for d in range(2, 17):
    for t in range(6, 41):
        for c in range(d):
            s = next(k for k in range(1, d + 1) if (2 ** t + k) % d == c)
            sp = next(k for k in range(0, d) if (2 ** (t + 1) - k) % d == c)
            a = c + d * 20                                    # some anchor of class c
            M = (2 ** t + s - a) // d; Mp = (2 ** (t + 1) - sp - a) // d
            if (2 ** t + s - a) % d or Mp - 2 * M != (a - 2 * s - sp) // d or (a - 2 * s - sp) % d:
                oct_fail += 1
out['K5_OCT_identity'] = dict(failures=oct_fail)
print(json.dumps(out, indent=1))
json.dump(out, open(OUT, 'w'))
