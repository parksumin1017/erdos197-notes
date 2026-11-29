"""chain.py: single decision run of the witness model.
usage: chain.py M L [--desig D] [--payer] [--asplit 4,8] [--su] [--diffuse]
                [--seam_cap b]  (per team per seam displaced <= b)
                [--fix witness.json] (fix the colouring of the witness's blocks)
"""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import argparse, os, sys, time
sys.path.insert(0, _ROOT)
from cex import *

p = argparse.ArgumentParser()
p.add_argument("M", type=int); p.add_argument("L", type=int)
p.add_argument("--desig"); p.add_argument("--payer", action="store_true")
p.add_argument("--asplit", default=""); p.add_argument("--asplit_min", type=int, default=4)
p.add_argument("--su", action="store_true"); p.add_argument("--diffuse", action="store_true")
p.add_argument("--seam_cap", type=int); p.add_argument("--fix")
p.add_argument("--tag", default=""); p.add_argument("--eager", action="store_true"); p.add_argument("--lag", type=int, default=0); p.add_argument("--qs", type=int, default=0); p.add_argument("--both", default=""); p.add_argument("--su_blocks", default=""); p.add_argument("--su_teams", default="AB"); p.add_argument("--gap", type=int, default=3); p.add_argument("--minfrac", type=int, default=4)
a = p.parse_args()
desig = a.desig or ("AB" * a.L)[:a.L]
mods = tuple(int(x) for x in a.asplit.split(",") if x)
t0 = time.time()
su_arg = (tuple(int(x) for x in a.su_blocks.split(',')) if a.su_blocks else a.su)
m = Model(a.M, a.L, desig, gap=a.gap, minfrac=a.minfrac, k=1, diffuse=a.diffuse, single_use=su_arg,
          payer_only=a.payer, asplit=mods, asplit_min=a.asplit_min, eager=a.eager, lag=a.lag, qs=a.qs, su_teams=a.su_teams, both=tuple(int(x) for x in a.both.split(",") if x))
if a.seam_cap is not None:
    for t in "AB":
        for i in range(a.L - 1):
            enc = CardEnc.atmost(lits=m.disp_lits(t, i), bound=a.seam_cap, top_id=m.top,
                                 encoding=EncType.seqcounter)
            m.top = max(m.top, enc.nv)
            for c in enc.clauses:
                m.add(c)
if a.fix:
    w0 = load_witness(a.fix)
    m.fix_coloring(w0["col"])
v, s, w = m.solve()
row = {"exp": "chain", "M": a.M, "L": a.L, "desig": desig, "payer": a.payer, "asplit": mods,
       "asplit_min": a.asplit_min, "su": a.su, "diffuse": a.diffuse, "seam_cap": a.seam_cap,
       "fix": a.fix, "lag": a.lag, "qs": a.qs, "both": a.both, "su_blocks": a.su_blocks, "su_teams": a.su_teams, "gap": a.gap, "minfrac": a.minfrac, "verdict": v, "secs": s, "build": round(time.time() - t0 - s, 1),
       "trans": m.added_trans, "tag": a.tag}
if w:
    au = audit(w)
    row["disp_per_team_seam"] = {t: [len(x) for x in au["disp"][t]] for t in "AB"}
    row["inv_counts"] = au["inv_counts"]
    row["minority_sizes"] = au["minority_sizes"]
    row["double_duty"] = {t: len(au["double_duty"][t]) for t in "AB"}
    name = f"chain_M{a.M}_L{a.L}_{desig}_p{int(a.payer)}_as{'-'.join(map(str,mods))}_su{int(a.su)}_d{int(a.diffuse)}{a.tag}.json"
    os.makedirs(_DATA + '/witness', exist_ok=True)
    save_witness(w, _DATA + '/witness/' + name)
    row["witness"] = name
log(row)
