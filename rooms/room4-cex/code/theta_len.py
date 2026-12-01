"""theta_len.py -- Round 7: how long must a θ class-0 chart window be to become UNSAT?  Windows (N, cN] of the
phase-shifted class 0, reflectors 0, 1 first, exact SAT, rho = k/32.  Records the holes of each UNSAT window.
usage: python3 theta_len.py N c1,c2,..."""
import sys, os, json, math, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
from r5_mus import build
from theta_wh import cls, L, holes, params
N = int(sys.argv[1]); cs = [float(c) for c in sys.argv[2].split(',')]
for c in cs:
    res = ''
    for k in range(32):
        rho = k / 32; W = [x for x in range(N + 1, int(c * N) + 1) if cls((math.log2(x / N) / L + rho) % 1.0) == 0]
        s, g = build(W, [0, 1]); sat = s.solve(assumptions=list(g)); res += 'S' if sat else 'U'
        row = dict(exp='theta_len', N=N, c=c, rho=rho, n=len(W), result='SAT' if sat else 'UNSAT',
                   holes=holes(rho, math.log2(c)))
        open(os.path.join(LOGS, 'theta_len.jsonl'), 'a').write(json.dumps(row) + '\n')
    print(N, c, res, flush=True)
