import sys, json
from anch import run
M=int(sys.argv[1]); PB=[int(x) for x in sys.argv[2].split(',')]
out=open('../data/anch_price.jsonl','a')
# doubling then bisection on vB, A free, B majority
lo, hi, v = 0, None, 1   # lo = known UNSAT
while hi is None:
    r=run(M, [], PB, (3,6,12), None, v, majB=True); out.write(json.dumps(r)+'\n'); out.flush()
    if r['verdict']=='SAT': hi=v
    else: lo=v; v*=2
while hi-lo>1:
    v=(lo+hi)//2
    r=run(M, [], PB, (3,6,12), None, v, majB=True); out.write(json.dumps(r)+'\n'); out.flush()
    if r['verdict']=='SAT': hi=v
    else: lo=v
print('PRICE', M, PB, 'v*_B =', hi, flush=True)
