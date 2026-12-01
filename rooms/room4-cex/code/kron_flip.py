"""kron_flip.py -- Round 8: phase-flipping Kronecker teams.  X(L, flip) = {x : frac(x*alpha + beta(x)) < L} with
beta(x) = 0 on even octaves (x in (2^t, 2^{t+1}], t even) and 1/2 on odd octaves.  For L = 1/2 the two teams are X and
its complement, i.e. the colouring 'S(alpha,1/2) XOR (octave odd)'.  Windows (M, 4M] always span two phases.
Reflectors: pre-registered triples from X ∩ [1, 60] (first three; smallest-max triple whose lattice points in the
window phase are non-collinear; 4 random, seed 88), plus the first pair.  Exact SAT (room-4 encoders).
usage: python3 kron_flip.py alpha_name L team(A|B) Ms"""
import sys, os, json, time, random, itertools, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
from kron_common import ALPHAS, check


def octv(x): return x.bit_length() - 1 if x & (x - 1) else x.bit_length() - 2


def inX(x, a, L, team):
    b = 0.5 if octv(x) % 2 else 0.0; m = ((x * a + b) % 1.0) < L
    return m if team == 'A' else not m


an, L, team = sys.argv[1], float(sys.argv[2]), sys.argv[3]; Ms = [int(m) for m in sys.argv[4].split(',')]; a = ALPHAS[an]
S = [x for x in range(1, 61) if inX(x, a, L, team)]
rng = random.Random(88); T = list(itertools.combinations(S, 3))
Rs = {'pair': tuple(S[:2]), 'first3': tuple(S[:3])}
for i in range(4): Rs[f'rand{i}'] = rng.choice(T)
for name, R in Rs.items():
    line = ''
    for M in Ms:
        P = [x for x in range(M + 1, 4 * M + 1) if inX(x, a, L, team)]
        t0 = time.time(); sat = check(P, R); line += 'S' if sat else 'U'
        open(os.path.join(LOGS, 'kron_flip.jsonl'), 'a').write(json.dumps(dict(exp='kron_flip', alpha=an, L=L, team=team, R=list(R), Rtype=name, M=M, n=len(P), result='SAT' if sat else 'UNSAT', secs=round(time.time() - t0, 2))) + '\n')
    print(an, L, team, name, R, line, flush=True)
