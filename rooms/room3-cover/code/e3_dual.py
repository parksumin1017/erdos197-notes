"""e3: anatomy of the LP dual certificate for the single-anchor price (e1 LP).
Reports dual weight by row family: budget rows (lambda_A, lambda_B), AP equalities split by
block pattern (H = blocks (j,j+1,j+2); 2-block patterns; in-block), triangle rows.
usage: python3 e3_dual.py M0 shape rho seed"""
import sys, json, os, collections
from lpcore import *
from e1_price import lp_price

M0, shape, rho, seed = int(sys.argv[1]), sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
col = make_coloring(M0, 3, rho, shape, seed, 1); inst = Instance(col, M0, 3)
st, obj, dt, ntri, lp, sol = lp_price(inst)
rd = np.array(lp.h.getSolution().row_dual)
agg = collections.defaultdict(lambda: [0, 0.0])
for info, y in zip(lp.rowinfo, rd):
    if abs(y) < 1e-9: continue
    if info[0] == 'ap':
        _, T, a, b, c = info
        pat = ''.join(str(inst.blk[v]) for v in (a, b, c))
        key = ('ap', T, pat)
    elif info[0] == 'tri':
        _, T, u, v, w = info
        key = ('tri', T, ''.join(str(inst.blk[t]) for t in (u, v, w)))
    else:
        key = info
    agg[key][0] += 1; agg[key][1] += y
mu = {T: inst.mu(T, 0) for T in 'AB'}
out = dict(M0=M0, shape=shape, rho=rho, seed=seed, lp=obj, mu=mu,
           families={'|'.join(map(str, k)): [n, round(w, 4)] for k, (n, w) in sorted(agg.items(), key=lambda t: -abs(t[1][1]))})
print(json.dumps(out, indent=1))
os.makedirs('data', exist_ok=True)
with open('data/e3_dual.jsonl', 'a') as f: f.write(json.dumps(out) + '\n')
