"""kron_sweep.py -- Round 8, task A: arc width L < 1/2 on Kronecker/Bohr arcs S(alpha, L, beta) with non-collinear
reflector triples.  For each (alpha, L, beta = k/8): enumerate non-collinear triples R inside S ∩ [1, 60] and keep a
pre-registered adversarial selection (smallest-max D=1 triple; first D=2; first same-x-parity; first triple with
D >= 4; largest-span triple; 2 random, seed 8); windows (M, 4M], M in Ms, R placed first, exact SAT
(room-4 encoders).  A triple 'survives' if SAT at every tested M.
usage: python3 kron_sweep.py alpha_name L Ms(comma) [betas: k/8 list, default 0..7]"""
import sys, os, json, time, random, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
from kron_common import ALPHAS, member, window, D, check


def triples(a, L, beta, top=60, seed=8):
    S = [x for x in range(1, top + 1) if member(x, a, L, beta)]
    T = [R for R in itertools.combinations(S, 3) if D(R, a, beta) > 0]
    if not T: return {}
    pick = {}
    d1 = [R for R in T if D(R, a, beta) == 1]
    if d1: pick['D1_min'] = min(d1, key=lambda R: (R[2], R))
    d2 = [R for R in T if D(R, a, beta) == 2]
    if d2: pick['D2'] = min(d2, key=lambda R: (R[2], R))
    sp = [R for R in T if R[0] % 2 == R[1] % 2 == R[2] % 2]
    if sp: pick['same_par'] = min(sp, key=lambda R: (R[2], R))
    d4 = [R for R in T if D(R, a, beta) >= 4]
    if d4: pick['D4plus'] = min(d4, key=lambda R: (R[2], R))
    pick['span'] = max(T, key=lambda R: (R[2] - R[0], -R[1]))
    rng = random.Random(seed)
    for i in range(2): pick[f'rand{i}'] = rng.choice(T)
    return pick


if __name__ == '__main__':
    an, L = sys.argv[1], float(sys.argv[2]); Ms = [int(m) for m in sys.argv[3].split(',')]
    betas = [int(k) / 8 for k in sys.argv[4].split(',')] if len(sys.argv) > 4 else [k / 8 for k in range(8)]
    a = ALPHAS[an]
    for beta in betas:
        for tag, R in triples(a, L, beta).items():
            res = []
            for M in Ms:
                P = window(M, 4 * M, a, L, beta); t0 = time.time(); sat = check(P, R)
                res.append('S' if sat else 'U')
                row = dict(exp='kron_sweep', alpha=an, L=L, beta=beta, tag=tag, R=list(R), D=D(R, a, beta), M=M,
                           n=len(P), result='SAT' if sat else 'UNSAT', secs=round(time.time() - t0, 2))
                open(os.path.join(LOGS, 'kron_sweep.jsonl'), 'a').write(json.dumps(row) + '\n')
                if not sat: break                      # UNSAT at this M: later M not needed for 'survives'
            print(an, L, beta, tag, R, D(R, a, beta), ''.join(res), flush=True)
