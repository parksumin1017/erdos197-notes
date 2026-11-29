import random, math
from arcs import Tester
def inS(n, r=1.26, base=4):
    k=math.floor(math.log(n,base)+1e-12)
    for kk in (k-1,k,k+1):
        if kk>=0 and base**kk<=n<=r*base**kk: return True
    return False
# sanity: every 3-AP of S within [1,5000] lies in one block
S=[n for n in range(1,20000) if inS(n)]
blk=lambda n: math.floor(math.log(n,4)+1e-12)
Ss=set(S); bad=0
for i,a in enumerate(S):
    for c in S[i+1:]:
        if (a+c)%2==0 and (a+c)//2 in Ss and not (blk(a)==blk(c)): bad+=1
print('cross-block APs:',bad)
rng=random.Random(3)
for N in (32,48,64):
    T=Tester(N,4); h=0; tot=0
    for t in range(40):
        while True:
            q=rng.randint(1,10**6); a=rng.randint(1,10**7)
            if inS(a) and inS(a+q): break
        P=[i for i in T.U if inS(a+q*i)]
        tot+=1; h+=T.unsat(P)
    print('control N=%d unsat %d/%d'%(N,h,tot),flush=True)
