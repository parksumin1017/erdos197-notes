"""e32: robustness of the bridge+AP+TR contradiction (item 2): Π = X ∩ [1, Pmax], windows (2^a, 2^b].
usage: python3 e32_robust.py  (fixed grid)"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
from theoremC import colour
from e28_core import fast_contra
grid = [('det34', 'kappa/t:1', 1), ('det34', 'const:0.1', 1), ('rand345', 'kappa/t:6', 1), ('rand345', 'none', 1), ('rand345', 'kappa/t:6', 2)]
for base, eps, seed in grid:
    col, holes = colour(base, eps, seed, 14)
    for team in 'AB':
        for (a, b) in [(11, 13), (12, 14)]:
            for Pmax in (16, 64):
                t0 = time.time()
                W = [v for v in range(2 ** a + 1, 2 ** b + 1) if col[v] == team]
                Pi = [z for z in range(1, Pmax + 1) if col[z] == team]
                c = fast_contra(W, Pi, col, team)
                r = dict(exp='e32', base=base, eps=eps, seed=seed, team=team, window=[a, b], Pmax=Pmax, contradiction=c, secs=round(time.time() - t0, 1))
                print(json.dumps(r), flush=True); open('data/e32_robust.jsonl', 'a').write(json.dumps(r) + '\n')
