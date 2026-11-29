import sys, json, time, signal, fanprove3
from fanadapt import RES_ALL
part=int(sys.argv[1]); cell=json.loads(sys.argv[2]); lim=int(sys.argv[3]); res=json.loads(sys.argv[4]) if len(sys.argv)>4 else RES_ALL
res=[tuple(r) for r in res][part::2]
class TO(Exception): pass
def h(s,f): raise TO()
signal.signal(signal.SIGALRM,h)
proved=[]; failed=[]; t0=time.time()
for r in res:
    try:
        signal.alarm(lim); ok=fanprove3.run(*r,*cell[:4],freeg=cell[4],evenN=True,scale=200)
        (proved if ok[0] else failed).append(list(r))
    except TO: failed.append(list(r))
    finally: signal.alarm(0)
open(f'holefill_fanstate_even_last{part}.jsonl','a').write(json.dumps([cell,proved,'?'])+'\n')
print(f'proved {len(proved)} failed {len(failed)} ({time.time()-t0:.0f}s) failed={failed}')
