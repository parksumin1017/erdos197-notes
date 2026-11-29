"""idle.py M L desig team j mods(or -) [su_blocks]: exists value of `team` in block j that is IDLE
(not advanced at seam j-1, not displaced at seam j)?  UNSAT => COVER(team, j)."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys; sys.path.insert(0,_ROOT)
from cex import *
M,L,desig,T,j=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5])
mods=tuple(int(x) for x in sys.argv[6].split(',')) if sys.argv[6]!='-' else ()
sub=tuple(int(x) for x in sys.argv[7].split(',')) if len(sys.argv)>7 else True
m=Model(M,L,desig,gap=3,k=1,diffuse=True,single_use=sub,asplit=mods,eager=True)
zs=[]
for v in m.blocks[j]:
    z=m._new(); zs.append(z); m.add([-z,m.inT(T,v)]); m.add([-z,-m.H[T][v]]); m.add([-z,-m.D[T][v]])
m.add(zs)
v,s,w=m.solve()
row={"exp":"idle","M":M,"L":L,"desig":desig,"team":T,"block":j,"mods":mods,"su":str(sub),"verdict":v,"secs":s}
if w:
    a=audit(w); adv=set(a["adv"][T][j-1]); disp=set(a["disp"][T][j])
    row["idle"]=[x for x in m.blocks[j] if w["col"][x]==T and x not in adv and x not in disp]
    row["T_in_block"]=sum(w["col"][x]==T for x in m.blocks[j])
    save_witness(w,f"{_DATA}/witness/idle_M{M}_L{L}_{T}{j}_{'-'.join(map(str,mods))}.json")
log(row)
