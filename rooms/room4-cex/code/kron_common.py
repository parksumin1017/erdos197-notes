"""kron_common.py -- Round 8: Kronecker / Bohr arc sets and an independent exact checker (room 4 encoder).
S(alpha, L, beta) = {x >= 1 : frac(x*alpha + beta) < L}  (team A; AGY-4's S(alpha, L) is beta = 0).
Lattice point of x: P(x) = (x, floor(x*alpha + beta)); a reflector triple R is collinear iff
D(R) = |det(P1 - P0, P2 - P0)| = 0.
check(P, R): exact SAT of 'R first, no monotone 3-AP on R ∪ P' (eager encoding for |P| <= 300, else lazy
transitivity CEGAR, both room-4 code: r5_mus.build / lazy_order.check)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
PHI = (1 + 5 ** 0.5) / 2
ALPHAS = {'invphi': 1 / PHI, 'sqrt2m1': 2 ** 0.5 - 1, 'kron021': 1 / (4 + 2 * (2 ** 0.5 - 1))}


def member(x, a, L, beta=0.0): return ((x * a + beta) % 1.0) < L


def window(M, top, a, L, beta=0.0): return [x for x in range(M + 1, top + 1) if member(x, a, L, beta)]


def N(x, a, beta=0.0): return math.floor(x * a + beta)


def D(R, a, beta=0.0):
    (x0, x1, x2) = R; n0, n1, n2 = (N(x, a, beta) for x in R)
    return abs((x1 - x0) * (n2 - n0) - (x2 - x0) * (n1 - n0))


def check(P, R):
    if len(P) <= 300:
        from r5_mus import build
        s, g = build(P, list(R)); return s.solve(assumptions=list(g))
    from lazy_order import check as lz
    return lz(P, list(R))[0]
