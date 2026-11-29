"""Chart form of Lopez et al. Theorem I: anchors a, a+q; window {a+q*i : M <= i <= 2M+6};
relations: for j=0..3 and e in {0,1}: z = 2(a+q(M+j)) - (a+q e) = a+q(2M+2j-e) precedes b=a+q(M+j).
Expect UNSAT for every M >= 8."""
from pysat.solvers import Cadical153
def run(a,q,M):
    E=[a+q*i for i in range(M,2*M+7)]; m=len(E); idx={e:k for k,e in enumerate(E)}; Es=set(E)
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
            if (E[i]+E[l])%2==0 and (E[i]+E[l])//2 in Es:
                j=idx[(E[i]+E[l])//2]; s.add_clause([-P(i,j),-P(j,l)]); s.add_clause([-P(l,j),-P(j,i)])
    for j in range(4):
        for e in (0,1):
            b=a+q*(M+j); anchor=a+q*e; z=2*b-anchor
            assert z in Es and anchor < b < z
            s.add_clause([P(idx[z],idx[b])])
    return s.solve()
res=[]
for (a,q,M) in [(0,1,8),(5,1,9),(10,1,13),(3,2,8),(7,3,11),(1,4,10),(100,5,17),(2,7,12),(0,1,20),(9,8,16)]:
    res.append((a,q,M,'SAT!!' if run(a,q,M) else 'UNSAT'))
for r in res: print(r)
