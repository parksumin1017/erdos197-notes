"""forall-pair survey of eight-arc colourings.
For class K: (A) targeted pairs with f near the top of each K-arc (t chart points left, t in {1,3,5}), s in S_list;
(B) random pairs, s log-uniform. Each pair: grow X until C(f,g) cap [2,X] is unsat (lazy SAT), cap |C|<=CAP.
A pair whose chart stays SAT up to the cap is reported as a survivor pair (not a proof of anything)."""
import sys, math, random
from arcs import Col, random_arcs
from lazy import solve

CAP = 260

def chart_unsat(col, K, f, q, s):
    for X in sorted(set([40, 80, 160, int(0.6 * s) + 40, int(1.2 * s) + 40, int(2.0 * s) + 40, 400])):
        C = [i for i in range(2, X + 1) if col(f + q * i) == K]
        if len(C) > CAP: return None
        r, _ = solve(C)
        if not r: return X
    return None

def survey(arcs, K, rng, slist=(50, 120, 250), tlist=(1.0, 3.0, 5.0), nrand=25):
    L = sum(arcs); cum = [0]
    for a in arcs: cum.append(cum[-1] + a / L)
    q = 10**9 + 7; bad = []; ntest = 0
    for j in range(K, 8, 2):
        top = cum[j + 1]
        for s in slist:
            for t in tlist:
                f = s * q; psi = top - math.log2(1 + t / s) / L
                col = Col(arcs, (psi - math.log2(f) / L) % 1.0)
                if col(f) != K or col(f + q) != K: continue
                ntest += 1
                if chart_unsat(col, K, f, q, s) is None: bad.append(('top', j, s, t))
    col = Col(arcs, rng.random())
    for _ in range(nrand):
        while True:
            s = 10**rng.uniform(-2, 3); qq = rng.randint(10**6, 10**9); f = max(1, int(s * qq))
            if col(f) == K and col(f + qq) == K: break
        ntest += 1
        if chart_unsat(col, K, f, qq, s) is None: bad.append(('rand', round(s, 3)))
    return ntest, bad

if __name__ == '__main__':
    ncol = int(sys.argv[1]); Lmin, Lmax = float(sys.argv[2]), float(sys.argv[3]); seed = int(sys.argv[4])
    rng = random.Random(seed)
    for c in range(ncol):
        arcs = random_arcs(rng, Lmin, Lmax)
        out = []
        for K in (0, 1):
            n, bad = survey(arcs, K, rng)
            dens = sum(arcs[K::2]) / sum(arcs)
            out.append(f"class{K}(d={dens:.2f}): {n - len(bad)}/{n} unsat" + (f" survivors={bad[:4]}" if bad else ""))
        print(f"L={sum(arcs):.3f} arcs={[round(a,3) for a in arcs]}\n   " + "\n   ".join(out), flush=True)
