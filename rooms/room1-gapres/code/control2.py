"""Denser permutable control: S = U_k [B^k, r B^k], r=1.5, B=3.05 (all 3-APs inside one block since
B > 2r and (2-r)B > r). log-density = log r / log B ~ 0.364. forall-pair test should find free-looking pairs."""
import math, random, sys
from lazy import solve
r,B=1.5,3.05
def inS(n):
    k=math.floor(math.log(n,B)+1e-12)
    return any(kk>=0 and B**kk<=n<=r*B**kk for kk in (k-1,k,k+1))
# verify block-locality of APs on a range
S=[n for n in range(1,30000) if inS(n)]; Ss=set(S); blk=lambda n: math.floor(math.log(n,B)+1e-12)
bad=sum(1 for i,a in enumerate(S) for c in S[i+1:i+4000] if (a+c)%2==0 and (a+c)//2 in Ss and blk(a)!=blk(c))
print('cross-block APs (partial scan):',bad)
rng=random.Random(8); sat=0; un=0; ex=[]
for t in range(int(sys.argv[1])):
    while True:
        s=10**rng.uniform(-2,3); q=rng.randint(10**6,10**9); f=max(1,int(s*q))
        if inS(f) and inS(f+q): break
    res=None
    for X in (40,80,160,int(0.6*s)+40,int(1.2*s)+40,400):
        C=[i for i in range(2,X+1) if inS(f+q*i)]
        if len(C)>260: break
        rr,_=solve(C)
        if not rr: res=X; break
    if res: un+=1
    else: sat+=1; ex.append(round(s,3))
print('control2 pairs: free-looking (SAT up to cap)',sat,' unsat',un,' examples s:',ex[:10])
