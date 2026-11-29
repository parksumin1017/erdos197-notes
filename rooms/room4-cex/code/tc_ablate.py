"""tc_ablate.py -- ablation for Q5: Theorem C colouring (eps=1/10), 4-block order model with/without WMD and
single use (patlib.order_check generalised).  usage: python3 tc_ablate.py M phiA wmd(0/1) su(0/1)"""
import sys, os, json, math, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pysat.solvers import Cadical195
from theoremC_gen import colouring, LOGS
from patlib import blocks_of

def check(col, M, L, wmd, su):
    desig = ("AB" * L)[:L]; bl = blocks_of(M, L); blk = {v: i for i, b in enumerate(bl) for v in b}
    s = Cadical195(); top = [0]
    def new(): top[0] += 1; return top[0]
    X = {}; idx = {}
    for t in "AB":
        S = [v for v in sorted(col) if col[v] == t]; idx[t] = {v: i for i, v in enumerate(S)}; n = len(S)
        for i in range(n):
            for j in range(i + 1, n): X[(t, i, j)] = new()
        for i in range(n):
            for j in range(i + 1, n):
                a = X[(t, i, j)]
                for k in range(j + 1, n):
                    b = X[(t, j, k)]; c = X[(t, i, k)]; s.add_clause([-a, -b, c]); s.add_clause([a, b, -c])
    def bf(t, u, v):
        i, j = idx[t][u], idx[t][v]; return X[(t, i, j)] if i < j else -X[(t, j, i)]
    for t in "AB":
        S = [v for v in sorted(col) if col[v] == t]
        for y in S:
            i = blk[y]
            if wmd and i <= L - 2 and desig[i] == t: s.add_clause([bf(t, x, y) for x in S if blk[x] == i + 1])
            if su and 1 <= i <= L - 2:
                D = new(); H = new()
                for x in S:
                    if blk[x] == i + 1: s.add_clause([-bf(t, x, y), D])
                    if blk[x] == i - 1: s.add_clause([-bf(t, y, x), H])
                s.add_clause([-D, -H])
    for t in "AB":
        Ss = set(v for v in col if col[v] == t)
        for b in sorted(Ss):
            for d in range(1, b):
                a_, c = b - d, b + d
                if a_ < min(col) or c > max(col): break
                if a_ in Ss and c in Ss:
                    s.add_clause([-bf(t, a_, b), -bf(t, b, c)]); s.add_clause([bf(t, a_, b), bf(t, b, c)])
    return s.solve()

if __name__ == '__main__':
    M, phi, wmd, su = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); L = 4
    col, _ = colouring(int(math.log2(M)) + L, phi, lambda t: 0.1, 3)
    win = {v: col[v] for v in range(M + 1, M * 2 ** L + 1)}
    if int(math.log2(M)) % 2 == 0: win = {v: ('B' if c == 'A' else 'A') for v, c in win.items()}
    t0 = time.time(); sat = check(win, M, L, wmd, su)
    row = dict(exp='tc_ablate', M=M, phiA=phi, wmd=wmd, su=su, result='SAT' if sat else 'UNSAT', secs=round(time.time() - t0, 1))
    print(row); open(os.path.join(LOGS, 'theoremC_ablate.jsonl'), 'a').write(json.dumps(row) + '\n')
