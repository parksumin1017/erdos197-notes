"""maxidle.py M L desig team j mods(or -) [tl]: maximise the number of IDLE values of team in block j."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, time; sys.path.insert(0,_ROOT)
from cex import *
M,L,desig,T,j=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5])
mods=tuple(int(x) for x in sys.argv[6].split(',')) if sys.argv[6]!='-' else ()
tl=float(sys.argv[7]) if len(sys.argv)>7 else 1e9
sua=sys.argv[8] if len(sys.argv)>8 else 'all'
su_arg=True if sua=='all' else (False if sua=='off' else tuple(int(x) for x in sua.split(',')))
m=Model(M,L,desig,gap=3,k=1,diffuse=True,single_use=su_arg,asplit=mods,eager=True)
zs=[]
for v in m.blocks[j]:
    z=m._new(); zs.append(z); m.add([-z,m.inT(T,v)]); m.add([-z,-m.H[T][v]]); m.add([-z,-m.D[T][v]])
k=1; best=0; t0=time.time()
base={"exp":"maxidle","M":M,"L":L,"desig":desig,"team":T,"block":j,"mods":mods,"su":sua}
while k<=len(zs):
    if time.time()-t0>tl: log(dict(base,step="final",verdict_above="TIMEOUT",tested=k,best=best)); break
    sk=m._new(); enc=CardEnc.atleast(lits=zs,bound=k,top_id=m.top,encoding=EncType.seqcounter)
    m.top=max(m.top,enc.nv); [m.add([-sk]+c) for c in enc.clauses]
    v,s,w=m.solve(assumptions=[sk])
    if v!="SAT": log(dict(base,step="final",verdict_above=v,tested=k,best=best,secs=s)); break
    a=audit(w); adv=set(a["adv"][T][j-1]); disp=set(a["disp"][T][j])
    idle=[x for x in m.blocks[j] if w["col"][x]==T and x not in adv and x not in disp]
    best=len(idle); log(dict(base,step="sat",idle=idle,n_idle=best,T_in_block=sum(w["col"][x]==T for x in m.blocks[j]),secs=s))
    k=best+1
