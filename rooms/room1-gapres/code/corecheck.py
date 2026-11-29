"""Deletion-minimal element supports for C3 on (M,2M]: smallest V ⊆ (M,2M] (containing
the six unit endpoints) such that AP-freeness on V (APs with all three terms in V) plus the
three C3 units is UNSAT."""
from pysat.solvers import Cadical153
import sys, random
def unsat(V, units):
    V=sorted(V); m=len(V); idx={v:i for i,v in enumerate(V)}; Vs=set(V)
    var={}
    def P(i,j):
        if i<j:
            if (i,j) not in var: var[(i,j)]=len(var)+1
            return var[(i,j)]
        return -P(j,i)
    s=Cadical153()
    for i in range(m):
        for j in range(m):
            if i==j: continue
            for l in range(m):
                if l in (i,j): continue
                s.add_clause([-P(i,j),-P(j,l),P(i,l)])
    for i in range(m):
        for l in range(i+1,m):
            if (V[i]+V[l])%2==0 and (V[i]+V[l])//2 in Vs:
                j=idx[(V[i]+V[l])//2]
                s.add_clause([-P(i,j),-P(j,l)]); s.add_clause([-P(l,j),-P(j,i)])
    for (t,b) in units: s.add_clause([P(idx[t],idx[b])])
    r= not s.solve(); s.delete(); return r
def minimal_support(M, order='random', seed=0):
    b=lambda j:M+j; t=lambda i:2*M-i
    units=[(t(5),b(5)),(t(3),b(6)),(t(10),b(3))]
    keep={x for u in units for x in u}
    V=set(range(M+1,2*M+1)); assert unsat(V,units)
    cand=[v for v in sorted(V) if v not in keep]
    random.Random(seed).shuffle(cand)
    for v in cand:
        if unsat(V-{v},units): V.remove(v)
    return sorted(V)
if __name__=='__main__':
    M=int(sys.argv[1]); seed=int(sys.argv[2]) if len(sys.argv)>2 else 0
    V=minimal_support(M,seed=seed)
    print('M',M,'seed',seed,'|V|',len(V),'fraction',round(len(V)/M,3))
    print('offsets', [v-M for v in V])
    for q in (2,4,8):
        from collections import Counter
        print(' mod',q, dict(sorted(Counter((v-M)%q for v in V).items())))
