"""Phase-by-phase ordering test for Erdos #197.
Given a set S (as sorted list of disjoint integer intervals), and a block I=(lo,hi] of S
whose lower part S_< = S ∩ [1,lo] is placed entirely before I, decide whether I can be
ordered so that: (1) no internal 3-AP has its middle between its ends; (2) for y<z in I with
x=2y-z in S_<, z precedes y; and report (3) violations y in I, x in S_<, 2y-x in S above hi."""
import itertools
from pysat.solvers import Cadical153
def in_set(n, ivs):
    return any(a < n <= b for a, b in ivs)
def check_block(ivs, blk, timeout=None):
    lo, hi = blk
    I = list(range(lo+1, hi+1)); m = len(I); idx = {v:i for i,v in enumerate(I)}
    lower = [x for x in range(1, lo+1) if in_set(x, ivs)]
    lowset = set(lower)
    # (3) forced failures
    bad3 = [(x,y,2*y-x) for y in I for x in lower if 2*y-x > hi and in_set(2*y-x, ivs)]
    var = {}
    def P(i,j):  # literal: I[i] before I[j]
        if i < j: 
            if (i,j) not in var: var[(i,j)] = len(var)+1
            return var[(i,j)]
        return -P(j,i)
    s = Cadical153()
    for i in range(m):
        for j in range(m):
            if i==j: continue
            for k in range(m):
                if k==i or k==j: continue
                s.add_clause([-P(i,j), -P(j,k), P(i,k)])
    # (1) internal APs
    for a in range(m):
        for c in range(a+2, m, 2):
            b = (a+c)//2
            s.add_clause([-P(a,b), -P(b,c)])
            s.add_clause([-P(c,b), -P(b,a)])
    # (2) cross precedence
    ncross = 0
    for y in I:
        for z in I:
            if z > y and (2*y - z) in lowset:
                s.add_clause([P(idx[z], idx[y])]); ncross += 1
    ok = s.solve()
    order = None
    if ok:
        model = set(l for l in s.get_model() if l > 0)
        before = lambda i,j: (P(i,j) in model) if i<j else not (P(j,i) in model)
        import functools
        order = sorted(range(m), key=functools.cmp_to_key(lambda i,j: -1 if before(i,j) else 1))
        order = [I[i] for i in order]
    return ok, ncross, bad3[:5], len(bad3), order
