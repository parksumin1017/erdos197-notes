"""chart_transfer.py -- Round 6: do the actual rot8irr hole patterns (r6_anchor rows) decide UNSAT at chart level,
independent of the height?  For each recorded arc set, chart window (N, 2N + e] minus the arcs, reflector pair (z, z+1),
N in {128, 256, 512}; predicted UNSAT iff no arc meets lambda ≡ 0 (bottom or the overshoot above 2N).
usage: python3 chart_transfer.py z e"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
from chart_wh import run
z, e = int(sys.argv[1]), int(sys.argv[2])
seen = set()
for l in open(os.path.join(LOGS, 'r6_anchor.jsonl')):
    r = json.loads(l); key = tuple(map(tuple, r['holes']))
    if key in seen: continue
    seen.add(key)
    holes = [(a % 1.0, b - a) for a, b in r['holes']]
    meets0 = any(a <= 0.01 or b >= 0.99 for a, b in r['holes'])
    for N in (128, 256, 512):
        row = run((z, z + 1), N, e, holes, f'transfer from rot8irr q{r["q"]} h{r["h"]} r{r["r"]} actual={r["result"]}')
        print(N, r['h'], r['r'], 'meets0' if meets0 else 'clear', 'actual', r['result'], 'chart', row['result'], row['n'], row['secs'], flush=True)
