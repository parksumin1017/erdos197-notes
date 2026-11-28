"""Check Lemma: if the homogeneous relation system of P has a strictly positive kernel vector,
then Sigma(P) is satisfiable (via v2-order). Also: unsat gadgets have no positive kernel vector,
and min(P) <= k*6^((k-1)/2)."""
import random, itertools
from scipy.optimize import linprog
import numpy as np
from fixgad import build
from pysat.solvers import Cadical153

def relations(P):
    S=set(P); R=[]
    for x in P:
        for e in (0,1):
            y=2*x-e
            if y in S and y!=x: R.append(('B',x,y,e))
    for a in P:
        for c in P:
            if c>a and (a+c)%2==0 and (a+c)//2 in S: R.append(('A',a,(a+c)//2,c))
    return R

def pos_kernel(P):
    R=relations(P); idx={x:i for i,x in enumerate(P)}; k=len(P)
    A=[]
    for r in R:
        row=[0]*k
        if r[0]=='B': row[idx[r[2]]]+=1; row[idx[r[1]]]-=2
        else: row[idx[r[1]]]+=1; row[idx[r[3]]]+=1; row[idx[r[2]]]-=2
        A.append(row)
    if not A: return True
    res=linprog(np.zeros(k),A_eq=np.array(A),b_eq=np.zeros(len(A)),bounds=[(1,None)]*k,method='highs')
    return res.status==0

def v2(n):
    c=0
    while n%2==0: n//=2; c+=1
    return c

def sat(P):
    cl,sel=build(P); s=Cadical153(bootstrap_with=cl)
    return s.solve(assumptions=[sel[x] for x in P])

if __name__=='__main__':
    rng=random.Random(5); bad=0; cnt={'pk_sat':0,'pk_unsat':0,'nopk_sat':0,'nopk_unsat':0}
    for t in range(3000):
        M=rng.choice([3,4,5,8,10,16]); k=rng.randint(4,13)
        P=sorted(rng.sample(range(M,4*M+10),min(k,3*M+10)))
        pk=pos_kernel(P); st=sat(P)
        cnt[('pk' if pk else 'nopk')+'_'+('sat' if st else 'unsat')]+=1
    print(cnt)
    gad=[[8,9,13,15,17,18,21,25,29],[16,17,21,26,32,34,42,51,63,68],[32,37,42,47,62,63,65,83,84,94,123,126,129],
         [48,50,52,62,68,74,76,84,99,100,124,136,148,198],[75,80,88,110,120,125,131,150,160,175,200,219,225,240,262]]
    for g in gad: print(len(g), 'sat' if sat(g) else 'unsat', 'posker' if pos_kernel(g) else 'no-posker', min(g)<=len(g)*6**((len(g)-1)/2))
