"""Round 4 sec.2.1: even-family STALL residues at SCALE = 1000 (grid 0.0005): free-g cells straddling x = 1/2.
Output stall1000.jsonl: {'cell','scale':1000,'proved','failed'}."""
import json, signal, sys
import fanprove3, ladder3
RES = [(0,1,1),(0,3,1),(0,5,1),(1,3,1),(1,5,1),(1,7,1),(2,5,1),(2,7,1),(3,1,1),(3,7,1),(4,1,1),(4,3,1),(5,1,1),(5,3,1),(5,5,1),(6,3,1),(6,5,1),(6,7,1),(7,1,1),(7,5,1),(7,7,1)]
CELLS = [[0.495, 0.5005, 0.0, 0.0125, True], [0.498, 0.5005, 0.0, 0.0125, True], [0.4995, 0.5005, 0.0, 0.0125, True]]
class TO(Exception): pass
def hh(s, f): raise TO()
signal.signal(signal.SIGALRM, hh)
out = open('stall1000.jsonl', 'a'); todo = list(RES)
for c in CELLS:
    pr, fl = [], []
    for r in todo:
        ok = False
        for smart in (True, False):
            ladder3.SMART['on'] = smart
            try:
                signal.alarm(150); ok = fanprove3.run(*r, *c[:4], freeg=True, evenN=True, scale=1000)[0]
            except TO: pass
            finally: signal.alarm(0)
            if ok: break
        (pr if ok else fl).append(list(r))
    out.write(json.dumps({'cell': c, 'scale': 1000, 'proved': pr, 'failed': fl}) + '\n'); out.flush()
    print(c, len(pr), 'proved', len(fl), 'failed', flush=True)
    todo = [tuple(r) for r in fl]
    if not todo: break
