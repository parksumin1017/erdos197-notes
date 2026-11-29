"""bq_pay.py M conf minfrac mods : 3-block window ABA, centre B1 with B minority.  conf=1 confines B's minority
of B1 to the bottom quarter (bridge-free zone, Lemma GP demand = 0); conf=0 free.  Minimise B's displaced values
(seams 0 and 1) under single use, gap 3, floor ceil(|B|/minfrac), ASPLIT mods."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, time; sys.path.insert(0,_ROOT)
from cex import *
from hgraph import hgraph, max_matching
M=int(sys.argv[1]); conf=int(sys.argv[2]); mf=int(sys.argv[3]); mods=tuple(int(x) for x in sys.argv[4].split(',') if x) if len(sys.argv)>4 else ()
m=Model(M,3,"ABA",gap=3,k=1,diffuse=True,minfrac=mf,single_use=True,asplit=mods,eager=True)
b1=m.blocks[1]
if conf:
    for v in b1:
        if v > b1[0]-1+len(b1)//4: m.add([-m.inT("B",v)])
lits=[m.D["B"][u] for s_ in (0,1) for u in m.blocks[s_]]
tot=m.totalizer(lits,len(lits)); bound=None; best=None; t0=time.time()
while time.time()-t0<1500:
    v,s,w=m.solve(assumptions=[] if bound is None else [-tot.rhs[bound]])
    if v!="SAT": break
    a=audit(w); val=len(a["disp"]["B"][0])+len(a["disp"]["B"][1]); best=val
    nu=max_matching(hgraph(w["col"],m.blocks,"B",1))
    log({"exp":"bq_pay","M":M,"conf":conf,"minfrac":mf,"mods":mods,"step":"sat","B_disp":val,"disp":{t:[len(x) for x in a["disp"][t]] for t in "AB"},
         "nu_B":nu,"B_in_B1":[x for x in b1 if w["col"][x]=="B"],"secs":s})
    if val==0: v="ZERO"; break
    bound=val-1
log({"exp":"bq_pay","M":M,"conf":conf,"minfrac":mf,"mods":mods,"step":"final","best":best,"verdict_below":v,"secs":round(time.time()-t0,1)})
