"""chain2.py M L [--desig D] [--pay A,B,AB,...] [--asplit 3,4] [--asplit_min 4]
           [--nosu] [--minfrac 4] [--seam_cap b] [--fix w.json] [--tl secs] [--tag x]
Single decision run of the chunked witness model; witness audited by cex.audit."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import argparse, os, sys, time
sys.path.insert(0, _ROOT)
from cex import audit, save_witness, load_witness, log
from cex2 import Model2

p = argparse.ArgumentParser()
p.add_argument("M", type=int); p.add_argument("L", type=int)
p.add_argument("--desig"); p.add_argument("--pay")
p.add_argument("--asplit", default=""); p.add_argument("--asplit_min", type=int, default=4)
p.add_argument("--nosu", action="store_true"); p.add_argument("--minfrac", type=int, default=4)
p.add_argument("--seam_cap", type=int); p.add_argument("--fix"); p.add_argument("--fixblocks", type=int)
p.add_argument("--tl", type=float); p.add_argument("--eager", type=int, default=0); p.add_argument("--tag", default="")
a = p.parse_args()
desig = a.desig or ("AB" * a.L)[:a.L]
pay = a.pay.split(",") if a.pay else None
mods = tuple(int(x) for x in a.asplit.split(",") if x)
t0 = time.time()
m = Model2(a.M, a.L, desig, pay=pay, asplit=mods, asplit_min=a.asplit_min,
           single_use=not a.nosu, minfrac=a.minfrac, eager_max=a.eager)
if a.seam_cap is not None:
    for t in "AB":
        for i in range(a.L - 1):
            lits = [m.D[t][u] for u in m.blocks[i] if u in m.D[t]]
            if lits:
                m.cap(lits, a.seam_cap)
if a.fix:
    w0 = load_witness(a.fix)
    col = w0["col"]
    if a.fixblocks is not None:
        lim = a.M * 2 ** a.fixblocks
        col = {v: c for v, c in col.items() if v <= lim}
    m.fix_coloring(col)
build = round(time.time() - t0, 1)
v, s, w = m.solve(time_limit=a.tl)
row = {"exp": "chain2", "M": a.M, "L": a.L, "desig": desig, "pay": m.pay, "asplit": mods,
       "asplit_min": a.asplit_min, "su": not a.nosu, "minfrac": a.minfrac, "seam_cap": a.seam_cap,
       "fix": a.fix, "fixblocks": a.fixblocks, "verdict": v, "secs": s, "build": build,
       "trans": m.added_trans, "tag": a.tag}
if w:
    au = audit(w)
    # asplit audit
    for mod in mods:
        for blk in m.blocks:
            if len(blk) >= a.asplit_min * mod:
                for c in range(mod):
                    sec = {w["col"][x] for x in blk if x % mod == c}
                    assert len(sec) == 2, f"asplit fail mod {mod}"
    row["disp_per_team_seam"] = {t: [len(x) for x in au["disp"][t]] for t in "AB"}
    row["inv_counts"] = au["inv_counts"]
    row["minority_sizes"] = au["minority_sizes"]
    row["double_duty"] = {t: len(au["double_duty"][t]) for t in "AB"}
    name = (f"c2_M{a.M}_L{a.L}_{desig}_pay{'-'.join(m.pay)}_as{'-'.join(map(str, mods))}"
            f"_su{int(not a.nosu)}_f{a.minfrac}{a.tag}.json")
    os.makedirs(_DATA + '/witness', exist_ok=True)
    save_witness(w, _DATA + '/witness/' + name)
    row["witness"] = name
log(row)
