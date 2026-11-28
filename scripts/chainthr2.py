from chain import chainset
from lazy import solve
def unsat(A,rho,d,cap=460):
    P=chainset(A,rho,d)
    if len(P)>cap: return None
    return not solve(P)[0]
for d,As in ((4,(20,30,60)),(5,(15,20,30)),(6,(12,16,20))):
    out=[]
    for A in As:
        lo,hi=1.0,1.4; u=unsat(A,hi,d)
        if u is None: out.append(f'A={A}:cap'); continue
        if not u: out.append(f'A={A}: >1.4'); continue
        for _ in range(8):
            mid=(lo+hi)/2; u=unsat(A,mid,d)
            if u is None: break
            if u: hi=mid
            else: lo=mid
        out.append(f'A={A}:({lo:.3f},{hi:.3f}]')
    print('d=',d,' '.join(out),flush=True)
