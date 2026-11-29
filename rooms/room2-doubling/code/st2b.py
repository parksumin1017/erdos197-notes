import sys, alt2
alt2.build.parity = True
from ledger2 import solve
N,Z,rho=32,12,0.25
O='../data/stage2.jsonl'
for pat in ['mMm','MmM']:
    km=[int(round(rho*N*2**i)) for i in range(3)]
    solve(N,[],[],pat,km,{},demand=True,nodd=True,out=O,tag='nodd',Zfree=Z)
    for T in 'YX':
        for b in (0,1):
            solve(N,[],[],pat,km,{(T,b):0},demand=True,out=O,tag='zero_%s%d'%(T,b),Zfree=Z)
