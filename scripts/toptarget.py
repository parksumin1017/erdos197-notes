import sys, math, time
from fractions import Fraction as F
from arcs import Col
from lazy import solve
arcs=[float(x) for x in [F(2502,7603),F(949,3573),F(254,9897),F(3283,9867),F(428,3665),F(1763,7719),F(1735,9617),F(394,9865)]]
L=sum(arcs); cum=[0]
for a in arcs: cum.append(cum[-1]+a/L)
K=int(sys.argv[1]); svals=[int(x) for x in sys.argv[2].split(',')]; tvals=[float(x) for x in sys.argv[3].split(',')]
q=10**9+7
bad=[]
import os
ARCS=[int(x) for x in os.environ.get('ARCS','0,2,4,6').split(',')]
for j in ARCS:
    top=cum[j+1]
    for s in svals:
        row=''
        for t in tvals:
            f=s*q
            psi=top-math.log2(1+t/s)/L
            phi=(psi-math.log2(f)/L)%1.0
            col=Col(arcs,phi)
            if col(f)!=K: row+='x'; continue
            if col(f+q)!=K: row+='-'; continue
            r=True
            for X in sorted(set([60,120,int(0.5*s)+40,int(1.0*s)+40,int(1.6*s)+40,int(2.2*s)+40])):
                if X>1000: break
                C=[i for i in range(2,X+1) if col(f+q*i)==K]
                if len(C)>420: break
                r,_=solve(C)
                if os.environ.get('V'): print('   s',s,'t',t,'X',X,'|C|',len(C),'SAT' if r else 'UNSAT',flush=True)
                if not r: break
            row+= 'S' if r else '#'
            if r: bad.append((j,s,t,len(C)))
        print(f'arc{j} top={top:.4f} s={s:4d} t:{tvals} -> {row}',flush=True)
print('SAT cases:',bad)
