"""Tile a box with W x W cells (step W-0.005); for each tile containing uncovered grid points, run the union of
their uncovered residues with the smart prover (priority point selection + half-integer g seeds). Residues
failing on a tile are retried on its four half-size subtiles. Output: holefill_<prefix>_t<k>.jsonl (holemerge format)."""
import os
import sys, json, time, signal
import fanprove3, ladder3
fanprove3.SEEDCFG.update({'al':8,'be':[-1,-0.5,0,0.5,1],'ga':[-1,-0.5,0,0.5,1,1.5,2]})
ladder3.SMART['on'] = True
prefix, k, K = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); box = json.loads(sys.argv[4])
W = float(sys.argv[5]) if len(sys.argv) > 5 else 0.04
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
        rs = [r for r in RES if not cov((x, y), cb.get(r, []))] if (y < 0.47 - x and 7 * x + 10 * y > 2.0 and x > 0.001) else []
        if rs: holes.append(((x, y), set(rs)))
        y += h
    x += h
step = W - 0.005
tiles = []
x = x0
while x < x1:
    y = y0
    while y < y1:
        c = [round(x, 4), round(x + W, 4), round(y, 4), round(y + W, 4)]
        rs = set()
        for (px, py), r in holes:
            if c[0] < px < c[1] and c[2] < py < c[3]: rs |= r
        if rs: tiles.append((c, sorted(rs)))
        y += step
    x += step
print('holes', len(holes), 'tiles', len(tiles), 'runs', sum(len(r) for _, r in tiles), flush=True)
tiles = tiles[k::K]
class TO(Exception): pass
def hh(s, f): raise TO()
signal.signal(signal.SIGALRM, hh)
out = open(f'holefill_{prefix}_t{k}.jsonl', 'a')
def attempt(cell, r, lim=60):
    try:
        signal.alarm(lim); return fanprove3.run(*r, *cell, evenN=even, scale=200)[0]
    except TO: return False
    finally: signal.alarm(0)
for cell, rs in tiles:
    t0 = time.time(); proved = []; failed = []
    for r in rs:
        (proved if attempt(cell, r) else failed).append(list(r))
    out.write(json.dumps([cell + [False], proved, '?']) + '\n'); out.flush()
    if failed:
        xm, ym = (cell[0] + cell[1]) / 2, (cell[2] + cell[3]) / 2; d = 0.003
        for sc in ([cell[0], xm + d, cell[2], ym + d], [xm - d, cell[1], cell[2], ym + d],
                   [cell[0], xm + d, ym - d, cell[3]], [xm - d, cell[1], ym - d, cell[3]]):
            sc = [round(v, 4) for v in sc]
            pr = [r for r in failed if attempt(sc, tuple(r), 90)]
            out.write(json.dumps([sc + [False], pr, '?']) + '\n'); out.flush()
    print(cell, f'{len(proved)}/{len(rs)} fail {len(failed)} ({time.time()-t0:.0f}s)', flush=True)
