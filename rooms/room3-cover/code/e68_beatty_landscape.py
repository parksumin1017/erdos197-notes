#!/usr/bin/env python3
r"""e68 (Round 21): Beatty landscape. For irrational a in (1,2), A_a = {floor(n a)}, decide
Sigma(a, Pi, M, c): Pi (small elements of A_a) placed before every x in A_a ∩ (M, cM], whole set ordered
with no monotone 3-AP.  Exact SAT (Cadical153) with lazy transitivity (3-cycle cuts via numpy), 20-min cap.
SAT witnesses: store order, even fraction of first half, parity-split exception (min deletions).
usage: python3 code/e68_beatty_landscape.py grid <a_name> | deep <a_name>"""
import json, math, os, sys, threading, time
import numpy as np
from decimal import Decimal, getcontext
from pysat.solvers import Cadical195 as Cadical153  # 195 supports interrupt (153 does not)
getcontext().prec = 60
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), 'data', 'beatty_landscape.jsonl')
D = Decimal
def b2a(b): return b / (b - 1)
A_LIST = {
    'phi': (1 + D(5).sqrt()) / 2, 'sqrt2': D(2).sqrt(), 'sqrt3': D(3).sqrt(), 'e-1': D(1).exp() - 1,
    'pi/2': D('1.570796326794896619231321691639751442098584699687552910487'), '1+1/sqrt2': 1 + 1 / D(2).sqrt(),
    'b=2+1/sqrt50': b2a(2 + 1 / D(50).sqrt()), 'b=2+1/sqrt200': b2a(2 + 1 / D(200).sqrt()), 'a=1+1/sqrt50': 1 + 1 / D(50).sqrt(),
}
def Aset(a, H):
    H = D(str(H)); return [int((n * a).to_integral_value(rounding='ROUND_FLOOR')) for n in range(1, int(H / a) + 3) if n * a <= H + 1]
def pis(a):
    A = Aset(a, 4000); S = set(A)
    p2 = next([x, x + 1] for x in A if x + 1 in S)
    return {'Pi2': p2, 'Pi3': A[:3]}
def log(r):
    print(json.dumps(r), flush=True); open(DATA, 'a').write(json.dumps(r) + '\n')
def decide(a, Pi, M, c, cap=1200):
    A = Aset(a, c * M + 2); W = [x for x in A if M < x <= c * M and x not in Pi]
    E = list(Pi) + W; n = len(E); idx = {v: i for i, v in enumerate(E)}; S = set(E)
    def lit(i, j): return (i * n + j + 1) if i < j else -(j * n + i + 1)
    s = Cadical153()
    for z in range(len(Pi)):
        for x in range(len(Pi), n): s.add_clause([lit(z, x)])
    for ia, x in enumerate(E):
        for iz, z in enumerate(E):
            if z > x and (x + z) % 2 == 0 and (x + z) // 2 in S:
                im = idx[(x + z) // 2]
                s.add_clause([-lit(ia, im), -lit(im, iz)]); s.add_clause([-lit(iz, im), -lit(im, ia)])
    t0 = time.time(); timer = threading.Timer(cap, s.interrupt); timer.start(); res = None; it = 0
    try:
        while True:
            it += 1
            if time.time() - t0 > cap: res = "?"; break
            r = s.solve_limited(expect_interrupt=True)
            if r is None: res = '?'; break
            if r is False: res = 'UNSAT'; break
            m = s.get_model(); mv = np.zeros(n * n + 2, dtype=bool)
            pos = np.array([l for l in m if 0 < l <= n * n]); mv[pos] = True
            Adj = np.zeros((n, n), dtype=bool)
            iu, ju = np.triu_indices(n, 1); v = mv[iu * n + ju + 1]
            Adj[iu[v], ju[v]] = True; Adj[ju[~v], iu[~v]] = True
            sc = Adj.sum(1)
            if len(set(sc.tolist())) == n:
                order = [E[i] for i in np.argsort(-sc)]; res = 'SAT'; break
            P = (Adj.astype(np.int32) @ Adj.astype(np.int32)) > 0     # u->v->w
            cyc = np.argwhere(P & Adj.T)                              # w->u : (u,w) with u->..->w->u
            added = 0
            for u, w in cyc[:6000].tolist():
                vv = int(np.argmax(Adj[u] & Adj[:, w]))
                s.add_clause([-lit(u, vv), -lit(vv, w), -lit(w, u)]); added += 1
    finally:
        timer.cancel(); s.delete()
    out = dict(res=res, n=n, sec=round(time.time() - t0, 1), iters=it)
    if res == 'SAT':
        Wo = [x for x in order if x not in Pi]; h = len(Wo) // 2
        out['even_frac_first_half'] = round(sum(1 for x in Wo[:h] if x % 2 == 0) / max(1, h), 3)
        best = len(Wo)
        for par in (0, 1):                 # min deletions so that parity par entirely precedes the other: LCS-type DP
            ones = [1 if x % 2 == par else 0 for x in Wo]; k = 0; pre = 0; m = sum(1 - t for t in ones)
            # keep prefix of par-class then other class: deletions = min over split of (#other before) + (#par after)
            other_before = 0; par_after = sum(ones); best_p = par_after
            for t in ones:
                if t: par_after -= 1
                else: other_before += 1
                best_p = min(best_p, other_before + par_after)
            best = min(best, best_p)
        out['parity_exception'] = best; out['parity_exception_frac'] = round(best / max(1, len(Wo)), 3)
        out['order'] = order
    return out
def run_grid(name):
    a = A_LIST[name]; P = pis(a)
    for pk, Pi in P.items():
        for c in (2.5, 3, 4):
            for M in (16, 32, 64, 128, 256):
                r = decide(a, Pi, M, c)
                log(dict(exp='e68', mode='grid', a=name, a_val=str(a)[:14], Pi_kind=pk, Pi=Pi, c=c, M=M, **r))
def run_deep(name, ks=(0.5, 1, 2, 4, 8, 16), cs=(2.5, 3), pis_only=None):
    a = A_LIST[name]; b = a / (a - 1); inv = float(1 / (b - 2)); P = pis(a)
    for pk, Pi in P.items():
        if pis_only and pk not in pis_only: continue
        for c in cs:
            for k in ks:
                M = max(8, round(k * inv))
                r = decide(a, Pi, M, c)
                log(dict(exp='e68', mode='deep', a=name, inv_b_minus_2=round(inv, 3), k=k, Pi_kind=pk, Pi=Pi, c=c, M=M, **r))
if __name__ == '__main__':
    if sys.argv[1] == 'deep2':     # deep2 <a_name> <k,k,..> <c,c,..>
        run_deep(sys.argv[2], [float(x) for x in sys.argv[3].split(',')], [float(x) for x in sys.argv[4].split(',')],
                 sys.argv[5].split(',') if len(sys.argv) > 5 else None)
    else:
        {'grid': run_grid, 'deep': run_deep}[sys.argv[1]](sys.argv[2])
