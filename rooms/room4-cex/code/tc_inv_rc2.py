"""tc_inv_rc2.py -- same measurement as tc_inv.py (per-anchor exact min of Inv_T, joint attainability) with a
core-guided MaxSAT solver (RC2) instead of totalizer bisection; for M = 16 where bisection timed out.
usage: python3 tc_inv_rc2.py M phiA team [anchors e.g. 1 or 12]"""
import sys, os, json, time, math
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195
from tc_common import window, TeamOrder, LOGS


class Rec:                       # records clauses instead of solving
    def __init__(self): self.cl = []
    def add_clause(self, c): self.cl.append(list(c))


M, phi, team = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; L = 4
ANCH = [int(c) for c in (sys.argv[4] if len(sys.argv) > 4 else '12')]
col = window(M, L, phi); t0 = time.time()
o = TeamOrder.__new__(TeamOrder)
# build with a recording "solver"
import tc_common
orig = tc_common.Cadical195; tc_common.Cadical195 = Rec
o = TeamOrder(col, M, L, team); tc_common.Cadical195 = orig
hard = o.s.cl; x = [o.seam_lits(i) for i in range(L - 1)]
res = {}
for a in ANCH:
    w = WCNF()
    for c in hard: w.append(c)
    for l in x[a - 1] + x[a]: w.append([-l], weight=1)
    with RC2(w, solver='cd19') as r:
        m = r.compute(); res[a] = dict(min=r.cost, presence=sum(1 for v in o.S if o.blk[v] == a))
    res[a]['threshold'] = res[a]['presence'] + 1
    print(a, res[a], round(time.time() - t0, 1), flush=True)
s = Cadical195(bootstrap_with=hard); top = o.top
for a in ANCH:
    e = CardEnc.atmost(x[a - 1] + x[a], bound=res[a]['min'], top_id=top, encoding=EncType.seqcounter)
    top = max(top, e.nv); [s.add_clause(c) for c in e.clauses]
joint = s.solve() if len(ANCH) == 2 else None
owner = {a: ('A' if (int(math.log2(M)) + a) % 2 else 'B') for a in (1, 2)}
row = dict(exp='tc_inv', solver='rc2', M=M, phiA=phi, wmd=0, team=team, n=len(o.S),
           anchors={str(a): dict(res[a], role='minority' if owner[a] == team else 'majority') for a in ANCH},
           joint_minima_attainable=joint, secs=round(time.time() - t0, 1))
print(json.dumps(row)); open(os.path.join(LOGS, 'tc_inv.jsonl'), 'a').write(json.dumps(row) + '\n')
