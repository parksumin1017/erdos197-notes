"""Generic hole filler: for the given state prefix (odd 'fanstate' / even 'fanstate_even') and a box in (x,y),
find grid points not fully covered, build narrow cells around them (free cells for y<0.011), run the failing
residues with a 90 s per-run limit, and append results to <prefix>.0 done list. Worker index k of K."""
import os
import sys, json, time, signal
import fanprove3, ladder3
fanprove3.SEEDCFG.update({'al':8,'be':[-1,-0.5,0,0.5,1],'ga':[-1,-0.5,0,0.5,1,1.5,2]})
prefix, k, K = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); box = json.loads(sys.argv[4])
even = 'even' in prefix
sys.argv = ['x', '0.005', prefix]
g = {}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fancover.py')).read().split("tot_unc = 0")[0], g)
cov = g['covered']; cb = g['cells_by_res']; RES = g['RES_ALL']
x0, x1, y0, y1 = box; h = 0.005
holes = []
x = x0 + h / 2
while x < x1:
    y = y0 + h / 2
    while y < y1:
        rs = [r for r in RES if not cov((x, y), cb.get(r, []))]
        if rs: holes.append(((x, y), rs))
        y += h
    x += h
jobs = []
for (x, y), rs in holes:
    if y < 0.011: cells = [[x - 0.006, x + 0.006, 0.0, 0.004, True], [x - 0.006, x + 0.006, 0.0035, 0.0115, False]]
    else: cells = [[x - 0.006, x + 0.006, y - 0.006, y + 0.006, False]]
    for c in cells: jobs.append((c, rs))
jobs = jobs[k::K]
class TO(Exception): pass
def hh(s, f): raise TO()
signal.signal(signal.SIGALRM, hh)
out = open(f'holefill_{prefix}_{k}.jsonl', 'a')
for cell, rs in jobs:
    t0 = time.time(); proved = []
    for r in rs:
        for smart in (True, False):
            ladder3.SMART['on'] = smart
            try:
                signal.alarm(60); ok = fanprove3.run(*r, *cell[:4], freeg=cell[4], evenN=even, scale=200)
                if ok[0]: proved.append(list(r)); break
            except TO: pass
            finally: signal.alarm(0)
    out.write(json.dumps([[round(v, 4) if isinstance(v, float) else v for v in cell], proved, '?']) + '\n'); out.flush()
    print(cell, f'{len(proved)}/{len(rs)} ({time.time()-t0:.0f}s)', flush=True)
