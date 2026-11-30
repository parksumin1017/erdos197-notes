"""r6_cor3check.py -- Round 6: is a colouring inside main chart_lemma Cor. 3's reach?  Per block O_h and per class
r mod q (q = 4, 8), the smallest number of exceptions (values of the class section NOT owned by the section's
majority owner).  Cor. 3 kills a team that owns a class section up to C exceptions in infinitely many blocks (fixed C).
usage: python3 r6_cor3check.py colouring h_lo h_hi"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
import r4_alt
kind, hlo, hhi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); col = r4_alt.make(kind, hhi + 2); out = []
for h in range(hlo, hhi + 1):
    best = None
    for q in (4, 8):
        for r in range(q):
            sec = [v for v in range(2 ** h + 1, 2 ** (h + 1) + 1) if v % q == r]
            for X in 'AB':
                ex = sum(1 for v in sec if col[v] != X)
                if best is None or ex < best[0]: best = (ex, q, r, X, len(sec))
    out.append(dict(h=h, min_exceptions=best[0], q=best[1], r=best[2], team=best[3], section=best[4])); print(out[-1], flush=True)
open(os.path.join(LOGS, 'r6_cor3check.jsonl'), 'a').write(json.dumps(dict(colouring=kind, rows=out)) + '\n')
