"""Kasel's double-fan theory ThFG(q,p;M): window O=[1,N], N=2M+15, AP-free order of O,
fan units (2a+r) < a for r in {p,q}, 2a+r <= N.  SAT via lazy solver (anchors at offsets -p,-q)."""
import sys, time, itertools
from pysat.solvers import Cadical153
def sat_fan(N, q, p, max_iter=20000):
    n=N; V={}
    def var(i,j): return V.setdefault((i,j),len(V)+1)
    def lt(a,b):  # values 1..N
        i,j=a-1,b-1
        return var(i,j) if i<j else -var(j,i)
    cl=[]
    for r in (p,q):
        for a in range(1,N+1):
            y=2*a+r
            if y<=N: cl.append([lt(y,a)])
    for a in range(1,N+1):
        for c in range(a+2,N+1,2):
            b=(a+c)//2; cl.append([-lt(a,b),-lt(b,c)]); cl.append([-lt(c,b),-lt(b,a)])
    for i in range(n):
        for j in range(i+1,n): var(i,j)
    s=Cadical153(bootstrap_with=cl)
    for it in range(max_iter):
        if not s.solve(): return False
        m=set(l for l in s.get_model() if l>0)
        out=[0]*n
        for (i,j),v in V.items():
            if v in m: out[i]+=1
            else: out[j]+=1
        order=sorted(range(n),key=lambda i:-out[i]); added=0
        def bef(i,j): return (V[(i,j)] in m) if i<j else not (V[(j,i)] in m)
        for x in range(n):
            for y in range(x+1,n):
                i,j=order[x],order[y]
                if bef(j,i):
                    for k in range(n):
                        if k not in (i,j) and bef(i,k) and bef(k,j):
                            a,b,c=i+1,j+1,k+1
                            s.add_clause([-lt(a,c),-lt(c,b),lt(a,b)]); s.add_clause([-lt(b,a),-lt(a,c),lt(b,c)]); s.add_clause([-lt(c,b),-lt(b,a),lt(c,a)])
                            added+=1; break
                if added>3*n: break
            if added>3*n: break
        if added==0: return True
if __name__=='__main__':
    M=int(sys.argv[1]); N=2*M+15; A=M+15
    t0=time.time(); alive=[]; tot=0
    for q in range(0,A+1):
        for p in range(q+1,A+1):
            tot+=1
            if sat_fan(N,q,p): alive.append((q,p))
    odd=[x for x in alive if (x[1]-x[0])%2]
    print(f'M={M} N={N}: pairs {tot}, SAT-alive {len(alive)}, odd-gap alive {len(odd)}, gaps of alive mod 8: {sorted(set((p-q)%8 for q,p in alive))}  ({time.time()-t0:.0f}s)')
    print('sample alive:',alive[:12])
