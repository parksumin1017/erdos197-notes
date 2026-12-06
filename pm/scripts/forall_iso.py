import itertools, sys, time
from pysat.solvers import Cadical153
def forall_iso(M,c,anch=(1,2)):
    W=list(range(M+1,int(c*M)+1)); E=list(anch)+W; idx={v:i for i,v in enumerate(E)}; S=set(E)
    nv=[0]; inv={}; ordv={}
    def new(): nv[0]+=1; return nv[0]
    for x in W: inv[x]=new()
    def IN(x): return None if x in anch else inv[x]
    def b(u,v):
        i,j=idx[u],idx[v]
        if i<j:
            if (i,j) not in ordv: ordv[(i,j)]=new()
            return ordv[(i,j)]
        if (j,i) not in ordv: ordv[(j,i)]=new()
        return -ordv[(j,i)]
    cl=[]
    def guard(*xs): return [-IN(x) for x in xs if IN(x) is not None]
    for x in W:
        for a in anch: cl.append(guard(x)+[b(a,x)])
    for x in W[:-1]: cl.append([inv[x],inv[x+1]])
    for u in E:
        for w in E:
            if w>u and (u+w)%2==0 and (u+w)//2 in S:
                m=(u+w)//2; g=guard(u,m,w)
                cl.append(g+[-b(u,m),-b(m,w)]); cl.append(g+[-b(w,m),-b(m,u)])
    for u,v,w in itertools.permutations(E,3):
        cl.append(guard(u,v,w)+[-b(u,v),-b(v,w),b(u,w)])
    s=Cadical153(bootstrap_with=cl); r=s.solve()
    pat=None
    if r:
        mod=set(l for l in s.get_model() if l>0); pat=[x for x in W if inv[x] not in mod]
    s.delete(); return r,pat
if __name__=='__main__':
    for c in (2.5,):
        for M in (8,12,16,20,24,28,32):
            t=time.time(); r,pat=forall_iso(M,c)
            print('c',c,'M',M,'exists isolated-hole pattern with valid order:',r, 'holes' if r else '', pat if r else '', round(time.time()-t,1),'s',flush=True)
