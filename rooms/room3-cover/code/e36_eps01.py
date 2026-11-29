"""e36: R18 windows re-tested on the Theorem C colouring that satisfies R13's hypotheses: ε_t = 1/10 fixed
(eps rule 'const:0.1', arcs rotate by ε/2 per own block, Σε = ∞), bases det34 and rand345.  Records per-block
minority density (must be ≥ 1/4 for R13/R20's density hypothesis) and the bridge+AP+TR propagation verdict.
usage: python3 e36_eps01.py base seed a b team Pmax"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
from theoremC import colour
from e28_core import fast_contra
base, seed, a, b, team, Pmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], int(sys.argv[6])
eps = sys.argv[7] if len(sys.argv) > 7 else 'const:0.1'
col, holes = colour(base, eps, seed, b)
dens = {}
for t in range(a, b):
    own = 'A' if t % 2 else 'B'
    dens[t] = round(sum(1 for v in range(2 ** t + 1, 2 ** (t + 1) + 1) if col[v] == own) / 2 ** t, 4)
t0 = time.time()
W = [v for v in range(2 ** a + 1, 2 ** b + 1) if col[v] == team]
Pi = [z for z in range(1, Pmax + 1) if col[z] == team]
c = fast_contra(W, Pi, col, team)
r = dict(exp='e36', base=base, seed=seed, eps=eps, team=team, window=[a, b], Pmax=Pmax, contradiction=c,
         minority_density=dens, min_density=min(dens.values()), density_ge_quarter=min(dens.values()) >= 0.25,
         holes={t: [round(x, 4) if isinstance(x, float) else x for x in holes[t][:3]] for t in range(a, b) if t in holes},
         n_window=len(W), secs=round(time.time() - t0, 1))
print(json.dumps(r), flush=True)
open('data/e36_eps01.jsonl', 'a').write(json.dumps(r) + '\n')
