"""ext5.py : for every witness/s4_M12_*.json not yet tested, fix its 4-block colouring and decide the
5-block extension (block 4 free) with single use on team B only, then (if UNSAT) both teams, and no single use."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, glob, json, os, time
sys.path.insert(0, _ROOT)
from cex import *
done = set()
if os.path.exists(_DATA + '/logs/ext5_done.txt'):
    done = set(open(_DATA + '/logs/ext5_done.txt').read().split())
files = [sys.argv[1]] if len(sys.argv) > 1 else sorted(glob.glob(_DATA + '/witness/s4_M12_*.json'), key=os.path.getmtime)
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
    open(_DATA + '/logs/ext5_done.txt', 'a').write(nm + "\n")
