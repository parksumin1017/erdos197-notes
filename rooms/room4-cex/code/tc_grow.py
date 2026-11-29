"""tc_grow.py -- Round 3, task 3: does a Theorem C team order extend block by block, and how many predecessors
must a fixed early element e (the team's smallest window value) have?
For L = L0..Lmax (window (M, M 2^L]):
  exact  : min over ALL 3-AP-free orders of the L-block window of pred(e)      (a valid lower bound for any
           omega-order: its restriction to the window is such an order)
  greedy : the order found at L-1 is FROZEN (relative order of old values fixed by unit clauses), new block
           inserted anywhere; min pred(e) under that constraint (UNSAT = the frozen prefix does not extend)
Objectives (argument obj): pred  = pred(e), e = the team's smallest window value;
                           prefix = #window values outside Pi = T cap B_0 that precede some element of Pi
                                    (Pi as an initial segment, room 3's R18 premise read as a count);
                           prefix2 = same, counting only values of blocks >= 2 (Pi's own neighbour block free).
usage: python3 tc_grow.py M phiA team L0 Lmax obj [wmd]"""
import sys, os, json, time
from tc_common import window, TeamOrder, LOGS
M, phi, team, L0, Lmax = int(sys.argv[1]), (sys.argv[2] if sys.argv[2] == 'rot4' else float(sys.argv[2])), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
obj = sys.argv[6]; wmd = len(sys.argv) > 7 and sys.argv[7] == '1'
frozen = None
for L in range(L0, Lmax + 1):
    col = window(M, L, phi)
    for mode in ('exact', 'greedy'):
        if mode == 'greedy' and frozen is None and L > L0: continue
        t0 = time.time(); o = TeamOrder(col, M, L, team, wmd=wmd); e = o.S[0]
        if mode == 'greedy' and L > L0:
            for i in range(len(frozen) - 1):
                o.s.add_clause([o.bf(frozen[i], frozen[i + 1])])
        if obj == 'pred':
            t = o.tot([o.bf(v, e) for v in o.S if v != e])
        else:
            Pi = [v for v in o.S if o.blk[v] == 0]; ps = []
            for v in o.S:
                if o.blk[v] == 0 or (obj == 'prefix2' and o.blk[v] == 1): continue
                p = o.new(); ps.append(p)
                for q in Pi: o.s.add_clause([-o.bf(v, q), p])
            t = o.tot(ps)
        m, _ = o.minimise(t)
        row = dict(exp='tc_grow', obj=obj, M=M, phiA=phi, team=team, wmd=wmd, L=L, mode=mode, e=e, n=len(o.S),
                   min_pred=m, extends=(m is not None), secs=round(time.time() - t0, 1))
        if m is not None:
            ordr = o.order(); row['pred_set_blocks'] = [o.blk[v] for v in ordr[:ordr.index(e)]]
            if mode == 'greedy' or L == L0: frozen = ordr
        elif mode == 'greedy':
            frozen = None
        print(json.dumps({k: v for k, v in row.items() if k != 'pred_set_blocks'}), flush=True)
        open(os.path.join(LOGS, 'tc_grow.jsonl'), 'a').write(json.dumps(row) + '\n')
        del o
