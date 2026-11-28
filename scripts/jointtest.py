"""Joint single-window test: exists a 2-coloring of [1,X] ∪ (M,2M] such that BOTH teams' window
sets admit AP-free orders respecting units from their own attackers in [1,X]?"""
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
import sys
def joint(M, X, fixed_early=None, extra=None, timeout=None):
    W=list(range(M+1,2*M+1)); n=len(W); wi={v:i for i,v in enumerate(W)}
    top=[0]
    def new():
        top[0]+=1; return top[0]
    col={v:new() for v in list(range(1,X+1))+W}   # true = team A
    lit=lambda v,team: col[v] if team==0 else -col[v]
    P=[{},{}]
    def p(team,i,j):
        if i<j:
            if (i,j) not in P[team]: P[team][(i,j)]=new()
            return P[team][(i,j)]
        return -p(team,j,i)
    s=Cadical153()
    for team in (0,1):
        for i in range(n):
            for j in range(n):
                if i==j: continue
                for l in range(n):
                    if l in (i,j): continue
                    s.add_clause([-p(team,i,j),-p(team,j,l),p(team,i,l)])
        for i in range(n):
            for l in range(i+2,n,2):
                j=(i+l)//2
                g=[-lit(W[i],team),-lit(W[j],team),-lit(W[l],team)]
                s.add_clause(g+[-p(team,i,j),-p(team,j,l)]); s.add_clause(g+[-p(team,l,j),-p(team,j,i)])
        for a in range(1,X+1):
            for b in W:
                z=2*b-a
                if z in wi and z!=b:
                    s.add_clause([-lit(a,team),-lit(b,team),-lit(z,team),p(team,wi[z],wi[b])])
    if fixed_early:
        for v,c in fixed_early.items(): s.add_clause([col[v] if c else -col[v]])
    ok=s.solve()
    colA=None
    if ok:
        mdl=set(l for l in s.get_model() if l>0)
        colA=''.join('A' if col[v] in mdl else 'B' for v in W)
        early=''.join('A' if col[v] in mdl else 'B' for v in range(1,X+1))
        return True, early, colA
    return False, None, None
if __name__=='__main__':
    M=int(sys.argv[1]); X=int(sys.argv[2])
    ok,early,cw=joint(M,X)
    print('M',M,'X',X,'SAT' if ok else 'UNSAT'); 
    if ok: print(' early',early); print(' window',cw)
