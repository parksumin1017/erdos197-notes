import itertools, math, sys, time
from pysat.solvers import Cadical153
phi=(1+5**0.5)/2
def team(which,H):
    if which=='A': return sorted({math.floor(k*phi) for k in range(1,H) if math.floor(k*phi)<=H})
    return sorted({math.floor(k*phi*phi) for k in range(1,H) if math.floor(k*phi*phi)<=H})
def solve(T,R,M,c=4):
    W=[x for x in T if M<x<=c*M]; E=list(R)+W; idx={v:i for i,v in enumerate(E)}; S=set(E); V={}
    def b(u,v):
        i,j=idx[u],idx[v]
        return V.setdefault((i,j),len(V)+1) if i<j else -V.setdefault((j,i),len(V)+1)
    cl=[[b(z,x)] for z in R for x in W]
    for z1,z2 in itertools.combinations(R,2): pass
    for a in E:
        for cc in E:
            if cc>a and (a+cc)%2==0:
                m=(a+cc)//2
                if m in S: cl.append([-b(a,m),-b(m,cc)]); cl.append([-b(cc,m),-b(m,a)])
    s=Cadical153(bootstrap_with=cl); n=len(E)
    # lazy transitivity (CEGAR)
    for it in range(400):
        if not s.solve(): s.delete(); return False
        mod=set(l for l in s.get_model() if l>0)
        def bef(u,v): return b(u,v) in mod if b(u,v)>0 else -b(u,v) not in mod
        order=sorted(E,key=lambda u:sum(1 for v in E if v!=u and bef(v,u)))
        added=0
        pos={u:k for k,u in enumerate(order)}
        # check tournament transitivity: find 3-cycles
        for i in range(n):
            u=E[i]
            for j in range(n):
                if i==j: continue
                v=E[j]
                if not bef(u,v): continue
                for k in range(n):
                    if k in (i,j): continue
                    w=E[k]
                    if bef(v,w) and bef(w,u):
                        s.add_clause([-b(u,v),-b(v,w),-b(w,u)]); added+=1
                        if added>4000: break
                if added>4000: break
            if added>4000: break
        if added==0: s.delete(); return True
    s.delete(); return None
H=2000
for which in 'AB':
    T=team(which,H); small=[x for x in T if x<=12]
    print(which,'first elems',T[:8],flush=True)
    trip=[r for r in itertools.combinations(small,3)][:3]
    for R in trip:
        P=[(r,math.floor(r/phi)) for r in R]; D=abs((P[1][0]-P[0][0])*(P[2][1]-P[0][1])-(P[2][0]-P[0][0])*(P[1][1]-P[0][1]))
        res=[]
        for M in (16,24,32,48,64):
            t=time.time(); r=solve(T,R,M); res.append((M,{True:'SAT',False:'UNSAT',None:'?'}[r],round(time.time()-t)))
        print(' R',R,'D',D,res,flush=True)
