"""r20_wh_geom.py -- Round 20 review of room 4's R47 'W-H => rot8b invalid' (room4-cex d52282d, Addendum 6 §3.4):
geometry and bookkeeping only (no SAT).  Uses room 2's own rot8b (r20_rot8b.py, value-identical to room 4's).
 (1) axes (a)-(d) (r18_scope.axes) on [1, 2^HA];
 (2) Cor. 3 exposure: per block t and team X, the fewest exceptions with which X owns a class section r mod q of O_t,
     q <= 64 (room 3 e53 convention), for rot8b and for room 4's rot8irr (the t = 14 defect);
 (3) per majority block h and class r mod 4: the chart section x = (v - r)/4, normalised as W-H's window (N, 2N] with
     N = (smallest chart value) - 1, its holes = maximal runs of chart values NOT in the majority (single values
     included), each written as the minimal W-H a-interval [N 2^alpha, N 2^{alpha+w}); W-H(8,20,0.03,0.13,0.36)
     applicability = <= 2 holes, w <= 0.13, gap >= 0.36, alpha_1 >= 0.03, alpha_k + w_k <= 0.97, window reaches 2N;
     compared with room 4's 'clear by delta = 1/32' (cell arcs only);
 (4) anchor pairs p, p+4 in X, p = r (mod 4), z = (p - r)/4 in [8, 20], for both teams and all four classes;
 (5) the counting claim in the continuous model, swept over cell phases (exact rational endpoints).
usage: python3 r20_wh_geom.py ROOM4_CODE_DIR HA HC   (axes/Cor3 up to 2^HA, chart geometry for h = 9..HC)"""
import sys, os, math, json
import numpy as np
from fractions import Fraction as F
R4, HA, HC = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, R4)
import r20_rot8b
import r4_alt
OUT = os.path.join(HERE, '..', 'data', 'r20_wh_geom.json')
res = {}
Hmax = max(HA, HC + 1) + 1
col = r20_rot8b.rot8b(Hmax)

# (1) axes
sys.argv = [sys.argv[0], R4, str(HA)]
import r18_scope as S
fails, wb = S.axes({v: col[v] for v in range(1, 2 ** HA + 1)})
res['axes'] = dict(H=HA, fails=fails, b_worst_slack=wb)


# (2) Cor. 3 exposure
def cor3(colour, H):
    rows = []
    for t in range(9, H):
        lo, hi = 2 ** t + 1, 2 ** (t + 1); v = np.arange(lo, hi + 1)
        isA = np.array([colour[x] == 'A' for x in range(lo, hi + 1)], dtype=np.int64)
        best = (10 ** 9, None)
        for q in range(1, 65):
            cnt = np.bincount(v % q, minlength=q); a = np.bincount(v % q, weights=isA, minlength=q).astype(np.int64)
            for r in range(q):
                for X, ex in (('A', cnt[r] - a[r]), ('B', a[r])):
                    if ex < best[0]: best = (int(ex), (q, r, X, int(cnt[r])))
        rows.append(dict(t=t, min_exceptions=best[0], where=best[1]))
    return rows


res['cor3_rot8b'] = cor3(col, HA)
res['cor3_rot8irr'] = cor3(r4_alt.make('rot8irr', HA + 1), HA)


# (3) chart sections in W-H normal form
def chart_holes(h, r, X):
    sec = [v for v in range(2 ** h + 1, 2 ** (h + 1) + 1) if v % 4 == r]
    xs = [(v - r) // 4 for v in sec]; N = xs[0] - 1
    miss = [(v - r) // 4 for v in sec if col[v] != X]
    runs = []
    for x in miss:
        if runs and x == runs[-1][1] + 1: runs[-1][1] = x
        else: runs.append([x, x])
    holes = [(math.log2(a / N), math.log2((b + 1) / N) - math.log2(a / N)) for a, b in runs]
    return N, xs[-1], holes, runs


def wh_ok(N, top, holes, d=0.03, w=0.13, g=0.36):
    why = []
    if top < 2 * N: why.append('window short of 2N')
    if len(holes) > 2: why.append(f'{len(holes)} holes')
    for i, (a, ww) in enumerate(holes):
        if ww > w: why.append(f'width {ww:.4f}')
        if i and a - (holes[i - 1][0] + holes[i - 1][1]) < g: why.append(f'gap {a - holes[i-1][0] - holes[i-1][1]:.4f}')
    if holes and holes[0][0] < d: why.append(f'bottom clearance {holes[0][0]:.4f}')
    if holes and holes[-1][0] + holes[-1][1] > 1 - d: why.append(f'top clearance {1 - holes[-1][0] - holes[-1][1]:.4f}')
    return not why, why


def room4_clear(h, r, X, delta=1 / 32):      # room 4's criterion (r6_clear): cell arcs wider than 0.01 only
    sec = [v for v in range(2 ** h + 1, 2 ** (h + 1) + 1) if v % 4 == r]
    miss = [v for v in sec if col[v] != X]; out = []
    for v in miss:
        a, b = math.log2(v) - h, math.log2(v + 4) - h
        if out and a - out[-1][1] < 1e-9 + (math.log2(v) - math.log2(v - 4)) * 1.01: out[-1][1] = b
        else: out.append([a, b])
    big = [(a, b) for a, b in out if b - a > 0.01]
    return not any(a < delta or b > 1 - delta for a, b in big), any(a < delta for a, b in out if b - a <= 0.01)


chart = []
for h in range(9, HC + 1):
    X = 'A' if h % 2 == 0 else 'B'
    for r in range(4):
        N, top, holes, runs = chart_holes(h, r, X); ok, why = wh_ok(N, top, holes); c4, tiny = room4_clear(h, r, X)
        chart.append(dict(h=h, X=X, r=r, N=N, top=top, holes=[(round(a, 5), round(w, 5)) for a, w in holes],
                          WH_applicable=ok, why_not=why, room4_clear=c4, room4_tiny_bottom=tiny))
res['chart'] = chart
summ = {}
for h in range(9, HC + 1):
    rows = [c for c in chart if c['h'] == h]
    summ[h] = dict(WH=[c['r'] for c in rows if c['WH_applicable']], room4=[c['r'] for c in rows if c['room4_clear']],
                   disagree=[c['r'] for c in rows if c['WH_applicable'] != c['room4_clear']])
res['chart_summary'] = summ
appl = [c for c in chart if c['WH_applicable']]
res['chart_extremes'] = dict(
    min_bottom=min(c['holes'][0][0] for c in appl), max_top_end=max(c['holes'][-1][0] + c['holes'][-1][1] for c in appl),
    max_width=max(w for c in appl for _, w in c['holes']),
    min_gap=min(c['holes'][1][0] - c['holes'][0][0] - c['holes'][0][1] for c in appl if len(c['holes']) == 2),
    min_count=min(len(v['WH']) for v in summ.values()))

# (4) anchors
anch = {}
for X in 'AB':
    for r in range(4):
        anch[f'{X}_r{r}'] = [z for z in range(8, 21) if col[4 * z + r] == X and col[4 * z + r + 4] == X]
res['anchors_z_8_20'] = anch


# (5) continuous counting model: block [0,1), cells of length 1/8 starting at -l0 (l0 in [0,1/8)), K = 9 cells
def continuous(l0, delta=F(1, 32)):
    cells = [(max(F(0), -l0 + F(j, 8)), min(F(1), -l0 + F(j + 1, 8))) for j in range(9)]
    cls = {}
    for j, (a, b) in enumerate(cells):
        if b > a: cls.setdefault((-j) % 4, []).append((a, b))
    clear = []
    for c, arcs in cls.items():
        if not any(a < delta or b > 1 - delta for a, b in arcs): clear.append((c, arcs))
    return clear


worst = None; bad = []
grid = [F(k, 4096) for k in range(512)]                       # l0 in [0, 1/8), step 1/4096, plus the critical points
grid += [F(1, 32), F(1, 32) - F(1, 10 ** 6), F(3, 32), F(3, 32) + F(1, 10 ** 6), F(1, 8) - F(1, 10 ** 6)]
for l0 in grid:
    cl = continuous(l0)
    if len(cl) < 2: bad.append(str(l0))
    for c, arcs in cl:
        m = min(arcs[0][0], 1 - arcs[-1][1]); gaps = [arcs[i][0] - arcs[i - 1][1] for i in range(1, len(arcs))]
        key = (float(m), len(arcs), float(max(b - a for a, b in arcs)), float(min(gaps) if gaps else 1))
        if worst is None or key[0] < worst[0]: worst = key
res['continuous'] = dict(phases_tested=len(grid), phases_with_fewer_than_2_clear=bad,
                         worst_clear_class=dict(clearance=worst[0], arcs=worst[1], width=worst[2], gap=worst[3]))
json.dump(res, open(OUT, 'w'), indent=0, default=str)
print(json.dumps(dict(axes=res['axes'], anchors=anch, chart_extremes=res['chart_extremes'], continuous=res['continuous'],
                      cor3_rot8b=[(r['t'], r['min_exceptions']) for r in res['cor3_rot8b']],
                      cor3_rot8irr=[(r['t'], r['min_exceptions'], r['where']) for r in res['cor3_rot8irr']],
                      chart_summary=summ), default=str))
