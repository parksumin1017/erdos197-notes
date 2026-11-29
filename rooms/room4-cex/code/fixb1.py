"""fixb1.py start end : for each B1 pattern allowed by mod4-B1 alone (45 patterns), fix B1's colouring
and solve K2 - {mod3 B1, mod4 B1} (= mod8 B2, mod8 B3, diffuse B0, diffuse B3, su B on B1,B2,B3).
SAT for a pattern other than (17,22,27,32) => mod3 B1 is necessary in K2 (witness saved)."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, time; sys.path.insert(0,_ROOT)
from itertools import combinations
from cex import *
import numpy as np
B1=list(range(17,33))
pats=[]
for k in range(1,7):
    for S in combinations(B1,k):
        if any(b-a<3 for a,b in zip(S,S[1:])): continue
        if all(any(v%4==c for v in S) for c in range(4)) and all(any(v%4==c and v not in S for v in B1) for c in range(4)): pats.append(S)
a0,a1=int(sys.argv[1]),int(sys.argv[2]); tl=float(sys.argv[3]) if len(sys.argv)>3 else 600
for P in pats[a0:a1]:
    m=Model(8,5,"ABABA",gap=3,k=1,diffuse=False,single_use=("B" and (1,2,3)),su_teams="B",asplit=(),eager=True)
    for mod,i in ((8,2),(8,3)):
        blk=m.blocks[i]
        for c in range(mod):
            sec=[v for v in blk if v%mod==c]; m.add([m.a[v] for v in sec]); m.add([-m.a[v] for v in sec])
    for i in (0,3):
        blk=m.blocks[i]; t=m.desig[i]
        enc=CardEnc.atleast(lits=[m.inT(t,v) for v in blk],bound=-(-len(blk)//4),top_id=m.top,encoding=EncType.seqcounter)
        m.top=max(m.top,enc.nv); [m.add(c) for c in enc.clauses]
    for v in B1: m.add([m.inT("B" if v in P else "A", v)])
    t0=time.time()
    # time-limited solve via interrupt
    import threading
    timer=threading.Timer(tl, lambda: m.solver.interrupt()); timer.start()
    ok=m.solver.solve_limited(expect_interrupt=True); timer.cancel()
    row={"exp":"fixb1","pattern":P,"verdict":{True:"SAT",False:"UNSAT",None:"TIMEOUT"}[ok],"secs":round(time.time()-t0,1)}
    if ok:
        pos=np.zeros(m.top+2,dtype=bool); mv=np.array([l for l in m.solver.get_model() if 0<l<=m.top]); pos[mv]=True
        w=m.extract(pos); au=audit(w); row["double_duty_B"]=au["double_duty"]["B"]
        save_witness(w,f"{_DATA}/witness/fixb1_{'-'.join(map(str,P))}.json")
    log(row)
