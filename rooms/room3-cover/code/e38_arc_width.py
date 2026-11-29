"""e38: L*_arc(h) = least log-arc width L such that, for SOME start α (grid of 20), the team's values of the window
(2^h, 2^(h+2)] with λ ∈ [α, α+L) already give a contradiction (Π = X ∩ [1,64]).  Bisection on L (7 steps) in
[0.02, 1].  Colouring: det34, ε = 1/10 fixed (R13 hypotheses).  Confirmation of the dependence table only (item 1d).
usage: python3 e38_arc_width.py team h_lo h_hi"""
import sys, os, json, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
from theoremC import colour
from e28_core import fast_contra
team, hlo, hhi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
col, _ = colour('det34', 'const:0.1', 1, hhi + 2)
Pi = [z for z in range(1, 65) if col[z] == team]
for h in range(hlo, hhi + 1):
    t0 = time.time()
    W = [(v, math.log2(v) % 1) for v in range(2 ** h + 1, 2 ** (h + 2) + 1) if col[v] == team]
    def ok(L):
        for j in range(20):
            al = j / 20
            if fast_contra([v for v, l in W if (l - al) % 1 < L], Pi, None, None): return al
        return None
    lo, hi = 0.02, 1.0001
    if ok(hi) is None: r = dict(h=h, Lstar=None)
    else:
        for _ in range(7):
            mid = (lo + hi) / 2
            if ok(mid) is not None: hi = mid
            else: lo = mid
        r = dict(h=h, Lstar_upper=round(hi, 4), Lstar_lower=round(lo, 4), alpha=ok(hi))
    r.update(exp='e38', team=team, secs=round(time.time() - t0, 1)); print(json.dumps(r), flush=True)
    open('data/e38_arc_width.jsonl', 'a').write(json.dumps(r) + '\n')
