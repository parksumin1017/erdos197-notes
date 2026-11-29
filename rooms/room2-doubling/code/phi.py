"""Phi(k): effective freedom of the gap>=3 minority in octave k of a depth-L chain.
Phi(k) = fraction of sampled positions v in I_k for which 'v is minority' is satisfiable
(together with the whole chain).  Exhaustion would show as Phi(k) -> 0 with k.
Also: per-block forced-colour (backbone) fraction among sampled positions.
"""
import sys, json, random, time
from chain2 import Chain

N, L, rho, Z, S = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
random.seed(1)
ch = Chain(N, L, rho, Z)
t0 = time.time()
assert ch.solve(), 'base UNSAT'
res = []
for k, (blk, pc) in enumerate(zip(ch.blocks, ch.pat)):
    mino = (lambda v: ch.y[v]) if pc == 'm' else (lambda v: -ch.y[v])
    samp = sorted(random.sample(blk, min(S, len(blk))))
    can_min = can_maj = 0
    for v in samp:
        a = ch.solve([mino(v)]); b = ch.solve([-mino(v)])
        can_min += a; can_maj += b
    row = dict(k=k, pat=pc, sampled=len(samp), phi_min=round(can_min / len(samp), 3),
               phi_maj=round(can_maj / len(samp), 3))
    res.append(row)
    print(json.dumps(row), flush=True)
out = dict(N=N, L=L, rho=rho, Z=Z, S=S, phi=res, secs=round(time.time() - t0, 1))
with open('../data/phi.jsonl', 'a') as f:
    f.write(json.dumps(out) + '\n')
print(json.dumps(out))
