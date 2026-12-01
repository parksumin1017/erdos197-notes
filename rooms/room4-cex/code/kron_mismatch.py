"""kron_mismatch.py -- Round 8, task B: phase mismatch between reflectors and window (the situation of an
octave-coded / rotating-phase Kronecker colouring seen from a fixed pair).  Reflectors R are taken from
S(alpha, L, 0); the window is S(alpha, L, delta) ∩ (M, cM]; R first, exact SAT; delta = k/32.
R types: 'pair' = first two elements of S(alpha, L, 0) (collinear), 'D1' = smallest-max non-collinear triple with D = 1.
usage: python3 kron_mismatch.py alpha_name L M c"""
import sys, os, json, time, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
from kron_common import ALPHAS, member, window, D, check
an, L, M, c = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); a = ALPHAS[an]
S0 = [x for x in range(1, 61) if member(x, a, L, 0.0)]
ONLY = os.environ.get('RTYPE')
Rs = {'pair': tuple(S0[:2]), 'D1': min((R for R in itertools.combinations(S0, 3) if D(R, a) == 1), key=lambda R: (R[2], R))}
for name, R in [(n_, r_) for n_, r_ in Rs.items() if not ONLY or n_ == ONLY]:
    line = ''
    for k in range(32):
        d = k / 32; P = [x for x in window(M, int(c * M), a, L, d) if x not in R]
        t0 = time.time(); sat = check(P, R); line += 'S' if sat else 'U'
        open(os.path.join(LOGS, 'kron_mismatch.jsonl'), 'a').write(json.dumps(dict(exp='kron_mismatch', alpha=an, L=L, M=M, c=c, R=list(R), Rtype=name, delta=d, n=len(P), result='SAT' if sat else 'UNSAT', secs=round(time.time() - t0, 2))) + '\n')
    print(an, L, 'M', M, 'c', c, name, R, line, flush=True)
