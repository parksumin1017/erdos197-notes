"""Sanity check of the affine sub-block reduction, in ORIGINAL coordinates.
Elements E = {c + 2^k v : v in (M', 2M']}, attackers alpha=c+15*2^k, beta=c+16*2^k.
Constraints: no monotone 3-AP among E (any AP inside E), and the three C3 units in original values:
   t5<b5, t3<b6, t10<b3  where b_j = c+2^k(M'+j), t_i = c+2^k(2M'-i).
Also confirm each unit is derived from an attacker: 2b - t in {alpha, beta}."""
from pysat.solvers import Cadical153
import itertools, sys
def run(c,k,Mp, units_only_c3=True):
    E=[c+2**k*v for v in range(Mp+1,2*Mp+1)]; m=len(E); idx={e:i for i,e in enumerate(E)}
    al, be = c+15*2**k, c+16*2**k
    b=lambda j: c+2**k*(Mp+j); t=lambda i: c+2**k*(2*Mp-i)
    units=[(t(5),b(5)),(t(3),b(6)),(t(10),b(3))]
    for (tt,bb) in units: assert 2*bb-tt in (al,be), (tt,bb)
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
    Es=set(E)
    for i in range(m):
        for l in range(i+1,m):
            if (E[i]+E[l])%2==0 and (E[i]+E[l])//2 in Es:
                j=idx[(E[i]+E[l])//2]
                s.add_clause([-P(i,j),-P(j,l)]); s.add_clause([-P(l,j),-P(j,i)])
    for (tt,bb) in units: s.add_clause([P(idx[tt],idx[bb])])
    return s.solve(), al, be, E[0], E[-1]
for (c,k,Mp) in [(33,1,48),(1+4*16,2,24),(5+8*16,3,16),(17,0,40),(18,0,32)]:
    ok,al,be,lo,hi=run(c,k,Mp)
    print(f"c={c} k={k} M'={Mp}: elements {lo}..{hi} step {2**k}, attackers {al},{be}: {'SAT (!!)' if ok else 'UNSAT'}")
