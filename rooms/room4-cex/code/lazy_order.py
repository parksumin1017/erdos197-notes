"""lazy_order.py -- Round 7, task 2: exact AP-free order check with LAZY transitivity (CEGAR), for windows too large
for the eager encoding (N ~ 1024).  Variables x_ij (i<j) = 'v_i before v_j'.  Hard: 3-AP clauses (no monotone AP),
reflectors first.  Loop: solve; read the tournament; find all cyclic triangles (a tournament is transitive iff it has
no directed 3-cycle); add the two transitivity clauses of each violated triple; repeat until SAT-and-transitive
(order exists) or UNSAT (no order).  Sound and complete: added clauses are valid consequences of transitivity.
usage (library): check(W, R) -> (sat, rounds, added)"""
from pysat.solvers import Cadical195


def check(W, R, max_rounds=400):
    vals = sorted(set(W) | set(R)); idx = {v: i for i, v in enumerate(vals)}; n = len(vals); X = {}; top = 0
    for i in range(n):
        for j in range(i + 1, n): top += 1; X[(i, j)] = top
    lit = lambda i, j: X[(i, j)] if i < j else -X[(j, i)]
    s = Cadical195(); S = set(vals)
    for b in vals:
        for d in range(1, b + 1):
            if b - d < vals[0] or b + d > vals[-1]: break
            if b - d in S and b + d in S:
                i, j, k = idx[b - d], idx[b], idx[b + d]
                s.add_clause([-lit(i, j), -lit(j, k)]); s.add_clause([lit(i, j), lit(j, k)])
    Rs = set(R)
    for r in R:
        for v in vals:
            if v not in Rs: s.add_clause([lit(idx[r], idx[v])])
    added = 0
    for rnd in range(max_rounds):
        if not s.solve(): return False, rnd, added
        m = s.get_model(); pos = set(l for l in m if l > 0)
        before = lambda i, j: (X[(i, j)] in pos) if i < j else (X[(j, i)] not in pos)
        # score = out-degree; a transitive tournament has distinct scores; find violated triples via sorting
        out = [sum(1 for j in range(n) if j != i and before(i, j)) for i in range(n)]
        order = sorted(range(n), key=lambda i: -out[i]); viol = 0
        for a in range(n):
            ia = order[a]
            for b in range(a + 1, n):
                ib = order[b]
                if not before(ia, ib):          # ib before ia although ia ranks higher: add cycle clauses
                    # add transitivity clauses for all c forming a cycle with (ib -> ia)
                    for c in range(n):
                        if c in (ia, ib): continue
                        if before(ia, c) and before(c, ib):        # ia->c->ib->ia cycle
                            s.add_clause([-lit(ia, c), -lit(c, ib), lit(ia, ib)]); viol += 1
            if viol > 20000: break
        if viol == 0:
            # double-check transitivity fully (no 3-cycles)
            ok = all(before(order[a], order[b]) for a in range(n) for b in range(a + 1, n))
            if ok: return True, rnd, added
        added += viol
    raise RuntimeError('max rounds')
