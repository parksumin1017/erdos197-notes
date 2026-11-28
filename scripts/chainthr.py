from chain import chainset
from lazy import solve
import sys
def unsat(A,rho,d):
    P=chainset(A,rho,d)
    if len(P)>380: return None
    return not solve(P)[0]
for d in (2,3,4,5,6):
    out=[]
    for A in (40,80):
        lo,hi=1.0,1.6
        if not unsat(A,hi,d): out.append(f'A={A}: none<=1.6'); continue
        ok=True
        for _ in range(9):
            mid=(lo+hi)/2; u=unsat(A,mid,d)
            if u is None: ok=False; break
            if u: hi=mid
            else: lo=mid
        out.append(f'A={A}: rho_d in ({lo:.3f},{hi:.3f}]' + ('' if ok else ' cap'))
    print('d=',d,' '.join(out),flush=True)
