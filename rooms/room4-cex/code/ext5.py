"""ext5.py : for every witness/s4_M12_*.json not yet tested, fix its 4-block colouring and decide the
5-block extension (block 4 free) with single use on team B only, then (if UNSAT) both teams, and no single use."""
import sys, glob, json, os, time
sys.path.insert(0, '/root/gapafford_cex')
from cex import *
done = set()
if os.path.exists('/root/gapafford_cex/logs/ext5_done.txt'):
    done = set(open('/root/gapafford_cex/logs/ext5_done.txt').read().split())
files = [sys.argv[1]] if len(sys.argv) > 1 else sorted(glob.glob('/root/gapafford_cex/witness/s4_M12_*.json'), key=os.path.getmtime)
for f in files:
    nm = os.path.basename(f)
    if nm in done: continue
    w = load_witness(f); b1 = [v for v in range(25, 49) if w["col"][v] == "B"]
    res = {}
    for su, teams in (("B", "B"), ("off", None)):
        m = Model(12, 5, "ABABA", gap=3, k=1, diffuse=True, single_use=(teams is not None),
                  su_teams=(teams or "AB"), asplit=(3, 4, 8), eager=True)
        m.fix_coloring(w["col"])
        v, s, ww = m.solve(); res[su] = (v, s)
        del m
    log({"exp": "ext5", "witness": nm, "B1": b1, "su_B": res["B"], "su_off": res["off"]})
    open('/root/gapafford_cex/logs/ext5_done.txt', 'a').write(nm + "\n")
