"""Test log-periodic eight-arc colourings against general fixed-anchor chart gadgets.
colour(n) = index of arc containing frac(log2(n)/L + phi), arcs alternate class 0/1.
For a class K, pick anchors a, a+q in K (fixed, hence early in any omega-order), and test
whether S = {i in [N, cN] : a+q*i in K} is unsat (no AP-free order of {0,1} u S with 0,1 first,
in chart coordinates). Unsat at arbitrarily large N  =>  K not permutable."""
import sys, math, random
from fixgad import build
from pysat.solvers import Cadical153

class Col:
    def __init__(self, arcs, phi):
        self.L = sum(arcs); self.phi = phi
        b = [0.0]
        for x in arcs: b.append(b[-1] + x / self.L)
        self.b = b
    def __call__(self, n):
        t = (math.log2(n) / self.L + self.phi) % 1.0
        for j in range(8):
            if t < self.b[j + 1]: return j % 2
        return 1

class Tester:
    def __init__(self, N, c):
        self.U = list(range(N, int(c * N) + 1))
        cl, self.sel = build(self.U)
        self.s = Cadical153(bootstrap_with=cl)
    def unsat(self, S):
        return not self.s.solve(assumptions=[self.sel[x] for x in S])

def chart_set(col, K, a, q, U):
    return [i for i in U if col(a + q * i) == K]

def random_arcs(rng, Lmin, Lmax):
    L = rng.uniform(Lmin, Lmax)
    w = [rng.random() + 0.05 for _ in range(8)]
    s = sum(w)
    return [L * x / s for x in w]

if __name__ == '__main__':
    N = int(sys.argv[1]); c = float(sys.argv[2]); ncol = int(sys.argv[3])
    Lmin, Lmax = float(sys.argv[4]), float(sys.argv[5])
    seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    T = Tester(N, c); rng = random.Random(seed)
    for t in range(ncol):
        arcs = random_arcs(rng, Lmin, Lmax); col = Col(arcs, rng.random())
        res = []
        for K in (0, 1):
            dens = sum(arcs[j] for j in range(K, 8, 2)) / sum(arcs)
            hits = 0; tries = 0
            for trial in range(12):
                # anchors: q random, a random with a, a+q in K; small a/q so chart ~ phase-shifted copy
                for _ in range(1000):
                    q = rng.randint(2, 10**6); a = rng.randint(1, q)
                    if col(a) == K and col(a + q) == K: break
                S = chart_set(col, K, a, q, T.U)
                tries += 1; hits += T.unsat(S)
            res.append((K, round(dens, 3), f"{hits}/{tries}"))
        print(f"L={sum(arcs):.3f}", res, flush=True)
