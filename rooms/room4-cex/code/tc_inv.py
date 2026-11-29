"""tc_inv.py -- Round 3, task 2: exact per-anchor minimum of Inv_T on a Theorem C 4-block window.
Anchor a (a = 1, 2) = the anchor whose seams are s1 = seam a-1, s2 = seam a (L-2PRICE), so
Inv_T(anchor a) = x_{a-1}(T) + x_a(T), x_i = #inverted pairs (u in B_i, w in B_{i+1}, w before u).
Reports min, presence |B_a cap T| and the L-DOUBLE-DUTY threshold presence+1, then whether both anchors' minima
are attained by ONE order of the team (joint), and the min of Inv(anchor1)+Inv(anchor2).
usage: python3 tc_inv.py M phiA wmd(0/1)"""
import sys, os, json, time
from tc_common import window, TeamOrder, LOGS
M, phi, wmd = int(sys.argv[1]), (sys.argv[2] if sys.argv[2] == 'rot4' else float(sys.argv[2])), int(sys.argv[3]); L = 4
col = window(M, L, phi)
for team in 'AB':
    t0 = time.time(); o = TeamOrder(col, M, L, team, wmd=bool(wmd))
    x = [o.seam_lits(i) for i in range(L - 1)]
    tA = [o.tot(x[0] + x[1]), o.tot(x[1] + x[2])]
    res = {}
    for a in (1, 2):
        m, _ = o.minimise(tA[a - 1]); pres = sum(1 for v in o.S if o.blk[v] == a)
        res[a] = dict(min=m, presence=pres, threshold=pres + 1)
    joint = o.solve([-tA[0].rhs[res[1]['min']], -tA[1].rhs[res[2]['min']]])
    # joint: Inv(anchor1)+Inv(anchor2) = x0 + 2 x1 + x2 (x1 literals listed twice in the totalizer)
    ts = o.tot(x[0] + x[1] + x[1] + x[2])
    msum, _ = o.minimise(ts)
    owner = {a: ('A' if (__import__('math').log2(M) + a) % 2 else 'B') for a in (1, 2)}
    row = dict(exp='tc_inv', M=M, phiA=phi, wmd=wmd, team=team, n=len(o.S),
               anchors={str(a): dict(res[a], role=('n/a (rot4)' if phi == 'rot4' else ('minority' if owner[a] == team else 'majority'))) for a in (1, 2)},
               joint_minima_attainable=joint, min_sum_two_anchors=msum, sum_of_minima=res[1]['min'] + res[2]['min'], secs=round(time.time() - t0, 1))
    print(json.dumps(row))
    open(os.path.join(LOGS, 'tc_inv.jsonl'), 'a').write(json.dumps(row) + '\n')
