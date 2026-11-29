"""idle2.py M L mods [su_blocks]: ask for a model with single-use on given blocks (default all) in which
some B value of B2 is IDLE: neither advanced at seam 1 nor displaced at seam 2.
UNSAT => every B value of B2 must take a role (COVER-2)."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys; sys.path.insert(0,_ROOT)
from cex import *
M,L=int(sys.argv[1]),int(sys.argv[2]); mods=tuple(int(x) for x in sys.argv[3].split(','))
sub=tuple(int(x) for x in sys.argv[4].split(',')) if len(sys.argv)>4 else True
m=Model(M,L,("AB"*L)[:L],gap=3,k=1,diffuse=True,single_use=sub,asplit=mods,eager=True)
# exact role indicators: adv_v -> exists u in B∩B1 with v before u ; we need NOT adv and NOT disp exactly,
# H/D are only upward-forced, so 'H_v false' already means v is not advanced; same for D.
zs=[]
for v in m.blocks[2]:
    z=m._new(); zs.append(z); m.add([-z,m.inT("B",v)]); m.add([-z,-m.H["B"][v]]); m.add([-z,-m.D["B"][v]])
m.add(zs)
v,s,w=m.solve()
row={"exp":"idle2","M":M,"L":L,"mods":mods,"su_blocks":sys.argv[4] if len(sys.argv)>4 else "all","verdict":v,"secs":s}
if w:
    a=audit(w); adv=set(a["adv"]["B"][1]); disp=set(a["disp"]["B"][2])
    row["idle"]=[x for x in m.blocks[2] if w["col"][x]=="B" and x not in adv and x not in disp]
log(row)
