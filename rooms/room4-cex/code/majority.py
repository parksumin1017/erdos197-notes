"""majority.py M L centre [--asplit 4,8] [--amin 4] [--nosu] [--payer_free]
Minimise the displaced-value count of the MAJORITY team of block `centre` at the two seams
of the window (centre-1, centre, centre+1); everything else free.  Logs the optimum curve."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import argparse, sys, time
sys.path.insert(0, _ROOT)
from cex import *
p = argparse.ArgumentParser()
p.add_argument("M", type=int); p.add_argument("L", type=int); p.add_argument("centre", type=int)
p.add_argument("--asplit", default=""); p.add_argument("--amin", type=int, default=4)
p.add_argument("--nosu", action="store_true"); p.add_argument("--qs", type=int, default=0); p.add_argument("--tl", type=float, default=1e9)
a = p.parse_args()
desig = ("AB" * a.L)[:a.L]; c = a.centre
maj = "B" if desig[c] == "A" else "A"
mods = tuple(int(x) for x in a.asplit.split(",") if x)
m = Model(a.M, a.L, desig, gap=3, k=1, diffuse=True, single_use=not a.nosu, asplit=mods,
          asplit_min=a.amin, eager=True, qs=a.qs)
lits = [m.D[maj][u] for s in (c - 1, c) for u in m.blocks[s]]
tot = m.totalizer(lits, len(lits))
base = {"exp": "majority", "M": a.M, "L": a.L, "centre": c, "maj": maj, "asplit": mods,
        "amin": a.amin, "su": not a.nosu, "qs": a.qs}
bound = None; best = None; t0 = time.time()
while True:
    if time.time() - t0 > a.tl:
        log(dict(base, step="final", verdict_below="TIMEOUT", below=bound, best=best)); break
    v, s, w = m.solve(assumptions=[] if bound is None else [-tot.rhs[bound]])
    if v != "SAT":
        log(dict(base, step="final", verdict_below=v, below=bound, best=best, secs=s)); break
    au = audit(w)
    val = len(au["disp"][maj][c - 1]) + len(au["disp"][maj][c])
    best = val
    nm = f"maj_M{a.M}_L{a.L}_c{c}_as{'-'.join(map(str,mods))}m{a.amin}_q{a.qs}_su{int(not a.nosu)}_v{val}.json"
    save_witness(w, _DATA + "/witness/" + nm)
    log(dict(base, step="sat", maj_disp=val, disp={t: [len(x) for x in au["disp"][t]] for t in "AB"},
             minority_sizes=au["minority_sizes"], double_duty={t: len(au["double_duty"][t]) for t in "AB"},
             secs=s, witness=nm))
    if val == 0: break
    bound = val - 1
