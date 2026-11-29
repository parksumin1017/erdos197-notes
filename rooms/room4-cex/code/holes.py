"""holes.py M where frac nsamp : sample colourings (ABAB, gap 3, floor 1/4 outside the hole, cap 1/2, mod-4 split)
with a forced hole in a minority: where in {B1bot,B1mid,B1top,B2bot,B2top,B3bot,B3top} = block/position of a hole of
length |B|/frac in that block's minority (minority floor is then counted on the remaining part); then run the exact
order oracle (forced WMD + single use) on each sampled colouring."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, json, random, time; sys.path.insert(0,_ROOT)
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195
from patlib import order_check, blocks_of
from cex import log
M=int(sys.argv[1]); where=sys.argv[2]; frac=int(sys.argv[3]); ns=int(sys.argv[4]); L=4; desig="ABAB"
bl=blocks_of(M,L); rng=random.Random(hash((M,where,frac))%1000)
top=[0]; cls=[]
def new(): top[0]+=1; return top[0]
A={v:new() for b in bl for v in b}
def inT(t,v): return A[v] if t=="A" else -A[v]
def card(l,k,kind):
    if kind=="ge" and k<=0: return
    e=(CardEnc.atleast if kind=="ge" else CardEnc.atmost)(lits=l,bound=k,top_id=top[0],encoding=EncType.seqcounter); top[0]=max(top[0],e.nv); cls.extend(e.clauses)
hb=int(where[1]); pos=where[2:]
for i,b in enumerate(bl):
    t=desig[i]; o="B" if t=="A" else "A"; n=len(b); hole=set()
    if i==hb:
        hl=n//frac; start={"bot":0,"mid":(n-hl)//2,"top":n-hl}[pos]; hole=set(b[start:start+hl])
        for v in hole: cls.append([-inT(t,v)])
    card([inT(t,v) for v in b],-(-(n-len(hole))//4),"ge"); card([inT(t,v) for v in b],n//2,"le"); card([inT(o,v) for v in b],1,"ge")
    for v in b:
        for g in (1,2):
            if v+g<=b[-1]: cls.append([-inT(t,v),-inT(t,v+g)])
    if n>=16:
        for c in range(4):
            sec=[v for v in b if v%4==c]; cls.append([A[v] for v in sec]); cls.append([-A[v] for v in sec])
s=Cadical195(bootstrap_with=cls)
res=[]
for k in range(ns):
    ass=[rng.choice([1,-1])*A[v] for v in rng.sample(sorted(A),len(A)//10)]
    ok=s.solve(assumptions=ass)
    if not ok:
        ok=s.solve()
        if not ok: res.append("colouring-infeasible"); break
    mdl=set(l for l in s.get_model() if l>0); col={v:("A" if A[v] in mdl else "B") for v in A}
    r=order_check(col,M,L)
    res.append("ESCAPE" if r is None else len(r["mus"]))
    if r is None: json.dump({"M":M,"L":L,"col":"".join(col[v] for v in sorted(col))},open(f"{_DATA}/witness/hole_escape_M{M}_{where}_{frac}.json","w"))
log({"exp":"holes","M":M,"where":where,"hole_frac":f"1/{frac}","samples":res})
