"""mus3.py M L mods drop1;drop2  : same group structure as mus.py, all groups ON except the listed
ones (names like 'asplit mod3 B1'). Reports SAT/UNSAT and, if UNSAT, the solver core."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, time; sys.path.insert(0,_ROOT)
from cex import *
M,L=int(sys.argv[1]),int(sys.argv[2]); mods=tuple(int(x) for x in sys.argv[3].split(','))
drop=set(x for x in (sys.argv[4].split(';') if len(sys.argv)>4 else []) if x)
amin=4; desig=("AB"*L)[:L]
m=Model(M,L,desig,gap=3,k=1,diffuse=False,single_use=False,eager=True)
groups={}
def sel(name):
    s=m._new(); groups[s]=name; return s
for mod in mods:
    for i,blk in enumerate(m.blocks):
        if len(blk)<amin*mod: continue
        s=sel(f"asplit mod{mod} B{i}")
        for c in range(mod):
            sec=[v for v in blk if v%mod==c]; m.add([-s]+[m.a[v] for v in sec]); m.add([-s]+[-m.a[v] for v in sec])
for i,blk in enumerate(m.blocks):
    t=desig[i]; s=sel(f"diffuse B{i}")
    enc=CardEnc.atleast(lits=[m.inT(t,v) for v in blk],bound=-(-len(blk)//4),top_id=m.top,encoding=EncType.seqcounter)
    m.top=max(m.top,enc.nv); [m.add([-s]+c) for c in enc.clauses]
for t in "AB":
    for i in range(1,L-1):
        s=sel(f"su {t} B{i}"); [m.add([-s,-m.D[t][v],-m.H[t][v]]) for v in m.blocks[i]]
keepmode=len(sys.argv)>5 and sys.argv[5]=='keep'
act=[s for s,n in groups.items() if (n in drop if keepmode else n not in drop)]
t0=time.time(); ok=m.solver.solve(assumptions=act)
row={"exp":"mus3","M":M,"L":L,"mods":mods,("kept" if keepmode else "dropped"):sorted(drop),"verdict":"SAT" if ok else "UNSAT","secs":round(time.time()-t0,1)}
if not ok: row["core"]=[groups[l] for l in m.solver.get_core() if l in groups]
else:
    import numpy as np
    pos=np.zeros(m.top+2,dtype=bool); mv=np.array([l for l in m.solver.get_model() if 0<l<=m.top]); pos[mv]=True
    w=m.extract(pos); a=audit(w)
    tag=(sys.argv[6] if len(sys.argv)>6 else "x")
    save_witness(w,f"{_DATA}/witness/mus_{tag}.json"); row["witness"]=f"mus_{tag}.json"
    row["double_duty"]={t:sorted(a["double_duty"][t]) for t in "AB"}
    row["disp"]={t:[len(x) for x in a["disp"][t]] for t in "AB"}
log(row)
