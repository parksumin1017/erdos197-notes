"""forced.py M mods test : L=3 ABA free payer, su, diffuse, ASPLIT mods. centre minority T=B.
test=u_all  : ask for a witness where some B value of B0 is NOT displaced at seam 0
test=y_zero : ask for a witness where B displaces nothing at seam 1
test=y_le k : B displaces <= k at seam 1"""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys; sys.path.insert(0,_ROOT)
from cex import *
M=int(sys.argv[1]); mods=tuple(int(x) for x in sys.argv[2].split(',')); test=sys.argv[3]
m=Model(M,3,"ABA",gap=3,k=1,diffuse=True,single_use=True,asplit=mods,eager=True)
if test=="u_all":
    zs=[]
    for u in m.blocks[0]:
        z=m._new(); zs.append(z); m.add([-z,m.inT("B",u)]); m.add([-z,-m.D["B"][u]])
    m.add(zs)
elif test=="y_zero":
    for y in m.blocks[1]: m.add([-m.D["B"][y]])
elif test=="y_le":
    k=int(sys.argv[4]); enc=CardEnc.atmost(lits=[m.D["B"][y] for y in m.blocks[1]],bound=k,top_id=m.top,encoding=EncType.seqcounter)
    m.top=max(m.top,enc.nv); [m.add(c) for c in enc.clauses]
v,s,w=m.solve()
row={"exp":"forced","M":M,"asplit":mods,"test":" ".join(sys.argv[3:]),"verdict":v,"secs":s}
if w:
    a=audit(w); row["disp"]={t:[len(x) for x in a["disp"][t]] for t in "AB"}; row["adv"]={t:[len(x) for x in a["adv"][t]] for t in "AB"}
    row["B_in_B0"]=sum(w["col"][u]=="B" for u in m.blocks[0]); row["minority_sizes"]=a["minority_sizes"]
    save_witness(w,f"{_DATA}/witness/forced_M{M}_{'-'.join(map(str,mods))}_{'_'.join(sys.argv[3:])}.json")
log(row)
