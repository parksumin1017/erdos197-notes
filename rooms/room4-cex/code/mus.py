"""mus.py M L mods [amin] : group-level unsat core of the free-payer single-use model.
Groups (each behind a selector literal): ASPLIT (mod, block), diffuse floor (block),
single-use (team, block).  Gap>=3, minority cap, k=1 floor, AP-freeness are hard.
Prints the core returned by CaDiCaL, then greedily tries to drop each core group."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, time, json
sys.path.insert(0, _ROOT)
from cex import *

M, L = int(sys.argv[1]), int(sys.argv[2])
mods = tuple(int(x) for x in sys.argv[3].split(','))
amin = int(sys.argv[4]) if len(sys.argv) > 4 else 4
desig = ("AB" * L)[:L]
m = Model(M, L, desig, gap=3, k=1, diffuse=False, single_use=False, eager=True)
groups = {}
def sel(name):
    s = m._new(); groups[s] = name; return s
for mod in mods:
    for i, blk in enumerate(m.blocks):
        if len(blk) < amin * mod:
            continue
        s = sel(f"asplit mod{mod} B{i}")
        for c in range(mod):
            sec = [v for v in blk if v % mod == c]
            m.add([-s] + [m.a[v] for v in sec]); m.add([-s] + [-m.a[v] for v in sec])
for i, blk in enumerate(m.blocks):
    t = desig[i]; q = -(-len(blk) // 4)
    s = sel(f"diffuse B{i}")
    enc = CardEnc.atleast(lits=[m.inT(t, v) for v in blk], bound=q, top_id=m.top, encoding=EncType.seqcounter)
    m.top = max(m.top, enc.nv)
    for c in enc.clauses:
        m.add([-s] + c)
for t in "AB":
    for i in range(1, L - 1):
        s = sel(f"su {t} B{i}")
        for v in m.blocks[i]:
            m.add([-s, -m.D[t][v], -m.H[t][v]])
names = {v: k for k, v in groups.items()}
active = list(groups)
t0 = time.time()
ok = m.solver.solve(assumptions=active)
row = {"exp": "mus", "M": M, "L": L, "mods": mods, "amin": amin, "all_groups_verdict": "SAT" if ok else "UNSAT",
       "secs": round(time.time() - t0, 1)}
if ok:
    log(row); sys.exit()
core = [groups[l] for l in m.solver.get_core() if l in groups]
row["core"] = core
log(dict(row, step="core"))
# deletion-based minimisation over core groups
keep = [names[g] for g in core]
for g in list(core):
    trial = [s for s in keep if groups[s] != g]
    t1 = time.time()
    r = m.solver.solve(assumptions=trial)
    st = "SAT" if r else "UNSAT"
    if not r:
        keep = [s for s in trial if s in set(m.solver.get_core() or trial)] or trial
    log({"exp": "mus", "M": M, "L": L, "mods": mods, "step": "drop", "group": g, "without_it": st,
         "secs": round(time.time() - t1, 1), "remaining": [groups[s] for s in keep]})
log({"exp": "mus", "M": M, "L": L, "mods": mods, "step": "final", "minimal_core": [groups[s] for s in keep]})
