"""Parametric proofs of doubling towers T(A, l, d) = U_{j<d} [2^j(A-1)+1, 2^j(A+l)] with
A = m*u + r, l = p*u + k (so l/A -> p/m). Abstract ladder prover; validity threshold u0; concrete SAT for u < u0."""
import sys, itertools
from ladderprover import Config, build_points, prove, u0_of
from lazy import solve
from kappa import tower

def tower_cfg(m, r, p, k, d):
    A = (m, r); A1 = (m, r - 1); Al = (m + p, r + k)
    ivs = []
    for j in range(d):
        lo = (2**j * A1[0], 2**j * A1[1] + 1); hi = (2**j * Al[0], 2**j * Al[1])
        ivs.append((lo, hi))
    return Config(ivs)

def seeds_for(cfg, extra=6):
    S = set()
    for lo, hi in cfg.I:
        for t in range(extra): S.add((lo[0], lo[1] + t)); S.add((hi[0], hi[1] - t))
        # midpoint and quarter points of each interval (when integral)
        for num, den in ((1, 2), (1, 4), (3, 4)):
            a = lo[0] * (den - num) + hi[0] * num; b = lo[1] * (den - num) + hi[1] * num
            if a % den == 0:
                for t in range(-3, 4): S.add((a // den, b // den + t))
    return sorted(S)

def attempt(m, r, p, k, d, rounds=(1, 2), cap=350):
    cfg = tower_cfg(m, r, p, k, d)
    sd = seeds_for(cfg)
    for rd in rounds:
        pts = build_points(cfg, sd, rounds=rd, cap=cap)
        sat, st, it = prove(cfg, pts)
        if not sat:
            return True, len(pts), u0_of(cfg, pts)
    return False, len(pts), None

if __name__ == '__main__':
    d = int(sys.argv[1]); m, p = int(sys.argv[2]), int(sys.argv[3]); ks = [int(x) for x in sys.argv[4].split(',')]
    for k in ks:
        row = []
        for r in range(m):
            ok, npts, u0 = attempt(m, r, p, k, d)
            if ok:
                # concrete verification below threshold
                bad = []
                for u in range(1, u0):
                    A = m * u + r; l = p * u + k
                    if A >= 8 and l >= 0 and solve(tower(A, l, d))[0]: bad.append(A)
                row.append(f'r{r}:OK(u0={u0}{",exc="+str(bad[:5]) if bad else ""})')
            else:
                row.append(f'r{r}:--')
        print(f'd={d} A={m}u+r l={p}u+{k}:', ' '.join(row), flush=True)
