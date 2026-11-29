"""Adaptive cone refinement for parametric ODD-KILL on Kasel's double-fan theory.
Domain: q/N in [qlo, qhi], g/N in [0, 0.47 - q/N]; skip cells inside Kasel's COR (7q + 10g <= 2N).
A cell = (a, b, c, d, free) with q/N in [a,b], g/N in [c,d]; free=True means g starts at 0 (free rays).
Each cell is run for a list of residue triples (rM, rq, rg); failures are retried on the 4 sub-cells."""
import sys, time, json, signal
class _TO(Exception): pass
def _h(sig, frm): raise _TO()
signal.signal(signal.SIGALRM, _h)
from fanprove3 import run

RES_ALL = [(rM, rq, rg) for rM in range(8) for rq in range(8) for rg in (1, 3, 5, 7)]
EPS = 0.004   # overlap between neighbouring sub-cells (so that interior points have all ray coefficients large)

def inside_cor(a, b, c, d):
    return 7 * b + 10 * d <= 2.0

def split(cell):
    a, b, c, d, free = cell
    m1 = (a + b) / 2; m2 = (c + d) / 2
    return [(a, m1 + EPS, c, m2 + EPS, free), (m1 - EPS, b, c, m2 + EPS, free),
            (a, m1 + EPS, m2 - EPS, d, False), (m1 - EPS, b, m2 - EPS, d, False)]

EVEN_N = {'on': False}
def attempt(cell, residues):
    a, b, c, d, free = cell
    fails = []; maxS = 0
    for (rM, rq, rg) in residues:
        try:
            signal.alarm(8)
            ok, S, n, st, t = run(rM, rq, rg, max(a, 0.001), b, c, d, freeg=free, scale=1000 if a < 0.05 else 200, evenN=EVEN_N['on'])
        except Exception as e:
            ok = False
        finally:
            signal.alarm(0)
        if ok: maxS = max(maxS, S)
        else: fails.append((rM, rq, rg))
    return fails, maxS

if __name__ == '__main__':
    cells = json.loads(sys.argv[1]); maxdepth = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    queue = [(tuple(c), RES_ALL, 0) for c in cells]
    proved_cells = 0; unresolved = []
    while queue:
        cell, res, depth = queue.pop(0)
        a, b, c, d, free = cell
        if inside_cor(a, b, c, d):
            print(f'SKIP(COR) {cell}', flush=True); continue
        t0 = time.time(); fails, S = attempt(cell, res)
        print(f'depth{depth} q/N[{a:.3f},{b:.3f}] g/N[{c:.3f},{d:.3f}]{"F" if free else ""}: {len(res)-len(fails)}/{len(res)} maxS={S} ({time.time()-t0:.0f}s)', flush=True)
        if fails:
            if depth < maxdepth:
                for sc in split(cell): queue.append((sc, fails, depth + 1))
            else:
                unresolved.append((cell, fails))
    print('UNRESOLVED:', json.dumps([(c, len(f)) for c, f in unresolved]), flush=True)
