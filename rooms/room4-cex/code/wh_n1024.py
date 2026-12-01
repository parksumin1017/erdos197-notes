"""wh_n1024.py -- Round 7, task 2: boundary check of W-H(8,20,0.03,0.13,0.36) at N = 1024 (and 768) with the lazy
exact checker.  Pre-registered configurations: hypotheses satisfied (cases 1-6, 8), one control violating the
bottom clearance (case 7, expected SAT).
usage: python3 wh_n1024.py N"""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
from lazy_order import check
from chart_wh import window
N = int(sys.argv[1])
CASES = [(1, 8, [(0.05, 0.13), (0.55, 0.13)]), (2, 20, [(0.05, 0.13), (0.55, 0.13)]),
         (3, 8, [(0.03, 0.13), (0.52, 0.13)]), (4, 8, [(0.20, 0.13), (0.69, 0.13)]),
         (5, 8, [(0.30, 0.13), (0.84, 0.13)]), (6, 8, [(0.45, 0.13)]),
         (7, 8, [(0.0, 0.13), (0.55, 0.13)]), (8, 20, [(0.30, 0.13), (0.84, 0.13)])]
for cid, z, holes in CASES:
    W = window(N, 0, holes); t0 = time.time(); sat, rnd, added = check(W, [z, z + 1])
    row = dict(exp='wh_n1024', N=N, case=cid, z=z, holes=holes, n=len(W), result='SAT' if sat else 'UNSAT',
               rounds=rnd, trans_clauses=added, secs=round(time.time() - t0, 1))
    print(json.dumps(row), flush=True); open(os.path.join(LOGS, 'wh_n1024.jsonl'), 'a').write(json.dumps(row) + '\n')
