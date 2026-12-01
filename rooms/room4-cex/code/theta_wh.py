"""theta_wh.py -- Round 7, task 1: does W-H reach Lopez's eight-arc colouring θ, class 0 (main case2_frontier §3)?
θ (main scripts/toptarget.py, exact fractions): arcs (in log2 units, period L = sum ≈ 1.5186)
  [2502/7603, 949/3573, 254/9897, 3283/9867, 428/3665, 1763/7719, 1735/9617, 394/9865], class = arc index mod 2,
  colour(n) = arc containing frac(log2(n)/L + phi).
For a fixed anchor pair (a, a+q) in class 0 and windows far above it, the chart set C ∩ (N, 2N+e] is (up to O(1)
boundary points) the phase-shifted class {x : frac(log2(x/N)/L + rho) in class-0 arcs}.  This script
 (1) lists, for every window phase rho, the holes of (N, 2N] (class-1 arcs, in lambda = log2(x/N)) and their W-H
     parameters (count, max width, min gap, clearances);
 (2) decides exactly (reflectors 0, 1 first) the chart windows (N, 2N+e] for rho = k/64, N in {128, 256, 512}.
usage: python3 theta_wh.py geom | python3 theta_wh.py sat N e"""
import sys, os, json, math, time
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
from r5_mus import build
ARCS = [float(x) for x in [F(2502, 7603), F(949, 3573), F(254, 9897), F(3283, 9867), F(428, 3665), F(1763, 7719), F(1735, 9617), F(394, 9865)]]
L = sum(ARCS); CUM = [0.0]
for a in ARCS: CUM.append(CUM[-1] + a / L)


def cls(u):                          # u = normalized phase in [0,1)
    for j in range(8):
        if u < CUM[j + 1]: return j % 2
    return 1


def holes(rho, top=1.0, step=1e-4):
    """class-1 arcs of the window lambda in (0, top] at phase rho: list of (start, end) in lambda (log2 units)"""
    out = []; lam = 0.0; cur = None
    while lam <= top + 1e-12:
        c = cls((lam / L + rho) % 1.0)
        if c == 1 and cur is None: cur = lam
        if c == 0 and cur is not None: out.append((cur, lam)); cur = None
        lam += step
    if cur is not None: out.append((cur, min(lam, top)))
    return [(round(a, 4), round(b, 4)) for a, b in out]


def params(hs):
    if not hs: return dict(count=0)
    w = max(b - a for a, b in hs); gaps = [hs[i + 1][0] - hs[i][1] for i in range(len(hs) - 1)]
    return dict(count=len(hs), max_width=round(w, 4), min_gap=round(min(gaps), 4) if gaps else None,
                clear_bottom=hs[0][0], clear_top=round(1 - hs[-1][1], 4))


def window(N, e, rho):
    return [x for x in range(N + 1, 2 * N + e + 1) if cls((math.log2(x / N) / L + rho) % 1.0) == 0]


if __name__ == '__main__':
    if sys.argv[1] == 'geom':
        rows = []
        for k in range(64):
            rho = k / 64; hs = holes(rho); p = params(hs); rows.append(dict(rho=rho, holes=hs, **p)); print(rows[-1])
        json.dump(rows, open(os.path.join(LOGS, 'theta_geom.json'), 'w'))
    else:
        N, e = int(sys.argv[2]), int(sys.argv[3])
        for k in range(64):
            rho = k / 64; W = window(N, e, rho); t0 = time.time()
            s, g = build(W, [0, 1]); sat = s.solve(assumptions=list(g))
            row = dict(exp='theta_wh', N=N, e=e, rho=rho, n=len(W), result='SAT' if sat else 'UNSAT', secs=round(time.time() - t0, 2),
                       **params(holes(rho, 1 + math.log2(1 + e / (2 * N)))))
            print(json.dumps(row), flush=True); open(os.path.join(LOGS, 'theta_wh.jsonl'), 'a').write(json.dumps(row) + '\n')
