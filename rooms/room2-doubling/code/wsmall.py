import sys, json
sys.path.insert(0,'/home/claude/gapafford/src/erdos197-notes/scripts')
from lazy import solve
from construct import build
N,K=32,14
Y,info=build(N,K,0.03,10,0.015,aperiodic=(10,14)); maxv=N*2**K
inT={'Y':Y,'X':~Y}
for T,pairs in (('Y',[(1,2),(5,6)]),('X',[(3,4),(7,8)])):
    S=inT[T]
    for (f,g) in pairs:
        assert S[f] and S[g]
        row=[]
        for Np in (96,192):
            P=[i for i in range(Np,4*Np+1) if f+i<=maxv and S[f+i]]
            sat,it=solve(P); row.append((Np,len(P),'SAT' if sat else 'UNSAT'))
        print(T,(f,g),row,flush=True)
