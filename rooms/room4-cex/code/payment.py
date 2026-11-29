"""payment.py M L [single_use 0/1] [diffuse 0/1] [desig]
Minimise total #displaced values (both teams, all seams) for the alternating
designation; log the optimum curve + save every improving witness."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, os, time
sys.path.insert(0, _ROOT)
from cex import *

M, L = int(sys.argv[1]), int(sys.argv[2])
su = int(sys.argv[3]) if len(sys.argv) > 3 else 1
df = int(sys.argv[4]) if len(sys.argv) > 4 else 0
desig = sys.argv[5] if len(sys.argv) > 5 else ("AB" * L)[:L]
os.makedirs(_DATA + '/witness', exist_ok=True)
t0 = time.time()
payer = int(sys.argv[6]) if len(sys.argv) > 6 else 0
lag = int(sys.argv[7]) if len(sys.argv) > 7 else 0
mods = tuple(int(x) for x in sys.argv[8].split(',')) if len(sys.argv) > 8 and sys.argv[8] != '-' else ()
m = Model(M, L, desig, gap=3, k=1, diffuse=bool(df), single_use=bool(su), payer_only=bool(payer), eager=True, lag=lag, asplit=mods)
lits = [m.D[t][u] for t in "AB" for u in m.D[t]]
tot = m.totalizer(lits, len(lits))
log({"exp": "payment_build", "M": M, "L": L, "desig": desig, "su": su, "diffuse": df,
     "nvars": m.top, "ncls0": m.ncls0, "secs": round(time.time() - t0, 1)})
bound = None
best = None
while True:
    ass = [] if bound is None else [-tot.rhs[bound]]
    v, s, w = m.solve(assumptions=ass)
    if v != "SAT":
        log({"exp": "payment_final", "M": M, "L": L, "desig": desig, "su": su, "diffuse": df,
             "payer": payer, "lag": lag, "asplit": mods, "verdict_below": v, "below": bound, "opt_total_disp": best, "secs": s})
        break
    a = audit(w, gap=3, k=1)
    nd = {t: [len(x) for x in a["disp"][t]] for t in "AB"}
    total = sum(sum(x) for x in nd.values())
    best = total
    tag = f"M{M}_L{L}_{desig}_su{su}_d{df}_p{payer}_lag{lag}_as{'-'.join(map(str,mods))}_disp{total}"
    save_witness(w, f"{_DATA}/witness/{tag}.json")
    log({"exp": "payment_step", "M": M, "L": L, "desig": desig, "su": su, "diffuse": df, "payer": payer, "lag": lag, "asplit": mods,
         "total_disp": total, "disp_per_team_seam": nd, "inv_counts": a["inv_counts"],
         "double_duty": {t: len(a["double_duty"][t]) for t in "AB"},
         "minority_sizes": a["minority_sizes"], "secs": s})
    if total == 0:
        break
    bound = total - 1
