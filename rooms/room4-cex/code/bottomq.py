"""bottomq.py M L gap qfrac mods [su] : minority of every block confined to the bottom 1/qfrac of its block
(qfrac=4 => the bridge-free bottom quarter of the sparse octave).  Minority floor = 1 (no diffuse axis).
Decides the single-use model (both teams) and, if SAT, reports displaced counts and H-bridge counts."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, time; sys.path.insert(0,_ROOT)
from cex import *
from hgraph import hgraph, max_matching
M,L,g,q=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
mods=tuple(int(x) for x in sys.argv[5].split(',') if x) if len(sys.argv)>5 and sys.argv[5]!='-' else ()
su=(sys.argv[6]!='off') if len(sys.argv)>6 else True
desig=("AB"*L)[:L]
m=Model(M,L,desig,gap=g,k=1,diffuse=False,single_use=su,asplit=mods,eager=True)
for i,blk in enumerate(m.blocks):
    t=desig[i]; lim=blk[0]-1+len(blk)//q
    for v in blk:
        if v>lim: m.add([-m.inT(t,v)])
v,s,w=m.solve()
row={"exp":"bottomq","M":M,"L":L,"gap":g,"qfrac":q,"mods":mods,"su":su,"verdict":v,"secs":s}
if w:
    a=audit(w,gap=g)
    row["disp"]={t:[len(x) for x in a["disp"][t]] for t in "AB"}; row["minority_sizes"]=a["minority_sizes"]
    nus=[]
    for i in range(1,L-1):
        for T in "AB":
            if desig[i]==T: nus.append(max_matching(hgraph(w["col"],m.blocks,T,i)))
    row["nu_centre_minority"]=nus
    save_witness(w,f"{_DATA}/witness/bq_M{M}_L{L}_g{g}_q{q}_{'-'.join(map(str,mods))}_su{int(su)}.json")
log(row)
