"""p5avoid.py M [pats] : colouring-only SAT: axioms (ABAB, gap 3, floor 1/4, cap 1/2, mod-4 split) + forbid every
instance of P5 (and P6) for both teams (shifted windows).  SAT => the existence lemma 'P5/P6 always present' fails
at this scale; the witness colouring is saved and its B1 minority printed."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, json; sys.path.insert(0,_ROOT)
from patlib import generalise, colouring_solver, add_pattern, blocks_of
from cex import log
M=int(sys.argv[1]); which=sys.argv[2] if len(sys.argv)>2 else "P5,P6"
m12=[['B',13,40,67,[0,1,2]],['B',16,33,50,[0,1,2]],['B',20,30,40,[0,1,1]],['B',30,40,50,[1,1,2]],['B',33,50,67,[1,2,2]]]
m8=[['B',10,24,38,[0,1,2]],['B',11,21,31,[0,1,1]],['B',11,38,65,[0,2,3]],['B',15,18,21,[0,1,1]],['B',18,21,24,[1,1,1]],['B',24,31,38,[1,1,2]]]
pats={"P5":generalise(m12,12,4),"P6":generalise(m8,8,4)}
mods=tuple(int(x) for x in sys.argv[3].split(",")) if len(sys.argv)>3 else (4,)
s,A,inT=colouring_solver(M,4,mods=mods)
n=sum(add_pattern(s,A,inT,pats[p],M,4) for p in which.split(','))
ok=s.solve()
row={"exp":"p5avoid","M":M,"patterns":which,"mods":mods,"instances":n,"verdict":"SAT" if ok else "UNSAT"}
if ok:
    mdl=set(l for l in s.get_model() if l>0); col={v:("A" if A[v] in mdl else "B") for v in A}
    bl=blocks_of(M,4); row["B_in_B1"]=[v for v in bl[1] if col[v]=="B"]; row["A_in_B2_count"]=sum(col[v]=="A" for v in bl[2])
    json.dump({"M":M,"L":4,"col":"".join(col[v] for v in sorted(col))},open(f"{_DATA}/witness/p5avoid_M{M}_{which.replace(',','')}.json","w"))
log(row)
