"""frontier.py -- quantitative model of the reflector-procrastination escape (sparse window B_i = (N, 2N]).

Frontier R: every value <= R is enumerated before the dense block T ∩ B_{i-1} is complete (so z <= R can
NOT be procrastinated for window i).  For hidden points H = T ∩ (N, 5N/4] and long bridges (z, y, 2y-z):
  forced roles = #{y in H : y has a bridge with some reflector z <= R}   (VC-long + frontier)
  procrastinable cover = nu of the bridge graph restricted to the remaining y and reflectors z > R.
Upper points (y > 5N/4) are covered through H-bridges (Lemma GP) -- payments of y or of u in B_{i-1},
never by procrastination; reported as |Y_up|.
The minority of B_i may carry a hole (ALT-ORBIT): 'bottom' = (N, N+L], 'top' = (2N-L, 2N], or none."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import random, sys, json
sys.path.insert(0, _ROOT)
from hgraph import max_matching
from lemma_lb import sparse_set
from cex import log

def colouring(N, g, rng, hole, L):
    T = set(); J = max(1, N.bit_length() - 3)
    for j in range(J, 0, -1):
        lo, hi = N // 2 ** j, N // 2 ** (j - 1)
        if j % 2 == 0: T |= set(sparse_set(lo, hi, g, rng, rng.choice([0.5, 1.0]), "rand"))
        else: T |= set(range(lo + 1, hi + 1)) - set(sparse_set(lo, hi, g, rng, rng.choice([0.5, 1.0]), "rand"))
    Bi = sparse_set(N, 2 * N, g, rng, 1.0, "max")          # densest gap-g minority
    if hole == "bottom": Bi = [y for y in Bi if y > N + L]
    elif hole == "top": Bi = [y for y in Bi if y <= 2 * N - L]
    T |= set(Bi)
    S2 = set(sparse_set(2 * N, 4 * N, g, rng, 1.0, "max")); T2 = set(range(2 * N + 1, 4 * N + 1)) - S2
    return T, T2, Bi

def analyse(N, g, rng, hole, L, R):
    T, T2, Bi = colouring(N, g, rng, hole, L)
    H = [y for y in Bi if y <= N + N // 4]; Yup = [y for y in Bi if y > N + N // 4]
    Zall = sorted(z for z in T if z <= N // 2)
    nb = {y: [z for z in Zall if z < 2 * (y - N) and (2 * y - z) in T2] for y in H}
    forced = [y for y in H if any(z <= R for z in nb[y])]
    rest = {y: [z for z in nb[y] if z > R] for y in H if y not in set(forced)}
    nu = max_matching(rest) if rest else 0
    nobridge = sum(1 for y in H if not nb[y])
    return {"N": N, "g": g, "hole": hole, "L": L, "R": R, "R_over_N": round(R / N, 5), "minority": len(Bi),
            "hidden": len(H), "upper": len(Yup), "forced_roles": len(forced), "procrastinable_nu": nu,
            "hidden_without_bridge": nobridge}

if __name__ == "__main__":
    rng = random.Random(2026); out = []
    N = 4096
    for g in (3, 6):
        for hole, L in (("none", 0), ("bottom", N // 16), ("bottom", N // 4), ("top", N // 4)):
            for frac in (2, 8, 32, 128, 512):
                r = analyse(N, g, rng, hole, L, N // frac); out.append(r)
                print(json.dumps(r))
    json.dump(out, open(_DATA + '/logs/frontier.json', 'w'), indent=1)
    log({"exp": "frontier", "rows": len(out), "file": "logs/frontier.json"})
