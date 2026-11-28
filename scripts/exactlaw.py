from kappa import tower
from lazy import solve
import math
def minl(A,d):
    l=0
    while True:
        if not solve(tower(A,l,d))[0]: return l
        l+=1
        if l>A: return None
for d in (3,4,5):
    res=[]; mism=[]
    for A in range(10, 90 if d<5 else 70):
        l=minl(A,d); res.append((A,l))
        pred=math.floor(A/2**(d-1)) if d>=4 else A//4+1
        if l!=max(pred,1): mism.append((A,l,pred))
    print('d=',d,'mismatches vs floor(A/2^(d-1)) [d=3: A//4+1]:',mism[:30],'count',len(mism),'of',len(res),flush=True)
