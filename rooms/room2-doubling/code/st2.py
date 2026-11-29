import sys, alt2
alt2.build.parity = True
from ledger2 import solve
N=int(sys.argv[1]); Z=int(sys.argv[2]); rho=float(sys.argv[3]); pats=sys.argv[4].split(',')
O='../data/stage2.jsonl'
for pat in pats:
    km=[int(round(rho*N*2**i)) for i in range(3)]
    solve(N,[],[],pat,km,{},demand=True,out=O,tag='demand_only',Zfree=Z)
    for name,cap in [('YY',{('X',0):0,('X',1):0,('Y',0):1,('Y',1):1}),
                     ('XX',{('Y',0):0,('Y',1):0,('X',0):1,('X',1):1}),
                     ('YX',{('Y',0):1,('X',0):0,('Y',1):0,('X',1):1}),
                     ('XY',{('Y',0):0,('X',0):1,('Y',1):1,('X',1):0})]:
        solve(N,[],[],pat,km,cap,demand=True,out=O,tag='rate1_'+name,Zfree=Z)
