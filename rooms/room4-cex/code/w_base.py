"""w_base.py -- Round 9 §1: Sigma(Pi, M, c) = Pi first, Pi ∪ (A ∩ (M, cM]) with no monotone 3-AP; exact (eager
for <= 300 values, lazy transitivity otherwise), 1800 s cap per decision (process timeout).
usage: python3 w_base.py Pi(comma) c Ms(comma)"""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from w_common import window
from kron_common import check
Pi = tuple(int(x) for x in sys.argv[1].split(',')); c = float(sys.argv[2])
for M in [int(m) for m in sys.argv[3].split(',')]:
    W = [x for x in window(M, c) if x not in Pi]; t0 = time.time(); sat = check(W, Pi)
    row = dict(exp='w_base', Pi=list(Pi), c=c, M=M, n=len(W), result='SAT' if sat else 'UNSAT', secs=round(time.time() - t0, 1))
    print(json.dumps(row), flush=True)
    open(os.path.join(HERE, 'logs', 'w_base.jsonl'), 'a').write(json.dumps(row) + '\n')
