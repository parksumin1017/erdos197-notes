"""Resumable job runner for parametric ODD-KILL coverage.
state file: {"pending": [[cell, residues, depth], ...], "done": [[cell, residues_proved, maxS], ...],
             "unresolved": [[cell, residues], ...]}
usage: python3 fanjobs.py init STATE WORKERS     (creates STATE.0 .. STATE.{W-1})
       python3 fanjobs.py run STATE.k SECONDS MAXDEPTH"""
import sys, json, time
from fractions import Fraction as Fr
import fanadapt
from fanadapt import attempt, split, inside_cor, RES_ALL

def grid():
    cells = []
    qs = []
    a = 0.001
    while a < 0.47:
        qs.append((a, min(a + 0.06, 0.47))); a += 0.055
    for (a, b) in qs:
        cells.append([a, b, 0.0, 0.011, True])
        c = 0.01
        while c < 0.47 - a:
            d = min(c + 0.05, 0.47 - a)
            if d - c > 0.005: cells.append([a, b, c, d, False])
            c += 0.045
    return [c for c in cells if not inside_cor(*c[:4])]

def load(p): return json.load(open(p))

EXTRA_ODD = [[0.27,0.35,0.01,0.10,False],[0.34,0.43,0.01,0.10,False],
         [0.0,0.09,0.01,0.06,False],[0.0,0.09,0.05,0.10,False],[0.0,0.09,0.09,0.14,False],[0.0,0.09,0.13,0.20,False],
         [0.16,0.25,0.0,0.011,True],[0.16,0.25,0.01,0.06,False],[0.16,0.25,0.09,0.14,False],[0.16,0.25,0.19,0.30,False],
         [0.24,0.33,0.09,0.14,False],[0.16,0.25,0.05,0.10,False],[0.16,0.25,0.13,0.20,False],[0.24,0.33,0.05,0.10,False],
         [0.0,0.09,0.29,0.40,False]]

def proved_cells(prefix):
    import collections
    by = collections.defaultdict(list)
    for k in (0, 1):
        try:
            st = json.load(open(f'{prefix}.{k}'))
        except Exception:
            continue
        for cell, proved, S in st['done']:
            for r in proved: by[tuple(r)].append(cell)
    if 'even' not in prefix:
        for c in EXTRA_ODD:
            for r in RES_ALL: by[r].append(c)
    return by

def cell_covered(cell, cells, h=0.004):
    a, b, c, d, free = cell
    x = a + h / 2
    while x < b:
        y = (0 if free else c) + h / 2
        while y < d:
            if 7 * x + 10 * y > 2.0 and y <= 0.47 - x:
                if not any(A < x < B and ((F and 0 <= y < D) or (C < y < D)) for A, B, C, D, F in cells):
                    return False
            y += h
        x += h
    return True
def save(p, s): json.dump(s, open(p, 'w'))

if __name__ == '__main__':
    if sys.argv[1] == 'init':
        W = int(sys.argv[3]); cells = grid()
        for k in range(W):
            save(f'{sys.argv[2]}.{k}', {'pending': [[c, RES_ALL, 0] for c in cells[k::W]], 'done': [], 'unresolved': []})
        print('cells', len(cells))
    else:
        if 'even' in sys.argv[2]: fanadapt.EVEN_N['on'] = True
        p = sys.argv[2]; budget = float(sys.argv[3]); maxdepth = int(sys.argv[4]); t_end = time.time() + budget
        st = load(p)
        while st['pending'] and time.time() < t_end:
            cell, res, depth = st['pending'].pop(0)
            res = [tuple(r) for r in res]
            if inside_cor(*cell[:4]): save(p, st); continue
            pc = proved_cells(p.rsplit('.', 1)[0])
            res = [r for r in res if not cell_covered(cell, pc.get(r, []))]
            if not res:
                save(p, st); print(f'skip(covered) {cell}', flush=True); continue
            t0 = time.time()
            probe = res[::max(1, len(res)//4)][:4]
            pf, _ = attempt(tuple(cell), probe) if len(res) > 8 else ([], 0)
            if len(res) > 8 and len(pf) >= 3:
                fails, S = list(res), 0          # fast fail: split without running the rest
            else:
                fails, S = attempt(tuple(cell), res)
            proved = [r for r in res if r not in fails]
            st['done'].append([cell, proved, str(S)])
            if fails:
                if depth < maxdepth:
                    for sc in split(tuple(cell)): st['pending'].append([list(sc), fails, depth + 1])
                else:
                    st['unresolved'].append([cell, fails])
            save(p, st)
            print(f'd{depth} q[{cell[0]:.3f},{cell[1]:.3f}] g[{cell[2]:.3f},{cell[3]:.3f}]{"F" if cell[4] else ""} {len(proved)}/{len(res)} ({time.time()-t0:.0f}s)', flush=True)
        print('pending', len(st['pending']), 'unresolved', len(st['unresolved']), flush=True)
