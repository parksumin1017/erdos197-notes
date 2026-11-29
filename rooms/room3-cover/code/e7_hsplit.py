"""e7: Hall ratio (= lambda_LP, also for every lifting, by e6) restricted to HSPLIT-compatible colorings:
every residue class mod 4 (and mod 8 where the block has >= 16 values per... i.e. |B| >= 32) is bichromatic in
every block.  Seeds are scanned until `want` compatible colorings are found.
usage: python3 e7_hsplit.py M0 rho want ip_secs"""
import sys, json, itertools
from lpcore import *
from e2_ledger import build_ip, window_pairs_by_low
from ortools.sat.python import cp_model
M0, rho, want, secs = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); K = 4
def hsplit_ok(col):
    for B in blocks(M0, K):
        for m in ((4, 8) if len(B) >= 32 else (4,)):
            for c in range(m):
                if len({col[v] for v in B if v % m == c}) < 2: return False
    return True
found = 0; tried = 0; seed = 100
while found < want and tried < 400:
    seed += 1; tried += 1
    col = make_coloring(M0, K, rho, 'rand', seed, 1)
    if not hsplit_ok(col): continue
    found += 1; inst = Instance(col, M0, K); D = []; st = []
    for j in range(2):
        m, S = build_ip(inst, 'demand', j); s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 2
        r = s.Solve(m); D.append(s.BestObjectiveBound()); st.append(s.StatusName(r))
    sup = [set(u for T in 'AB' for u, ws in window_pairs_by_low(inst, T, j).items() if len(ws) >= 2) for j in range(2)]
    hall = min(len(sup[0]) / D[0], len(sup[1]) / D[1], len(sup[0] | sup[1]) / (D[0] + D[1]))
    row = dict(exp='e7', M0=M0, rho=rho, seed=seed, hsplit=True, tried=tried, D=D, status=st, hall=hall)
    print(json.dumps(row), flush=True); open('data/e7_hsplit.jsonl', 'a').write(json.dumps(row) + '\n')
print(json.dumps(dict(exp='e7-summary', M0=M0, rho=rho, found=found, tried=tried)))
