import itertools, time
from pysat.solvers import Cadical153
def forall_iso2(M,c,K):
    P=list(range(1,K+1)); W=list(range(M+1,int(c*M)+1)); E=P+W; idx={v:i for i,v in enumerate(E)}; S=set(E)
    nv=[0]; inv={}; ordv={}
    def new(): nv[0]+=1; return nv[0]
    for x in E: inv[x]=new()
    def b(u,v):
        i,j=idx[u],idx[v]
        if i<j:
            if (i,j) not in ordv: ordv[(i,j)]=new()
            return ordv[(i,j)]
        if (j,i) not in ordv: ordv[(j,i)]=new()
        return -ordv[(j,i)]
    g=lambda *xs: [-inv[x] for x in xs]
    cl=[]
    for rng in (P,W):
        for x in rng[:-1]: cl.append([inv[x],inv[x+1]])
    for p in P:
        for x in W: cl.append(g(p,x)+[b(p,x)])
    for u in E:
        for w in E:
            if w>u and (u+w)%2==0 and (u+w)//2 in S:
                m=(u+w)//2
                cl.append(g(u,m,w)+[-b(u,m),-b(m,w)]); cl.append(g(u,m,w)+[-b(w,m),-b(m,u)])
    for u,v,w in itertools.permutations(E,3):
        cl.append(g(u,v,w)+[-b(u,v),-b(v,w),b(u,w)])
    s=Cadical153(bootstrap_with=cl); r=s.solve(); pat=None
    if r:
        mod=set(l for l in s.get_model() if l>0); pat=([x for x in P if inv[x] not in mod],[x for x in W if inv[x] not in mod])
    s.delete(); return r,pat
for K in (12,16):
    for c in (2.5,3.0):
        for M in (16,24,32):
            if M<=K: continue
            t=time.time(); r,pat=forall_iso2(M,c,K)
            print('K',K,'c',c,'M',M,'SAT(pattern escapes)' if r else 'UNSAT for ALL isolated patterns', pat if r else '', round(time.time()-t,1),'s',flush=True)
