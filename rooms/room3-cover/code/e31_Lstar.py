"""e31: L*(h) = least L such that Π = X ∩ [1, L] yields a contradiction in the window (2^h, 2^(h+2)] (fast engine).
Also records the minimum number of reflectors (greedy reduction of Π = X∩[1,L*]).  Confirmation-only run (item 1d).
usage: python3 e31_Lstar.py base eps team h_lo h_hi Lmax"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
from theoremC import colour
from e28_core import fast_contra
base, eps, team, hlo, hhi, Lmax = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
col, _ = colour(base, eps, 1, hhi + 2)
for h in range(hlo, hhi + 1):
    t0 = time.time()
    W = [v for v in range(2 ** h + 1, 2 ** (h + 2) + 1) if col[v] == team]
    X = [z for z in range(1, Lmax + 1) if col[z] == team]
    lo, hi = 0, len(X)
    if not fast_contra(W, X, col, team):
        r = dict(exp='e31', base=base, eps=eps, team=team, h=h, Lstar=None, Lmax=Lmax, secs=round(time.time() - t0, 1))
    else:
        while hi - lo > 1:            # least prefix count n with contradiction (monotone in Π)
            mid = (lo + hi) // 2
            if fast_contra(W, X[:mid], col, team): hi = mid
            else: lo = mid
        P = X[:hi]
        for z in list(P):
            tr = [w for w in P if w != z]
            if tr and fast_contra(W, tr, col, team): P = tr
        r = dict(exp='e31', base=base, eps=eps, team=team, h=h, Lstar=X[hi - 1], n_prefix=hi, min_refl_greedy=P, secs=round(time.time() - t0, 1))
    print(json.dumps(r), flush=True)
    open('data/e31_Lstar.jsonl', 'a').write(json.dumps(r) + '\n')
