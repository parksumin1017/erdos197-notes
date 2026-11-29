"""Adaptive certified-mode tiling of D* = {x >= 0, y >= 0, x + y < 0.54} minus COR, in the bounded mode
"all N >= N1" (u >= 25: N >= 400 for even N = 2M, N >= 415 for odd N = 2M + 15). One proof per (tile, residue)
covers every N >= N1 at once (no asymptotic threshold). Failed residues are retried on 4 subtiles (free tiles:
2 subtiles in x), recursively down to width 0.012. Every 40th success also gets a full certificate checked
by the independent checker (bounded semantics). Output: adapt_<prefix>_<k>.jsonl. Resumable per initial tile.
Usage: python3 adaptfill.py <prefix> k K"""
import sys, json, time, signal, hashlib, os
os.environ['RUPC'] = '1'
import boundedregion, fanprove3, ladder3, certgen
from certcheck import check
boundedregion.BOUND['u'] = (25, None)
prefix, k, K = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); even = 'even' in prefix
RES = [(rM, rq, rg) for rM in range(8) for rq in range(8) for rg in (1, 3, 5, 7)]
HALF = {'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, -0.5, 0, 0.5, 1, 1.5, 2]}
BASE = {'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, 0, 1, 2]}
CONFIGS = [(HALF, True), (HALF, False)]
CAP = 0.54
def wanted(c):   # tile meets D* minus COR
    a, b, lo, hi, fr = c
    if fr == 'q': a = 0.0
    if fr is True: lo = 0.0
    return a < CAP and lo < CAP - a and 7 * b + 10 * hi > 2.0
tiles = []
W, ST = 0.08, 0.07
x = 0.0
while x < CAP:
    y = 0.008
    while y < CAP - x:
        c = [round(x, 4), round(x + W, 4), round(y, 4), round(y + W, 4), False]
        if wanted(c): tiles.append(c)
        y += ST
    x += ST
y = 0.17
while y < CAP:
    tiles.append([0.0, 0.004, round(y, 4), round(y + W, 4), 'q']); y += ST
x = 0.26
while x < CAP:
    tiles.append([round(x, 4), round(x + 0.04, 4), 0.0, 0.012, True]); x += 0.035
def hard(c): return c[4] is False and c[0] < 0.2 and c[3] > 0.29
_t = []; PARENT = {}
for c in tiles:
    if hard(c) and c[1] - c[0] > 0.05:
        a, b, lo, hi, fr = c; xm = (a + b) / 2; ym = (lo + hi) / 2; m = 0.003
        for s in ([a, round(xm + m, 4), lo, round(ym + m, 4), False], [round(xm - m, 4), b, lo, round(ym + m, 4), False],
                  [a, round(xm + m, 4), round(ym - m, 4), hi, False], [round(xm - m, 4), b, round(ym - m, 4), hi, False]):
            if wanted(s): _t.append(s); PARENT[json.dumps(s)] = json.dumps(c)
    else: _t.append(c)
tiles = _t
ORIG_HARD = {}
tiles = tiles[k::K]
outp = f'adapt_{prefix}_{k}.jsonl'; done = set()
if os.path.exists(outp):
    for line in open(outp):
        d = json.loads(line)
        if d.get('tile_done'): done.add(json.dumps(d['tile_done']))
class TO(Exception): pass
def hh(s, f): raise TO()
signal.signal(signal.SIGALRM, hh)
out = open(outp, 'a'); cnt = [0]
def prove(c, r):
    a, b, lo, hi, fr = c
    for cfg, smart in CONFIGS:
        fanprove3.SEEDCFG.clear(); fanprove3.SEEDCFG.update(cfg); ladder3.SMART['on'] = smart
        try:
            signal.alarm(30)
            ok = fanprove3.run(*r, a, b, lo, hi, freeg=(fr is True), evenN=even, scale=200, freeq=(fr == 'q'))[0]
        except TO: ok = False
        finally: signal.alarm(0)
        if ok:
            cnt[0] += 1
            if cnt[0] % 40 == 0:
                try:
                    signal.alarm(300)
                    cert = certgen.make_cert(*r, a, b, lo, hi, freeg=(fr is True), evenN=even, scale=200, freeq=(fr == 'q'))
                    st = 'NOCERT' if cert is None else ('OK' if check(cert)[0] else 'REJECTED')
                except TO: st = 'CERT_TIMEOUT'
                finally: signal.alarm(0)
                out.write(json.dumps({'certsample': [c, list(r)], 'status': st}) + '\n'); out.flush()
            return True
    return False
def split(c):
    a, b, lo, hi, fr = c; m = 0.003
    if fr == 'q':
        ym = (lo + hi) / 2; return [[a, b, lo, round(ym + m, 4), 'q'], [a, b, round(ym - m, 4), hi, 'q']]
    xm = (a + b) / 2
    if fr is True: return [[a, round(xm + m, 4), lo, hi, True], [round(xm - m, 4), b, lo, hi, True]]
    ym = (lo + hi) / 2
    return [s for s in ([a, round(xm + m, 4), lo, round(ym + m, 4), False], [round(xm - m, 4), b, lo, round(ym + m, 4), False],
                        [a, round(xm + m, 4), round(ym - m, 4), hi, False], [round(xm - m, 4), b, round(ym - m, 4), hi, False]) if wanted(s)]
def size(c): return (c[3] - c[2]) if c[4] == 'q' else (c[1] - c[0])
def work(c, rs, depth=0):
    proved = []; failed = []
    for r in rs: (proved if prove(c, r) else failed).append(list(r))
    out.write(json.dumps({'cell': c, 'proved': proved}) + '\n'); out.flush()
    if failed:
        if size(c) < 0.03: out.write(json.dumps({'FAIL': c, 'res': failed}) + '\n'); out.flush(); return
        for s in split(c): work(s, [tuple(r) for r in failed], depth + 1)
print('initial tiles', len(tiles), 'done', len(done), flush=True)
for c in tiles:
    if json.dumps(c) in done: continue
    if PARENT.get(json.dumps(c)) in done: continue
    t0 = time.time(); work(c, RES)
    out.write(json.dumps({'tile_done': c}) + '\n'); out.flush()
    print(c, f'{time.time()-t0:.0f}s', flush=True)
print('DONE', flush=True)
