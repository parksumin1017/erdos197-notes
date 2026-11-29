"""tc_l5.py -- check Theorem TC-L5's arithmetic existence claim on deterministic Theorem C colourings:
for every t in [t_lo, t_hi], every phase phiA in a grid and eps in {1/10, 1/20, 1/40}, the minority owner T of
O_t = (N, 2N] has y, y+d in T∩O_t (minority) and a, a+2d, a+3d, a+4d in T∩(N/2, N] with a = y-5d, y-d <= N,
a > N/2.  Reports the smallest such (y, d) and whether the constructive choice of the proof (d % 7 == 0) works.
usage: python3 tc_l5.py t_lo t_hi"""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import colouring, LOGS
t_lo, t_hi = int(sys.argv[1]), int(sys.argv[2]); out = []; bad = 0
for eps in (0.1, 0.05, 0.025):
    for k in range(20):
        phi = k / 20
        col, _ = colouring(t_hi + 2, phi, lambda t: eps, 3)
        for t in range(t_lo, t_hi + 1):
            N = 2 ** t; T = 'A' if t % 2 else 'B'
            Y = [v for v in range(N + 1, 2 * N + 1) if col[v] == T]
            Ys = set(Y); found = None
            for y in Y:
                for d in range(7, (2 * y - N) // 10 + 1, 7):       # d % 7 == 0 as in the proof; a = y-5d > N/2
                    if y - d > N: continue
                    a = y - 5 * d
                    if y + d in Ys and all(col[a + j * d] == T for j in (0, 2, 3, 4)):
                        found = (y, d); break
                if found: break
            if not found: bad += 1
            out.append(dict(eps=eps, phi=phi, t=t, found=found, y_rel=round(found[0] / N - 1, 4) if found else None))
print('cases', len(out), 'failures', bad)
print('max y/N-1:', max(o['y_rel'] for o in out if o['found']), ' max d/N:', max(o['found'][1] / 2 ** o['t'] for o in out if o['found']))
json.dump(out, open(os.path.join(LOGS, f'tc_l5_{t_lo}_{t_hi}.json'), 'w'))
