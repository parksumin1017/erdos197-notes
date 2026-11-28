import sys, math
from fractions import Fraction as F
from arcs import Col, Tester
arcs=[float(x) for x in [F(2502,7603),F(949,3573),F(254,9897),F(3283,9867),F(428,3665),F(1763,7719),F(1735,9617),F(394,9865)]]
L=sum(arcs); K=int(sys.argv[3]); G=int(sys.argv[4]); c=float(sys.argv[2])
for N in [int(x) for x in sys.argv[1].split(',')]:
    T=Tester(N,c); row=''
    for g in range(G):
        rho=g/G; phi=(rho-math.log2(N)/L)%1.0
        col=Col(arcs,phi)
        S=[i for i in T.U if col(i)==K]
        row+= '#' if T.unsat(S) else '.'
    print(f'N={N:3d} class{K} rel |{row}| {row.count("#")}/{G}',flush=True)
