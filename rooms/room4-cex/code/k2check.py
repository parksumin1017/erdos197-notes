import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys, glob, json; sys.path.insert(0,_ROOT)
from cex import load_witness, audit
K2=["asplit mod3 B1","asplit mod4 B1","asplit mod8 B2","asplit mod8 B3","diffuse B0","diffuse B3","su B B1","su B B2","su B B3"]
def viol(w):
    M,L,col=w["M"],w["L"],w["col"]; bl=[list(range(M*2**i+1,M*2**(i+1)+1)) for i in range(L)]
    a=audit(w); out=[]
    for g in K2:
        p=g.split()
        if p[0]=="asplit":
            mod=int(p[1][3:]); i=int(p[2][1:])
            if any(len({col[v] for v in bl[i] if v%mod==c})<2 for c in range(mod)): out.append(g)
        elif p[0]=="diffuse":
            i=int(p[1][1:]); t=w["desig"][i]
            if sum(col[v]==t for v in bl[i])< -(-len(bl[i])//4): out.append(g)
        else:
            i=int(p[2][1:])
            if any(bl[i][0]<=v<=bl[i][-1] for v in a["double_duty"]["B"]): out.append(g)
    return out
for f in sorted(glob.glob(_DATA + "/witness/*M8_L5*.json"))+sorted(glob.glob(_DATA + "/witness/mus_*.json"))+sorted(glob.glob(_DATA + "/witness/dd_M8_L5*.json")):
    try: w=load_witness(f)
    except Exception as e: continue
    if w["M"]!=8 or w["L"]!=5 or w["desig"]!="ABABA": continue
    v=viol(w); print(len(v), f.split('/')[-1], v)
