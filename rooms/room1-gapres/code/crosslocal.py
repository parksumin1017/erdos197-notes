"""Local cross-interval gap lemma test. Generic positions a=10^6, b=2*10^6, c=3*10^6 (a+c=2b), blocks of radius r.
Plain AP-free orders (no anchors). Question: is there an order with b<b-1? no: b early (b<b+1, b<b-1),
c late (c+1<c, c-1<c), and c<b ?"""
import itertools, sys
from pysat.solvers import Cadical153
def test(ra, rb, rc, extra=()):
    a,b,c=10**6,2*10**6,3*10**6
    P=sorted(set([a+i for i in range(-ra,ra+1)]+[b+j for j in range(-rb,rb+1)]+[c+k for k in range(-rc,rc+1)]))
    n=len(P); idx={x:i for i,x in enumerate(P)}; V={}
    def lt(x,y):
        i,j=idx[x],idx[y]
        return V.setdefault((i,j),len(V)+1) if i<j else -V.setdefault((j,i),len(V)+1)
    cl=[]
    for x,y,z in itertools.permutations(P,3):
        if x<z: cl.append([-lt(x,y),-lt(y,z),lt(x,z)]); cl.append([lt(x,y),lt(y,z),-lt(x,z)])
    S=set(P)
    for x,z in itertools.combinations(P,2):
        if (x+z)%2==0 and (x+z)//2 in S and (x+z)//2 not in (x,z):
            y=(x+z)//2; cl.append([-lt(x,y),-lt(y,z)]); cl.append([-lt(z,y),-lt(y,x)])
    s=Cadical153(bootstrap_with=cl)
    assum=[lt(b,b+1),lt(b,b-1),lt(c+1,c),lt(c-1,c),lt(c,b)]+[f(lt,a,b,c) for f in extra]
    return s.solve(assumptions=assum), n
if __name__=="__main__":
 for r in [int(x) for x in sys.argv[1].split(",")]:
  sat,n=test(r,r,r)
  print(f'radius {r}: |L|={n}:', 'SAT (lemma fails locally)' if sat else 'UNSAT (local lemma holds)',flush=True)
