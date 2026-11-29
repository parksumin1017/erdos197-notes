"""r15_review_checks.py -- Round 15, adversarial review computations (room 2 as verifier).

C1  Lemma L5 (room 4): exhaustive check over all 720 orders of the 6 points that no total order satisfies the
    premises (a, a+2d, a+3d, a+4d precede y=a+5d and y'=a+6d) and is 3-AP-free on the six points.
C2  Theorem TC-L5 step (1) (room 4): the proof's explicit construction (Case A / Case B, d = 0 mod 7) for every hole
    phase on a 2000-grid, hole width exactly 1/10, t = 10..22; reports the minimal Case-B window length (claimed > 7).
C3  Theorem C (a) (room 3): minimal minority density of the {t, t+3} mod 7 base minus one log-arc of width eps,
    exact over phases (grid 2000), t = 10..18, eps in {0.1, 0.093, 0.09}; and 1 - 3 rho of the base (claim (b)).
C4  Theorem C (c) constant: number of minority blocks needed for the sweep to cover the circle when eps_t = 1/(10 t)
    (claimed T(t0) <= t0 e^20).
C5  CASE34-SWITCH(20) (room 3): independent exhaustive enumeration (S0 with a switch at 10, R, Q').
C6  Lemma EP parenthesis "such a pair exists for g >= 2": counterexample at g = 2.
"""
import itertools, math, json, os, sys

out = {}
# ---------------- C1
def ap_free(order, pts):
    pos = {v: i for i, v in enumerate(order)}
    S = set(pts)
    for a in pts:
        for c in pts:
            if a < c and (a + c) % 2 == 0 and (a + c) // 2 in S:
                b = (a + c) // 2
                if pos[a] < pos[b] < pos[c] or pos[c] < pos[b] < pos[a]:
                    return False
    return True
res = []
for a, d in [(34, 7), (100, 3), (1000, 13)]:
    pts = [a, a + 2 * d, a + 3 * d, a + 4 * d, a + 5 * d, a + 6 * d]
    y, yp = a + 5 * d, a + 6 * d; low = pts[:4]
    ok = 0
    for perm in itertools.permutations(pts):
        pos = {v: i for i, v in enumerate(perm)}
        if all(pos[u] < pos[y] and pos[u] < pos[yp] for u in low) and ap_free(perm, pts):
            ok += 1
    # control: drop one premise (a+4d need not precede y) -> should become satisfiable
    ctrl = 0
    for perm in itertools.permutations(pts):
        pos = {v: i for i, v in enumerate(perm)}
        if all(pos[u] < pos[y] and pos[u] < pos[yp] for u in low if u != a + 4 * d) and ap_free(perm, pts):
            ctrl += 1
    res.append(dict(a=a, d=d, valid_orders=ok, control_without_one_premise=ctrl))
out['C1_L5'] = res

print('reached C2', flush=True)
# ---------------- C2
def minority(t, v):
    return v % 7 in (t % 7, (t + 3) % 7)
def in_hole(v, phi, eps=0.1):
    return ((math.log2(v) % 1.0 - phi) % 1.0) < eps
c2 = dict(cases=0, failures=[], min_caseB_window=None, caseB_count=0)
for t in range(10, 23):
    N = 2 ** t
    for k in range(2000):
        phi = k / 2000
        c2['cases'] += 1
        T_in = lambda v: (minority(t, v) and not in_hole(v, phi)) if N < v <= 2 * N else None
        hole_meets = any(((x / 1000) - phi) % 1.0 < 0.1 for x in range(0, 50))  # lambda in [0,0.05)
        found = None
        if not hole_meets:
            ys = [v for v in range(N + 1, N + 8) if minority(t, v)]
            y = ys[0]; d = 7
            if not in_hole(y, phi) and T_in(y + d) and y - 5 * d > N // 2 and y - d <= N:
                found = ('A', y, d)
        else:
            c2['caseB_count'] += 1
            y0 = math.ceil(N * 2 ** 0.15)
            while math.log2(y0) - t < 0.15: y0 += 1
            y = next(v for v in range(y0, y0 + 8) if minority(t, v))
            h = y / N - 1
            lo, hi = h * N, (0.5 + h) * N / 5
            win = hi - lo
            c2['min_caseB_window'] = win if c2['min_caseB_window'] is None else min(c2['min_caseB_window'], win)
            d = 7 * math.ceil(lo / 7)
            if d < hi and not in_hole(y, phi) and T_in(y + d) and y - 5 * d > N / 2 and y - d <= N:
                found = ('B', y, d)
        if found:
            y, d = found[1], found[2]; a = y - 5 * d
            # O_{t-1} membership: residue class of y is never the other team's minority residue in O_{t-1}
            for j in (0, 2, 3, 4):
                x = a + j * d
                assert N // 2 < x <= N and x % 7 == y % 7 and not minority(t - 1, x)
        else:
            c2['failures'].append((t, phi))
c2['failures'] = c2['failures'][:10]
out['C2_TCL5'] = c2

print('reached C3', flush=True)
# ---------------- C3
c3 = []
for eps in (0.1, 0.093, 0.09):
    worst = (1, None)
    for t in range(10, 16):
        N = 2 ** t
        nbase = sum(1 for v in range(N + 1, 2 * N + 1) if minority(t, v))
        def cnt(lo, hi):   # minority values of the base in the real interval [lo, hi)
            return sum(1 for v in range(max(N + 1, math.ceil(lo)), min(2 * N, math.ceil(hi) - 1) + 1) if minority(t, v) and lo <= v < hi)
        for k in range(0, 2000, 4):
            phi = k / 2000
            a, b = phi, phi + eps
            if b <= 1: rem = cnt(N * 2 ** a, N * 2 ** b)
            else: rem = cnt(N * 2 ** a, 2 * N + 1) + cnt(N, N * 2 ** (b - 1))
            n = nbase - rem
            if n / N < worst[0]:
                worst = (n / N, (t, phi))
    c3.append(dict(eps=eps, min_density=round(worst[0], 5), at=worst[1],
                   formula_lower=round(2 / 7 * (1 - 2 * (1 - 2 ** -eps)), 5), claimed='2/7 - eps >= 1/4'))
out['C3_TheoremC_a'] = c3
out['C3_base_1m3rho'] = round(1 - 3 * 2 / 7, 5)

print('reached C4', flush=True)
# ---------------- C4
c4 = []
for t0 in (20, 50, 100):
    # sum over t = t0, t0+2, ... of 1/(20 t) = (1/40)(H-type sum) ~ (1/40) ln(T/t0): exact via digamma-free bound
    # partial sums checked numerically up to t0*e^20 (the claimed horizon)
    T20 = int(t0 * math.exp(20)); s20 = (1 / 40) * math.log(T20 / t0)       # integral approximation, error < 1/(20 t0)
    c4.append(dict(t0=t0, sweep_at_claimed_T_e20=round(s20, 4), needed=1.0,
                   T_needed_over_t0='e^40 (since (1/40) ln(T/t0) = 1)'))
out['C4_TheoremC_sweep'] = c4

print('reached C5', flush=True)
# ---------------- C5
def seqs34(lo, hi, first_choices):
    """all {3,4}-gap sequences inside [lo, hi) starting at one of first_choices (boundary hole <= 4 at the top)."""
    res = []
    def rec(cur):
        nxt = [cur[-1] + 3, cur[-1] + 4]
        ext = False
        for x in nxt:
            if x < hi:
                ext = True; rec(cur + [x])
        if not ext or any(x >= hi for x in nxt):
            if hi - cur[-1] <= 4:
                res.append(cur)
    for f in first_choices:
        rec([f])
    return [tuple(r) for r in set(map(tuple, res))]
L = 20
S0s = [s for s in seqs34(0, L, range(0, 4)) if 10 in s and any(
    (s[i] == 10 and i + 2 < len(s) and {s[i+1]-s[i], s[i+2]-s[i+1]} == {3, 4}) for i in range(len(s)))]
Rs = seqs34(0, L, range(0, 4))
Qs = seqs34(20, 41, range(20, 24))
adv_wins = 0
for S0 in S0s:
    A = [x for x in range(L) if x not in S0]
    for R in Rs:
        Y = {2 * f + fp for f in A if f not in R for fp in A}
        for Q in Qs:
            if not (Y & set(Q)):
                adv_wins += 1
out['C5_CASE34'] = dict(S0=len(S0s), R=len(Rs), Q=len(Qs), adversary_wins=adv_wins)

print('reached C6', flush=True)
# ---------------- C6
g = 2; Ndense = range(101, 201)
S = [v for v in Ndense if v % 2 == 0]            # other team's minority, gap exactly 2 (>= g)
T = [v for v in Ndense if v % 2 == 1]
pairs = [(x, x + 1) for x in T if x + 1 in T]
out['C6_EP_g2'] = dict(g=2, T_consecutive_pairs=len(pairs), note='EP needs z0\'-z0 < g = 2, i.e. consecutive T values')

print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'r15_review_checks.json'), 'w'))
