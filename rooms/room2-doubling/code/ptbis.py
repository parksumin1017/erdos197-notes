import sys, json
from ptower import solve
out=open('../data/ptower_bis.jsonl','a')
A,l,d=[int(x) for x in sys.argv[1].split(',')]
lo=int(sys.argv[2]); hi=int(sys.argv[3])   # lo: UNSAT known, hi: SAT known
while hi-lo>1:
    m=(lo+hi)//2
    r=solve(A,l,d,3,maxrem=m); out.write(json.dumps(r)+'\n'); out.flush()
    print(json.dumps(r),flush=True)
    if r['verdict']=='SAT': hi=m
    else: lo=m
print('THRESH',A,l,d,'max tolerated punctures =',lo,'of n =',r['n'],flush=True)
