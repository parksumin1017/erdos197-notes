import random, sys
import ladder3
from ladder3 import Region, add, sub, smul
from fractions import Fraction as Fr
from fan import sat_fan
from pysat.solvers import Cadical153
import boundedregion, fanprove3
boundedregion.BOUND['u']=(int(__import__('sys').argv[1])//8, int(__import__('sys').argv[1])//8)
fanprove3.SEEDCFG.update({'al':8,'be':[-1,-0.5,0,0.5,1],'ga':[-1,-0.5,0,0.5,1,1.5,2]})
ladder3.SMART['on']=True

def genuine_order(N, q, p):
    # full encoding (small N) returning an order
    import itertools
    V={}
    def var(i,j): return V.setdefault((i,j),len(V)+1)
    def lt(a,b):
        i,j=a-1,b-1; return var(i,j) if i<j else -var(j,i)
    cl=[]
    for r in (p,q):
        for a in range(1,N+1):
            if 2*a+r<=N: cl.append([lt(2*a+r,a)])
    for a in range(1,N+1):
        for c in range(a+2,N+1,2):
            b=(a+c)//2; cl.append([-lt(a,b),-lt(b,c)]); cl.append([-lt(c,b),-lt(b,a)])
    for i,j,k in itertools.permutations(range(1,N+1),3):
        if i<k: cl.append([-lt(i,j),-lt(j,k),lt(i,k)]); cl.append([lt(i,j),lt(j,k),-lt(i,k)])
    s=Cadical153(bootstrap_with=cl)
    assert s.solve(); m=set(l for l in s.get_model() if l>0)
    return lambda a,b: (lt(a,b) in m) if lt(a,b)>0 else not (-lt(a,b) in m)

import sys
M,q,g=map(int,sys.argv[1:4]); FREE=sys.argv[4]=='free'; CELL=[float(t) for t in sys.argv[5].split(',')]; N=2*M+15; p=q+g
before=genuine_order(N,q,p)
u,rM=divmod(M,8); v,rq=divmod(q,8); w,rg=divmod(g,8)
# reproduce fanprove3.run's point set and region, but return clauses
ladder3.RET3['on']=True
orig=ladder3.prove3
captured={}
def cap(reg,W,anchors,pts,max_iter=20000):
    r=orig(reg,W,anchors,pts); captured['r']=r; captured['W']=W; return True,{},0,0
fanprove3.prove3=cap
fanprove3.run(rM,rq,rg,*CELL,freeg=FREE,scale=200)
cl,V,pts=captured['r']; Wlo,Whi=captured['W']
ev=lambda f: f[0]+f[1]*u+f[2]*v+f[3]*w
inv={vv:k for k,vv in V.items()}
vals=[ev(x) for x in pts]
ok_pts=[1<=x<=N for x in vals]; distinct=len(set(vals))==len(vals)
print('instance M,q,g =',(M,q,g),'alive:',sat_fan(N,q,p),'| named points',len(pts),'all in window:',all(ok_pts),'distinct:',distinct)
assign={}; zig_bad=0
for var_,key in inv.items():
    if key[0]=='o':
        i,j=key[1],key[2]
        if ok_pts[i] and ok_pts[j] and vals[i]!=vals[j]: assign[var_]=before(vals[i],vals[j])
    else:
        _,vv,rho=key; h=2**vv
        S=set(before(c,c+h)^((c%(2*h))>=h) for c in range(1,N-h+1) if c%h==rho)
        if len(S)!=1: zig_bad+=1
        assign[var_]=S.pop() if S else None
print('zigzag consistency failures in genuine order:',zig_bad)
viol=0; skipped=0; samples=[]
for c in cl:
    if any(abs(l) not in assign or assign[abs(l)] is None for l in c): skipped+=1; continue
    if not any(assign[abs(l)] if l>0 else not assign[abs(l)] for l in c):
        viol+=1
        if len(samples)<5: samples.append([(('+' if l>0 else '-'),inv[abs(l)],[vals[i] for i in inv[abs(l)][1:3]] if inv[abs(l)][0]=='o' else inv[abs(l)]) for l in c])
print(f'clauses {len(cl)}, evaluable {len(cl)-skipped}, VIOLATED {viol}')
for sm in samples: print('  ',sm)
