import sys, json, gzip, random, time, os, signal
import certgen
from certcheck import check
class TO(Exception): pass
def h(s,f): raise TO()
signal.signal(signal.SIGALRM, h)
part=int(sys.argv[1]); jobs=[]
RES=[(rM,rq,rg) for rM in range(8) for rq in range(8) for rg in (1,3,5,7)]
for cell,free,even in (((0.27,0.35,0.01,0.10),False,False),((0.27,0.35,0.0,0.011),True,False),((0.27,0.35,0.01,0.10),False,True)):
    for r in RES: jobs.append((r,cell,free,even,100))
rng=random.Random(42); pool=[]
for prefix,even in (('fanstate',False),('fanstate_even',True)):
    for k in (0,1):
        st=json.load(open(f'{prefix}.{k}'))
        for cell,proved,S in st['done']:
            for r in proved: pool.append((tuple(r),tuple(cell[:4]),cell[4],even,1000 if cell[0]<0.05 else 200))
jobs+=rng.sample(pool,200)
jobs=jobs[part::2]
ok=fail=notp=0; t0=time.time(); log=open(f'certbatch{part}.log','w')
for i,(r,cell,free,even,scale) in enumerate(jobs):
    try:
        signal.alarm(60)
        cert=certgen.make_cert(*r,*cell,freeg=free,evenN=even,scale=scale)
        if cert is None: notp+=1; log.write(f'NOTPROVED {r} {cell} {free} {even}\n'); continue
        res,errs,S=check(cert)
        if res: ok+=1
        else: fail+=1; log.write(f'FAIL {r} {cell} {free} {even} {errs}\n')
    except TO:
        notp+=1; log.write(f'TIMEOUT {r} {cell}\n')
    finally:
        signal.alarm(0)
    if i%50==0: log.write(f'progress {i}/{len(jobs)} ok={ok} fail={fail} notproved/timeout={notp} {time.time()-t0:.0f}s\n'); log.flush()
log.write(f'DONE {len(jobs)} ok={ok} fail={fail} notproved/timeout={notp} {time.time()-t0:.0f}s\n'); log.close()
