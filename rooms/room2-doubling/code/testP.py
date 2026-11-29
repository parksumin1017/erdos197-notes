import json
from pysat.solvers import Cadical153
from evade import build
from evadeP import add_gadget_bans
rows=[json.loads(l) for l in open('../data/evade.jsonl') if json.loads(l)['verdict']=='SAT']
for r in rows:
    if r['rho'] not in (0.28,0.25): continue
    N,K=r['N'],r['K']
    cls,col,_=build(N,K,r['rho'],r['d'],r['Z'],r['runcap'])
    top=[max(abs(l) for c in cls for l in c)]
    add_gadget_bans(cls,col,top,N,K,64,3)
    Y=set(r['Y'])
    assum=[col[v] if v in Y else -col[v] for v in col]
    s=Cadical153(bootstrap_with=cls); res=s.solve(assumptions=assum)
    print('witness rho',r['rho'],'runcap',r['runcap'],'-> with gadget bans (AMAX 64, octave>=3):','SAT' if res else 'UNSAT')
