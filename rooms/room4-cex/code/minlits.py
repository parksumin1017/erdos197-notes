"""minlits.py M L mods target [--su]: minimise a count in the free-payer model (default single-use OFF).
target: advB1 = #B values of B2 advanced at seam 1 ; dispB2 = #B values of B2 displaced at seam 2 ;
        advB1+dispB2 (sum) ; dispB1 ; advB0 (#B values of B1 advanced at seam 0)"""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, time; sys.path.insert(0,_ROOT)
from cex import *
M,L=int(sys.argv[1]),int(sys.argv[2]); mods=tuple(int(x) for x in sys.argv[3].split(',') if x); tgt=sys.argv[4]
su="--su" in sys.argv; tl=float(sys.argv[sys.argv.index("--tl")+1]) if "--tl" in sys.argv else 1e9
desig=("AB"*L)[:L]
m=Model(M,L,desig,gap=3,k=1,diffuse=True,single_use=su,asplit=mods,eager=True)
def lits(name):
    if name=="advB1": return [m.H["B"][v] for v in m.blocks[2]]
    if name=="dispB2": return [m.D["B"][v] for v in m.blocks[2]]
    if name=="dispB1": return [m.D["B"][v] for v in m.blocks[1]]
    if name=="advB0": return [m.H["B"][v] for v in m.blocks[1]]
def count(a,name):
    return {"advB1":len(a["adv"]["B"][1]),"dispB2":len(a["disp"]["B"][2]),"dispB1":len(a["disp"]["B"][1]),"advB0":len(a["adv"]["B"][0])}[name]
parts=tgt.split("+"); ls=sum((lits(p) for p in parts),[])
tot=m.totalizer(ls,len(ls)); bound=None; best=None; t0=time.time()
base={"exp":"minlits","M":M,"L":L,"mods":mods,"target":tgt,"su":su}
while True:
    if time.time()-t0>tl: log(dict(base,step="final",verdict_below="TIMEOUT",below=bound,best=best)); break
    v,s,w=m.solve(assumptions=[] if bound is None else [-tot.rhs[bound]])
    if v!="SAT": log(dict(base,step="final",verdict_below=v,below=bound,best=best,secs=s)); break
    a=audit(w); val=sum(count(a,p) for p in parts); best=val
    BinB2=sum(w["col"][x]=="B" for x in m.blocks[2]); BinB1=sum(w["col"][x]=="B" for x in m.blocks[1])
    log(dict(base,step="sat",val=val,advB1=count(a,"advB1"),dispB2=count(a,"dispB2"),dispB1=count(a,"dispB1"),advB0=count(a,"advB0"),
             B_in_B1=BinB1,B_in_B2=BinB2,double_duty={t:len(a["double_duty"][t]) for t in "AB"},secs=s))
    if val==0: break
    bound=val-1
