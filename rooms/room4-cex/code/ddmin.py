"""ddmin.py M L mods [amin]: minimise the number of double-duty values (advanced at seam i-1 AND
displaced at seam i, same team) with single-use OFF.  k* >= 1  <=>  single-use model UNSAT."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, time; sys.path.insert(0,_ROOT)
from cex import *
M,L=int(sys.argv[1]),int(sys.argv[2]); mods=tuple(int(x) for x in sys.argv[3].split(',') if x)
amin=int(sys.argv[4]) if len(sys.argv)>4 else 4
desig=("AB"*L)[:L]
m=Model(M,L,desig,gap=3,k=1,diffuse=True,single_use=False,asplit=mods,asplit_min=amin,eager=True)
dd=[]
for t in "AB":
    for v in m.V:
        if v in m.D[t] and v in m.H[t]:
            x=m._new(); m.add([-m.D[t][v],-m.H[t][v],x]); dd.append(x)
tot=m.totalizer(dd,len(dd)); bound=(int(sys.argv[5]) if len(sys.argv)>5 else None); best=None
base={"exp":"ddmin","M":M,"L":L,"asplit":mods,"amin":amin}
while True:
    v,s,w=m.solve(assumptions=[] if bound is None else [-tot.rhs[bound]])
    if v!="SAT":
        log(dict(base,step="final",verdict_below=v,below=bound,best=best,secs=s)); break
    a=audit(w); k=sum(len(a["double_duty"][t]) for t in "AB"); best=k
    where={t:sorted(a["double_duty"][t]) for t in "AB"}
    nm=f"dd_M{M}_L{L}_{'-'.join(map(str,mods))}_m{amin}_k{k}.json"; save_witness(w,_DATA + "/witness/"+nm)
    log(dict(base,step="sat",k=k,where=where,disp={t:[len(x) for x in a["disp"][t]] for t in "AB"},secs=s,witness=nm))
    if k==0 or len(sys.argv)>5: break
    bound=k-1
