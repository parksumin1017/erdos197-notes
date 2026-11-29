"""cegar.py M [--L 5] [--mods 3,4,8] [--amin 4] [--su_teams B] [--maxit N] [--tl secs] [--shrink]
Colouring-level search with learned order certificates (CEGAR):
  * colouring solver: only colouring constraints (alternating designation, gap>=3, cap, diffuse 1/4,
    ASPLIT mods) + learned no-goods;
  * order oracle: cex.Model (lazy transitivity, single-use for su_teams on all internal blocks) solved
    under the colouring as assumptions.  UNSAT -> the core (subset of membership literals) is a no-good:
    no colouring containing it admits AP-free orders with single use.  SAT -> genuine full witness.
Final UNSAT of the colouring solver = the same verdict as the full model, reached through certificates."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import argparse, sys, time, json
sys.path.insert(0, _ROOT)
import numpy as np
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195
from cex import Model, audit, save_witness, log

p = argparse.ArgumentParser()
p.add_argument("M", type=int); p.add_argument("--L", type=int, default=5)
p.add_argument("--mods", default="3,4,8"); p.add_argument("--amin", type=int, default=4)
p.add_argument("--su_teams", default="B"); p.add_argument("--maxit", type=int, default=100000)
p.add_argument("--tl", type=float, default=3000); p.add_argument("--shrink", action="store_true")
p.add_argument("--fixB1", default="")
a = p.parse_args()
M, L = a.M, a.L; mods = tuple(int(x) for x in a.mods.split(',') if x); desig = ("AB" * L)[:L]
m = Model(M, L, desig, gap=3, k=1, diffuse=True, single_use=True, su_teams=a.su_teams, asplit=mods,
          asplit_min=a.amin, eager=False)
# colouring solver over the SAME membership variables m.a[v]
cs = Cadical195(); top = [m.top + 10]
def atl(lits, k):
    if k <= 0: return
    e = CardEnc.atleast(lits=lits, bound=k, top_id=top[0], encoding=EncType.seqcounter); top[0] = max(top[0], e.nv)
    for c in e.clauses: cs.add_clause(c)
def atm(lits, k):
    e = CardEnc.atmost(lits=lits, bound=k, top_id=top[0], encoding=EncType.seqcounter); top[0] = max(top[0], e.nv)
    for c in e.clauses: cs.add_clause(c)
for i, b in enumerate(m.blocks):
    t = desig[i]; o = "B" if t == "A" else "A"
    atl([m.inT(t, v) for v in b], -(-len(b) // 4)); atm([m.inT(t, v) for v in b], len(b) // 2); atl([m.inT(o, v) for v in b], 1)
    for v in b:
        for g in (1, 2):
            if v + g <= b[-1]: cs.add_clause([-m.inT(t, v), -m.inT(t, v + g)])
    for mod in mods:
        if len(b) >= a.amin * mod:
            for c in range(mod):
                sec = [v for v in b if v % mod == c]; cs.add_clause([m.a[v] for v in sec]); cs.add_clause([-m.a[v] for v in sec])
if a.fixB1:
    P = set(int(x) for x in a.fixB1.split(','))
    for v in m.blocks[1]: cs.add_clause([m.inT("B", v)] if v in P else [-m.inT("B", v)])
t0 = time.time(); it = 0; core_sizes = []; verdict = None; B1pats = set()
while it < a.maxit and time.time() - t0 < a.tl:
    it += 1
    if not cs.solve():
        verdict = "UNSAT"; break
    mdl = cs.get_model(); S = set(l for l in mdl if l > 0)
    ass = [(m.a[v] if m.a[v] in S else -m.a[v]) for v in m.V]
    B1pats.add(tuple(v for v in m.blocks[1] if m.a[v] not in S))
    v, s, w = m.solve(assumptions=ass)
    if v == "SAT":
        verdict = "SAT"
        au = audit(w)
        save_witness(w, f"{_DATA}/witness/cegar_M{M}_L{L}_{'-'.join(map(str,mods))}.json")
        break
    core = [l for l in m.solver.get_core() if abs(l) in set(m.a.values())]
    if a.shrink:   # greedy shrink of the no-good
        i = 0
        while i < len(core):
            tr = core[:i] + core[i + 1:]
            if not m.solver.solve(assumptions=tr):
                nc = set(m.solver.get_core()); core = [l for l in tr if l in nc]
            else:
                i += 1
    core_sizes.append(len(core))
    cs.add_clause([-l for l in core])
    if it % 20 == 0:
        print(json.dumps({"it": it, "secs": round(time.time() - t0), "last_core": len(core),
                          "mean_core": round(sum(core_sizes) / len(core_sizes), 1), "B1_patterns_seen": len(B1pats)}), flush=True)
row = {"exp": "cegar", "M": M, "L": L, "mods": mods, "amin": a.amin, "su_teams": a.su_teams, "shrink": a.shrink,
       "fixB1": a.fixB1, "verdict": verdict or "TIMEOUT", "iterations": it, "secs": round(time.time() - t0, 1),
       "core_sizes_summary": [min(core_sizes), round(sum(core_sizes) / len(core_sizes), 1), max(core_sizes)] if core_sizes else None,
       "B1_patterns_seen": len(B1pats)}
if verdict == "SAT":
    row["witness"] = f"cegar_M{M}_L{L}_{'-'.join(map(str,mods))}.json"; row["double_duty"] = {t: len(au["double_duty"][t]) for t in "AB"}
log(row)
