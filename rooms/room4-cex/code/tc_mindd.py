"""tc_mindd.py -- minimum number of double-duty values (Kasel L-DOUBLE-DUTY events: y in a middle block B_i
both preceded by a same-team B_{i+1} value and preceding a same-team B_{i-1} value) over all 3-AP-free orders
of a fixed Theorem C colouring (eps = 1/10), 4 blocks; optional existential WMD.  Exact: incremental
cardinality (at-most-k on DD indicators, k = 0,1,2,...), each DD indicator forced by D & H.
usage: python3 tc_mindd.py M phiA wmd(0/1) [kmax]"""
import sys, os, json, math, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pysat.solvers import Cadical195
from pysat.card import CardEnc, EncType
from theoremC_gen import colouring, LOGS
from patlib import blocks_of

def build(col, M, L, wmd):
    desig = ("AB" * L)[:L]; bl = blocks_of(M, L); blk = {v: i for i, b in enumerate(bl) for v in b}
    cl = []; top = [0]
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
                    b = X[(t, j, k)]; c = X[(t, i, k)]; cl.append([-a, -b, c]); cl.append([a, b, -c])
    def bf(t, u, v):
        i, j = idx[t][u], idx[t][v]; return X[(t, i, j)] if i < j else -X[(t, j, i)]
    DD = {}
    for t in "AB":
        S = [v for v in sorted(col) if col[v] == t]
        for y in S:
            i = blk[y]
            if wmd and i <= L - 2 and desig[i] == t: cl.append([bf(t, x, y) for x in S if blk[x] == i + 1])
            if 1 <= i <= L - 2:
                D = new(); H = new(); g = new(); DD[(t, y, i)] = g
                for x in S:
                    if blk[x] == i + 1: cl.append([-bf(t, x, y), D])
                    if blk[x] == i - 1: cl.append([-bf(t, y, x), H])
                cl.append([-D, -H, g])
    for t in "AB":
        Ss = set(v for v in col if col[v] == t)
        for b in sorted(Ss):
            for d in range(1, b):
                a_, c = b - d, b + d
                if a_ < min(col) or c > max(col): break
                if a_ in Ss and c in Ss:
                    cl.append([-bf(t, a_, b), -bf(t, b, c)]); cl.append([bf(t, a_, b), bf(t, b, c)])
    return cl, DD, top[0]

if __name__ == '__main__':
    M, phi, wmd = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); kmax = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    L = 4
    col, _ = colouring(int(math.log2(M)) + L, phi, lambda t: 0.1, 3)
    win = {v: col[v] for v in range(M + 1, M * 2 ** L + 1)}
    if int(math.log2(M)) % 2 == 0: win = {v: ('B' if c == 'A' else 'A') for v, c in win.items()}
    t0 = time.time(); cl, DD, top = build(win, M, L, wmd); lits = list(DD.values()); found = None; ddset = None
    def test(k):
        s = Cadical195(bootstrap_with=cl)
        enc = CardEnc.atmost(lits, bound=k, top_id=top, encoding=EncType.seqcounter)
        for c in enc.clauses: s.add_clause(c)
        r = s.solve(); m = set(l for l in s.get_model() if l > 0) if r else None; s.delete(); return m
    lo, hi = -1, kmax; mh = test(hi)          # invariant: test(lo) UNSAT (lo=-1 trivially), test(hi) SAT
    if mh is None: found = None
    else:
        while hi - lo > 1:
            mid = (lo + hi) // 2; m = test(mid)
            if m is None: lo = mid
            else: hi, mh = mid, m
        found = hi; ddset = sorted([list(key) for key, g in DD.items() if g in mh])
    row = dict(exp='tc_mindd', M=M, phiA=phi, wmd=wmd, min_dd=found, kmax=kmax, dd_values=ddset,
               secs=round(time.time() - t0, 1))
    print(row); open(os.path.join(LOGS, 'theoremC_mindd.jsonl'), 'a').write(json.dumps(row) + '\n')
