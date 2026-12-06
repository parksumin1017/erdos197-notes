"""Round 4 repair of the rounding seams (audit AUDIT_ROUND3_CROSS §3): re-tile the small-g band with
GRID-ALIGNED cells (all bounds multiples of 0.0025 = 1/(2*scale), scale 200) and overlaps >= 0.005, plus the
x ~ 0.01, y ~ 0.19 pocket. Failed residues are split at grid points with overlap >= 0.005.
Output: bandfix_<prefix>.jsonl lines {'cell', 'proved'} (scale 200) and {'FAIL', 'res'}. Usage: python3 bandfix.py <prefix>"""
import sys, os, json, signal, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fanprove3, ladder3
from effround import eff
prefix = sys.argv[1]; even = 'even' in prefix
fanprove3.SEEDCFG.update({'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, -0.5, 0, 0.5, 1, 1.5, 2]})
RES = [(rM, rq, rg) for rM in range(8) for rq in range(8) for rg in (1, 3, 5, 7)]
G = 0.0025
def grid(v): return round(round(v / G) * G, 4)
tiles = []
x0 = 0.265
while x0 < 0.47 - 1e-9:
    tiles.append([grid(x0), grid(x0 + 0.035), 0.0, 0.0175, True]); x0 += 0.03
tiles.append([0.47, 0.5025, 0.0, 0.0175, True])            # crosses x = 1/2 (eff(0.5025) = 0.5025)
tiles.append([0.0, 0.03, 0.17, 0.22, False])                 # pocket near (0.01, 0.19)
for t in tiles:                                              # self-check: bounds must be exactly on the grid
    for v in t[:4]: assert abs(eff(v, 200) - v) < 1e-12, ('off-grid bound', t)
outp = f'bandfix_{prefix}.jsonl'; done = set()
if os.path.exists(outp):
    for l in open(outp):
        d = json.loads(l)
        if 'tile_done' in d: done.add(json.dumps(d['tile_done']))
class TO(Exception): pass
def hh(s, f): raise TO()
signal.signal(signal.SIGALRM, hh)
out = open(outp, 'a')
def prove(c, r):
    a, b, lo, hi, fr = c
    for smart in (True, False):
        ladder3.SMART['on'] = smart
        try:
            signal.alarm(60)
            if fanprove3.run(*r, a, b, lo, hi, freeg=(fr is True), evenN=even, scale=200)[0]: return True
        except TO: pass
        finally: signal.alarm(0)
    return False
def split(c):
    a, b, lo, hi, fr = c
    if fr is True or (b - a) >= (hi - lo):
        m = grid((a + b) / 2); return [[a, grid(m + 0.005), lo, hi, fr], [grid(m - 0.005), b, lo, hi, fr]]
    m = grid((lo + hi) / 2); return [[a, b, lo, grid(m + 0.005), fr], [a, b, grid(m - 0.005), hi, fr]]
def work(c, rs):
    pr, fl = [], []
    for r in rs: (pr if prove(c, r) else fl).append(list(r))
    out.write(json.dumps({'cell': c, 'proved': pr}) + '\n'); out.flush()
    if fl and c[4] is True and c[3] > 0.0125:        # retry with free-g top 0.0125 (= eff(0.013)): still overlaps y >= 0.0100 rows
        work([c[0], c[1], c[2], 0.0125, True], [tuple(r) for r in fl]); return
    if fl:
        kids = [s for s in split(c) if s != c and s[1] - s[0] > 0]
        if (c[1] - c[0]) < 0.012 or len(kids) < 2:
            out.write(json.dumps({'FAIL': c, 'res': fl}) + '\n'); out.flush(); return
        for s in kids: work(s, [tuple(r) for r in fl])
for c in tiles:
    if json.dumps(c) in done: continue
    t0 = time.time(); work(c, RES)
    out.write(json.dumps({'tile_done': c}) + '\n'); out.flush()
    print(c, f'{time.time()-t0:.0f}s', flush=True)
print('DONE', flush=True)
