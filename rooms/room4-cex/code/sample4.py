"""sample4.py M tag split : sample 4-block (ABAB) witnesses (free payer, su both teams, diffuse,
ASPLIT 3,4,8, eager), each with a NEW block-1 pattern for B (previous patterns blocked).
split = 'in:v' or 'out:v' forces value v of block 1 to be B / not B (to split work between processes)."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, time, os, numpy as np
sys.path.insert(0, _ROOT)
from cex import *
M = int(sys.argv[1]); tag = sys.argv[2]; split = sys.argv[3] if len(sys.argv) > 3 else ""
tl = float(sys.argv[4]) if len(sys.argv) > 4 else 6000
m = Model(M, 4, "ABAB", gap=3, k=1, diffuse=True, single_use=True, asplit=(3, 4, 8), eager=True)
if split:
    kind, v = split.split(":"); v = int(v)
    m.add([m.inT("B", v)] if kind == "in" else [-m.inT("B", v)])
t0 = time.time(); n = 0
while time.time() - t0 < tl:
    vv, s, w = m.solve()
    if vv != "SAT":
        log({"exp": "sample4", "M": M, "tag": tag, "split": split, "step": "exhausted", "verdict": vv, "n": n}); break
    n += 1
    b1 = [v for v in m.blocks[1] if w["col"][v] == "B"]
    name = f"s4_M{M}_{tag}_{n}.json"; save_witness(w, _DATA + "/witness/" + name)
    log({"exp": "sample4", "M": M, "tag": tag, "split": split, "n": n, "B1": b1, "secs": s, "witness": name})
    m.add([(m.inT("B", v) if w["col"][v] == "A" else -m.inT("B", v)) for v in m.blocks[1]])
