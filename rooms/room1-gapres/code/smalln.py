"""Small-N exhaustive check of ODD-KILL: for each window, every pair 0 <= q < p <= A with odd g = p - q and
7q + 10g > 2N (COR is proved by hand) is tested for SAT-deadness in ThFG(q, p; N).
Incremental: one solver per N holds the pair-independent clauses (AP-freeness, plus transitivity clauses added
lazily, all valid in every order); a pair's fan units (2a + r) < a enter as assumptions. A model is accepted as
'alive' only if it is a genuine total order (no transitivity violation) satisfying every constraint; it is then
re-verified by brute force. UNSAT under assumptions = dead.
Usage: python3 smalln.py <family odd|even> Mlo Mhi  -> smalln_<family>_<Mlo>_<Mhi>.jsonl (one line per N)"""
import sys, json, time
from pysat.solvers import Cadical153

def check_window(N, A):
    V = {}
    def var(i, j): return V.setdefault((i, j), len(V) + 1)
    for i in range(1, N + 1):
        for j in range(i + 1, N + 1): var(i, j)
    def lt(a, b): return V[(a, b)] if a < b else -V[(b, a)]
    s = Cadical153()
    for a in range(1, N + 1):
        for c in range(a + 2, N + 1, 2):
            b = (a + c) // 2; s.add_clause([-lt(a, b), -lt(b, c)]); s.add_clause([-lt(c, b), -lt(b, a)])
    alive = []; npairs = 0; ntrans = 0
    for p in range(1, A + 1):
        for q in range(0, p):
            g = p - q
            if g % 2 == 0 or 7 * q + 10 * g <= 2 * N: continue
            npairs += 1
            assum = list({lt(2 * a + r, a) for r in (p, q) for a in range(1, N + 1) if 2 * a + r <= N})
            while True:
                if not s.solve(assumptions=assum): break           # dead
                m = s.get_model(); pos = set(l for l in m if l > 0)
                bef = lambda i, j: (V[(i, j)] in pos) if i < j else (V[(j, i)] not in pos)
                score = [0] * (N + 1)
                for i in range(1, N + 1):
                    for j in range(i + 1, N + 1):
                        if V[(i, j)] in pos: score[i] += 1
                        else: score[j] += 1
                order = sorted(range(1, N + 1), key=lambda i: -score[i]); added = 0
                rank = {v: k for k, v in enumerate(order)}
                # any pair inverted w.r.t. the score order lies on a 3-cycle; add those transitivity clauses
                for x in range(N):
                    i = order[x]
                    for y in range(x + 1, N):
                        j = order[y]
                        if bef(j, i):
                            for k in range(1, N + 1):
                                if k != i and k != j and bef(i, k) and bef(k, j):
                                    s.add_clause([-lt(i, k), -lt(k, j), lt(i, j)]); added += 1; break
                            if added > 4 * N: break
                    if added > 4 * N: break
                ntrans += added
                if added == 0:
                    # genuine total order: verify every constraint directly
                    pos_of = rank
                    ok = all(pos_of[2 * a + r] < pos_of[a] for r in (p, q) for a in range(1, N + 1) if 2 * a + r <= N)
                    ok &= all(not (pos_of[a] < pos_of[(a + c) // 2] < pos_of[c] or pos_of[c] < pos_of[(a + c) // 2] < pos_of[a])
                              for a in range(1, N + 1) for c in range(a + 2, N + 1, 2))
                    alive.append([q, p, bool(ok)]); break
    s.delete()
    return npairs, alive, ntrans

if __name__ == '__main__':
    fam, Mlo, Mhi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    out = open(f'smalln_{fam}_{Mlo}_{Mhi}.jsonl', 'a')
    for M in range(Mlo, Mhi + 1):
        N = 2 * M + 15 if fam == 'odd' else 2 * M; A = M + 15
        if N < 3: continue
        t0 = time.time(); npairs, alive, nt = check_window(N, A)
        out.write(json.dumps({'M': M, 'N': N, 'A': A, 'pairs': npairs, 'alive_odd': alive, 'trans': nt,
                              'sec': round(time.time() - t0, 1)}) + '\n'); out.flush()
        print(M, N, npairs, 'alive', alive[:5], f'{time.time()-t0:.1f}s', flush=True)
