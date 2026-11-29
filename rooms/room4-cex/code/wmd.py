"""wmd.py M L seam [free]: is Whole-Minority Donation forced? Asks for a witness in which
the payer (minority team of B_seam) has at least one minority value of B_seam NOT displaced at seam."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys; sys.path.insert(0,_ROOT)
from cex import *
M,L,seam=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); free=len(sys.argv)>4
desig=("AB"*L)[:L]; t=desig[seam]
m=Model(M,L,desig,gap=3,k=1,diffuse=True,single_use=True,payer_only=not free,eager=True)
zs=[]
for y in m.blocks[seam]:
    z=m._new(); zs.append(z); m.add([-z,m.inT(t,y)]); m.add([-z,-m.D[t][y]])
m.add(zs)
v,s,w=m.solve()
row={"exp":"wmd","M":M,"L":L,"seam":seam,"payer_only":not free,"verdict":v,"secs":s}
if w:
    a=audit(w); row["disp"]={tt:[len(x) for x in a["disp"][tt]] for tt in "AB"}; row["minority_sizes"]=a["minority_sizes"]
    blk=m.blocks[seam]; mn=[y for y in blk if w["col"][y]==t]; nd=[y for y in mn if y not in set(a["disp"][t][seam])]
    row["undisplaced_minority"]=nd; row["Y_threshold"]=5*len(blk)/4+blk[0]-1
    save_witness(w,f"{_DATA}/witness/wmd_M{M}_L{L}_s{seam}_p{int(not free)}.json")
log(row)
