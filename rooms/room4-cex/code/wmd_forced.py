"""wmd_forced.py M L mods [su on/off] : add the omega-forced Whole-Minority-Donation: every minority value y of
block i (i <= L-2) of team t = desig[i] is preceded by some t-value of block i+1 (displaced at seam i).
(Early-pair lemma: in an omega-enumeration this holds for all but finitely many minority values.)
Other inversions free.  Free payer, diffuse, gap 3."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys; sys.path.insert(0,_ROOT)
from cex import *
M,L=int(sys.argv[1]),int(sys.argv[2]); mods=tuple(int(x) for x in sys.argv[3].split(',') if x) if sys.argv[3]!='-' else ()
su=(sys.argv[4]!='off') if len(sys.argv)>4 else True
desig=("AB"*L)[:L]
m=Model(M,L,desig,gap=3,k=1,diffuse=True,single_use=su,asplit=mods,eager=True)
for i in range(L-1):
    t=desig[i]
    for y in m.blocks[i]:
        auxs=[]
        for w in m.blocks[i+1]:
            a=m._new(); auxs.append(a)
            m.add([-a,m.inT(t,w)]); m.add([-a,m.lit(t,w,y)])
        m.add([-m.inT(t,y)]+auxs)
v,s,w=m.solve()
row={"exp":"wmd_forced","M":M,"L":L,"mods":mods,"su":su,"verdict":v,"secs":s}
if w:
    a=audit(w); row["disp"]={t:[len(x) for x in a["disp"][t]] for t in "AB"}; row["minority_sizes"]=a["minority_sizes"]; row["double_duty"]={t:len(a["double_duty"][t]) for t in "AB"}
    save_witness(w,f"{_DATA}/witness/wmdF_M{M}_L{L}_{'-'.join(map(str,mods))}_su{int(su)}.json")
log(row)
