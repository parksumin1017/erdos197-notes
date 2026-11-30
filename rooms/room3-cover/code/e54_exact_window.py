"""e54: COMPLETE (exact) SAT decision of R18-type instances (NOTES §21.2): elements Π_r ∪ W with
Π_r = X ∩ [1, 64] ∩ (r mod q) placed before every element of W = X ∩ (7/8·2^h, 9/4·2^h] ∩ (r mod q); no monotone 3-AP
among ALL triples of Π_r ∪ W (3-APs meeting Π_r included, not only the SEED consequences).
Encoding: x_ab = [a ≺ b]; AP clauses; LAZY transitivity — solve, find 3-cycles of the model tournament (numpy),
add the transitivity clauses that forbid them, repeat.  SAT answers are decoded to an order and re-checked; UNSAT
is final (the clauses used are all valid).  Restricting to the class r mod q only DELETES elements, so an UNSAT
instance is a valid refutation for the full team (soundness of restriction).
Small instances (n ≤ EAGER_MAX, default 200) use EAGER transitivity instead of the lazy loop.
usage: python3 e54_exact_window.py base eps seed team h q r [time_limit_s]"""
import sys, os, json, time, itertools
import numpy as np
import threading
from pysat.solvers import Cadical153, Glucose42
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'export'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
from theoremC import colour

def rot4_colour(thi):
    col = {}
    for v in range(1, 2 ** (thi + 1) + 1):
        t = v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
        qq = min(3, (4 * (v - 2 ** t - 1)) // (2 ** t)) if t >= 2 else 0
        col[v] = 'A' if (qq - t) % 4 in (0, 1) else 'B'
    return col

EAGER_MAX = int(os.environ.get('EAGER_MAX', '200'))
LAZY_BATCH = int(os.environ.get('LAZY_BATCH', '4000'))

def decide(P, W, tl=3600):
    E = sorted(P) + sorted(W); n = len(E); idx = {e: i for i, e in enumerate(E)}
    def var(i, j): return i * n + j + 1          # i < j
    def lt(a, b):
        i, j = idx[a], idx[b]
        return var(i, j) if i < j else -var(j, i)
    s = Glucose42()   # supports interrupt (time limit); Cadical in pysat does not
    for z in P:
        for w in W: s.add_clause([lt(z, w)])
    Es = set(E); n_ap = 0
    S = sorted(E)
    for i, a in enumerate(S):
        for c in S[i + 1:]:
            if (a + c) % 2 == 0 and (a + c) // 2 in Es:
                b = (a + c) // 2; n_ap += 1
                s.add_clause([-lt(a, b), -lt(b, c)]); s.add_clause([-lt(c, b), -lt(b, a)])
    t0 = time.time(); rounds = 0; added = 0
    if n <= EAGER_MAX:                            # eager transitivity for small instances (complete, robust)
        for i, j, k in itertools.permutations(range(n), 3):
            s.add_clause([-lt(E[i], E[j]), -lt(E[j], E[k]), lt(E[i], E[k])])
        added = n * (n - 1) * (n - 2)
    while True:
        if time.time() - t0 > tl: return 'TIMEOUT', dict(n=n, n_ap=n_ap, rounds=rounds, trans_added=added)
        left = tl - (time.time() - t0)
        timer = threading.Timer(max(1.0, left), s.interrupt); timer.start()
        res = s.solve_limited(expect_interrupt=True); timer.cancel(); s.clear_interrupt()
        if res is None: return 'TIMEOUT', dict(n=n, n_ap=n_ap, rounds=rounds, trans_added=added, secs=round(time.time() - t0, 1))
        if not res: return 'UNSAT', dict(n=n, n_ap=n_ap, rounds=rounds, trans_added=added, secs=round(time.time() - t0, 1))
        m = s.get_model(); pos = np.zeros(n * n + 1, dtype=bool)
        mm = np.array(m); pos[mm[mm > 0]] = True
        M = np.zeros((n, n), dtype=bool)
        iu = np.triu_indices(n, 1)
        vals = pos[iu[0] * n + iu[1] + 1]
        M[iu] = vals; M[(iu[1], iu[0])] = ~vals
        C = (M.astype(np.int32) @ M.astype(np.int32)) * M.T     # C[i,k] > 0: i≺j≺k and k≺i for some j
        bad = np.argwhere(C > 0)
        if len(bad) == 0:
            order = sorted(range(n), key=lambda i: M[:, i].sum())
            p = {E[i]: k for k, i in enumerate(order)}
            assert all(p[z] < p[w] for z in P for w in W)
            for i, a in enumerate(S):
                for c in S[i + 1:]:
                    if (a + c) % 2 == 0 and (a + c) // 2 in Es:
                        b = (a + c) // 2
                        assert not (p[a] < p[b] < p[c]) and not (p[c] < p[b] < p[a])
            return 'SAT', dict(n=n, n_ap=n_ap, rounds=rounds, trans_added=added, secs=round(time.time() - t0, 1))
        rounds += 1
        rng = np.random.default_rng(rounds)
        sel = bad[rng.permutation(len(bad))[:LAZY_BATCH]]
        for i, k in sel:
            js = np.nonzero(M[i] & M[:, k])[0]
            j = int(js[0]); a, b, c = E[i], E[j], E[k]
            s.add_clause([-lt(a, b), -lt(b, c), lt(a, c)]); added += 1

if __name__ == '__main__':
    base, eps, seed, X, h, q, r = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
    tl = float(sys.argv[8]) if len(sys.argv) > 8 else 3600
    col = rot4_colour(h + 2) if base == "rot4" else colour(base, eps, seed, h + 2)[0]
    P = [z for z in range(1, 65) if col[z] == X and z % q == r]
    W = [v for v in range(7 * 2 ** h // 8 + 1, 9 * 2 ** h // 4 + 1) if col[v] == X and v % q == r]
    st, info = decide(P, W, tl)
    res = dict(exp='e54', base=base, eps=eps, seed=seed, team=X, h=h, q=q, r=r, n_Pi=len(P), n_W=len(W), status=st, **info)
    print(json.dumps(res), flush=True); open('data/e54_exact_window.jsonl', 'a').write(json.dumps(res) + '\n')
