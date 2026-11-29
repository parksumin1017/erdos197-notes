import json, signal, time, sys
import certgen
from certcheck import check
from fractions import Fraction as Fr
class TO(Exception): pass
def h(s,f): raise TO()
signal.signal(signal.SIGALRM,h)
part=int(sys.argv[1])
c,p,S=json.load(open('bandfill3_0.json'))
ok=fail=to=0; Smax=Fr(0); t0=time.time()
for r in p[part::2]:
    try:
        signal.alarm(150); cert=certgen.make_cert(*r,*c[:4],freeg=c[4],scale=200)
        if cert is None: to+=1; continue
        res,errs,Sc=check(cert)
        if res: ok+=1; Smax=max(Smax,Sc)
        else: fail+=1; print('FAIL',r,errs)
    except TO: to+=1
    finally: signal.alarm(0)
print(f'corner cell {c}: verified {ok}, rejected {fail}, timeout {to}, max checker S={Smax} ({time.time()-t0:.0f}s)')
