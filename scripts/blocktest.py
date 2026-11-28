"""Single-block necessary test for a team T (finite fixed attackers L = T ∩ [1,X]):
order V = T ∩ (M,2M] AP-freely (APs inside V) with units z ≺ b whenever a∈L, b∈V, z=2b-a∈V, a<b<z."""
from pysat.solvers import Cadical153
def feasible(V, L):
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
    nu=0
    for a in L:
        for b in V:
            z=2*b-a
            if b>a and z in Vs and z!=b:
                s.add_clause([P(idx[z],idx[b])]); nu+=1
    r=s.solve(); s.delete(); return r, nu
