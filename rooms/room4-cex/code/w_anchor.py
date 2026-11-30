"""w_anchor.py -- Round 4: does ONE octave of a residue class (mod d) kill, given a fixed anchor pair a, a+d of the
same class placed first?  Exact SAT: values {a, a+d} ∪ {x ≡ a (mod d) : 2^t < x <= 2^{t+1}}, anchors precede
every window value, total order with no monotone 3-AP.  Chart (x-a)/d turns this into W0(N, T) with
N = (first window value - a)/d - 1, T = (last - a)/d; Lopez Theorem I / room 3 R29: UNSAT when T >= 2N+8.
usage: python3 w_anchor.py d t a_lo a_hi"""
import sys, os, json
from pysat.solvers import Cadical195
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS


def check(vals, first):
    vals = sorted(vals); idx = {v: i for i, v in enumerate(vals)}; n = len(vals); X = {}; top = 0
    for i in range(n):
        for j in range(i + 1, n): top += 1; X[(i, j)] = top
    bf = lambda u, v: X[(idx[u], idx[v])] if idx[u] < idx[v] else -X[(idx[v], idx[u])]
    s = Cadical195()
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                a, b, c = X[(i, j)], X[(j, k)], X[(i, k)]; s.add_clause([-a, -b, c]); s.add_clause([a, b, -c])
    S = set(vals)
    for b in vals:
        for dd in range(1, b):
            if b - dd < vals[0] or b + dd > vals[-1]: break
            if b - dd in S and b + dd in S:
                s.add_clause([-bf(b - dd, b), -bf(b, b + dd)]); s.add_clause([bf(b - dd, b), bf(b, b + dd)])
    for f in first:
        for v in vals:
            if v not in first: s.add_clause([bf(f, v)])
    return s.solve()


if __name__ == '__main__':
    d, t, alo, ahi = map(int, sys.argv[1:5])
    for a in range(alo, ahi + 1):
        win = [x for x in range(2 ** t + 1, 2 ** (t + 1) + 1) if (x - a) % d == 0]
        N = (win[0] - a) // d - 1; T = (win[-1] - a) // d
        sat = check(win + [a, a + d], {a, a + d})
        row = dict(exp='w_anchor', d=d, t=t, a=a, N=N, T=T, T_minus_2N=T - 2 * N, result='SAT' if sat else 'UNSAT')
        print(row, flush=True); open(os.path.join(LOGS, 'w_anchor.jsonl'), 'a').write(json.dumps(row) + '\n')
