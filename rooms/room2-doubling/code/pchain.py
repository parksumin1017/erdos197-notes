import sys, json
from ptower import solve
iv=[(95,132),(216,292),(311,450)]
P=[x for a,b in iv for x in range(a,b+1)]
out=open('../data/pchain.jsonl','a')
for gap,mr in [(0,None),(3,None),(3,8),(3,24)]:
    r=solve(0,0,1,gap,maxrem=mr,P=P); r['set']='theta355_X450'
    r.pop('rem_per_level',None)
    print(json.dumps(r),flush=True); out.write(json.dumps(r)+'\n'); out.flush()
