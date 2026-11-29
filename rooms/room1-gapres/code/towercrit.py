"""Tower criterion on the circle (assumes Conjecture T with thresholds rho_d).
Class K of a log-periodic colouring = union of arcs in normalized phase [0,1). Doubling = rotation by
alpha = 1/L. A chart tower of depth d and ratio rho exists at every large scale (for a suitable N) iff some
component of  I_d = cap_{k<d} (K - k*alpha)  has normalized width >= log2(rho)/L.
Returns the best margin  max_d width_d / need_d  (>1 means: killed, given Conjecture T)."""
import math, random, sys

RHO = {1: 2.0, 2: 1.40, 3: 1.28, 4: 1.15}
def rho(d):
    return RHO.get(d, 1 + 1.2 * 2.0 ** (1 - d))

def intersect(A, B):
    out = []
    for a0, a1 in A:
        for b0, b1 in B:
            lo, hi = max(a0, b0), min(a1, b1)
            if hi > lo: out.append((lo, hi))
    return out

def shift(arcs_, t):
    # arcs on circle [0,1): shift by -t, return as list of intervals within [0,1)
    out = []
    for a0, a1 in arcs_:
        x0, x1 = (a0 - t) % 1.0, (a0 - t) % 1.0 + (a1 - a0)
        if x1 <= 1.0: out.append((x0, x1))
        else: out.append((x0, 1.0)); out.append((0.0, x1 - 1.0))
    return out

def merge(iv):
    iv = sorted(iv); out = []
    for a, b in iv:
        if out and a <= out[-1][1] + 1e-15: out[-1] = (out[-1][0], max(out[-1][1], b))
        else: out.append((a, b))
    # wrap-around merge
    if len(out) > 1 and out[0][0] <= 1e-15 and out[-1][1] >= 1 - 1e-15:
        out[0] = (out[-1][0] - 1.0, out[0][1]); out.pop()
    return out

def class_arcs(arcs, K):
    L = sum(arcs); cum = [0.0]
    for a in arcs: cum.append(cum[-1] + a / L)
    return [(cum[j], cum[j + 1]) for j in range(K, 8, 2)], L

def margin(arcs, K, dmax=12):
    Karcs, L = class_arcs(arcs, K)
    alpha = (1.0 / L) % 1.0
    cur = merge(Karcs); best = (0, None)
    for d in range(1, dmax + 1):
        if d > 1:
            cur = merge(intersect(cur if all(a >= 0 for a, _ in cur) else
                                  sum((shift([iv], 0) for iv in cur), []), shift(Karcs, (d - 1) * alpha)))
        if not cur: break
        w = max(b - a for a, b in cur)
        need = math.log2(rho(d)) / L
        if w / need > best[0]: best = (w / need, d)
    return best

if __name__ == '__main__':
    from fractions import Fraction as F
    theta = [float(x) for x in [F(2502,7603),F(949,3573),F(254,9897),F(3283,9867),F(428,3665),F(1763,7719),F(1735,9617),F(394,9865)]]
    for K in (0, 1):
        print('theta class', K, 'margin, depth =', margin(theta, K))
    # controls (one arc per period, as 8 arcs with zero-width padding is awkward; do directly)
    for name, r, B in (('control1', 1.26, 4.0), ('control2', 1.5, 3.05)):
        L = math.log2(B); w = math.log2(r) / L
        arcs = [w * L, (1 - w) * L] + [0.0] * 6
        print(name, 'margin, depth =', margin([max(a, 1e-12) for a in arcs], 0))
    from arcs import random_arcs
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    for lo, hi in ((0.5, 1.0), (1.0, 2.0)):
        killed = 0; tot = 0; both = 0
        for t in range(400):
            arcs = random_arcs(rng, lo, hi)
            m0, m1 = margin(arcs, 0)[0], margin(arcs, 1)[0]
            killed += (m0 > 1) + (m1 > 1); tot += 2; both += (m0 > 1 and m1 > 1)
        print(f'period in ({lo},{hi}): classes killed (given Conj. T) {killed}/{tot}; colourings with both classes killed {both}/400')
