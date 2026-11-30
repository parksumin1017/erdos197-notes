import os
import sys, json, time, signal
import fanprove3
part=int(sys.argv[1])
sys.argv=['x','0.005','fanstate']
g={}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fancover.py')).read().split("tot_unc = 0")[0], g)
cov=g['covered']; cb=g['cells_by_res']; RES=g['RES_ALL']
res=sorted({r for p in ((0.4325,0.0025),(0.4375,0.0025)) for r in RES if not cov(p,cb.get(r,[]))})
class TO(Exception): pass
def h(s,f): raise TO()
signal.signal(signal.SIGALRM,h)
cell=[[0.430,0.442,0.0,0.004,True],[0.427,0.445,0.0035,0.0065,False]][part]
proved=[]; t0=time.time()
for r in res:
    try:
        signal.alarm(90); ok=fanprove3.run(*r,*cell[:4],freeg=cell[4],scale=200)
        if ok[0]: proved.append(r)
    except TO: pass
    finally: signal.alarm(0)
json.dump([cell,proved,'?'],open(f'bandfill3_{part}.json','w'))
print(cell,f'{len(proved)}/{len(res)} ({time.time()-t0:.0f}s)')
