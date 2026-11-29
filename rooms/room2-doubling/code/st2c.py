import alt2
alt2.build.parity = True
from ledger2 import solve
N,Z=32,12
O='../data/stage2.jsonl'
km=[8,16,32]
solve(N,[],[],'MMM',km,{},demand=True,nodd=False,out=O,tag='ctrl_demand',Zfree=Z)
solve(N,[],[],'MMM',km,{},demand=True,nodd=True,out=O,tag='ctrl_nodd',Zfree=Z)
solve(N,[],[],'MMM',km,{('X',0):0},demand=True,out=O,tag='ctrl_zero_X0',Zfree=Z)
solve(N,[],[],'MMM',km,{('Y',0):0},demand=True,out=O,tag='ctrl_zero_Y0',Zfree=Z)
