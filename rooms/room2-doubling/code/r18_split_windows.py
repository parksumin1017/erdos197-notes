"""r18_split_windows.py -- independent re-decision of room 4's R40 windows (rot8irr) and ROT4 controls, and the R41 core.

* rot8irr is re-implemented here from its definition (8 log-cells per octave, grid offset theta_t = frac(t*golden),
  global cell counter J; minority starts at the first value of the block in class (-J0[t]) mod 4, steps +4 inside a
  cell and +3 when the +4 step would cross a cell boundary; owner alternates, A minority for odd t) and compared value by
  value with room 4's generator (read-only import).
* Windows exactly as room 4's r4_alt.py: Pi = X ∩ [1,64] placed first; 'sub{q}r{r}' = X ∩ (r mod q) ∩ O_h with
  q = 2^{h-8}; 'seam' = the <= 280 X-values (> 64) centred on 2^{h+1} within ±600.
* Decision by room 2's encoder (r18_decide.decide); SAT orders re-checked by check_order.
usage: python3 r18_split_windows.py ROOM4_CODE_DIR [part]   part in {gen, r40, rot4, core}"""
import sys, os, math, json, time
R4 = sys.argv[1]; part = sys.argv[2] if len(sys.argv) > 2 else 'all'
sys.path.insert(0, R4); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r18_decide import decide, check_order
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'r18_split_windows.jsonl')
ALPHA = (5 ** 0.5 - 1) / 2


def rot8irr_mine(H):
    col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}
    J0 = {}; acc = 0
    for t in range(3, H + 1):
        J0[t] = acc; th = (t * ALPHA) % 1.0
        acc += int(8 + 8 * th) - int(8 * th) + 1          # cells touched by block t (global counter)
    for t in range(3, H):
        lo, hi = 2 ** t + 1, 2 ** (t + 1); own = 'A' if t % 2 else 'B'; oth = 'B' if own == 'A' else 'A'
        th = (t * ALPHA) % 1.0
        cell = lambda v: int(8 * (math.log2(v) - t) + 8 * th)
        S = set(); x = next(v for v in range(lo, lo + 4) if v % 4 == (-J0[t]) % 4)
        while x <= hi:
            S.add(x); nx = x + 4
            if nx <= hi and cell(nx) != cell(x): nx = x + 3
            x = nx
        for v in range(lo, hi + 1): col[v] = own if v in S else oth
    return col


def windows(col, h, X):
    Pi = [v for v in range(1, 65) if col[v] == X]
    Xh = [v for v in range(2 ** h + 1, 2 ** (h + 1) + 1) if col[v] == X]
    W = {}
    up = [v for v in range(2 ** (h + 1) - 600, 2 ** (h + 1) + 601) if col[v] == X and v > 64]
    if up:
        mid = min(range(len(up)), key=lambda i: abs(up[i] - 2 ** (h + 1)))
        W['seam'] = up[max(0, mid - 140): mid + 140]
    q = 2 ** (h - 8)
    for r in range(min(4, q)):
        W[f'sub{q}r{r}'] = [v for v in Xh if v % q == r]
    return Pi, W


def run(col, name, h, X, wname, Pi=None, W=None, tag=''):
    if W is None:
        Pi, Ws = windows(col, h, X); W = Ws[wname]
    t0 = time.time(); r = decide(W, Pi, return_order=True)
    row = dict(tag=tag, colouring=name, h=h, team=X, window=wname, n_window=len(W), n_pi=len(Pi), lo=min(W), hi=max(W),
               verdict=r['verdict'], naps=r['naps'], secs=round(time.time() - t0, 1))
    if r['verdict'] == 'SAT':
        row['order_check'] = check_order(r['order'], Pi, W)[0]
    print(json.dumps(row), flush=True); open(OUT, 'a').write(json.dumps(row) + '\n')
    return row


if __name__ == '__main__':
    H = 14
    import r4_alt
    from tc_common import rot4
    theirs = r4_alt.make('rot8irr', H); mine = rot8irr_mine(H)
    diff = [v for v in range(1, 2 ** (H - 1) + 1) if theirs[v] != mine[v]]
    print(json.dumps(dict(generator_compare=f'[1,2^{H-1}]', differences=len(diff))), flush=True)
    col = mine
    if part in ('all', 'r40'):
        # R40 UNSAT windows (room 4) + the other windows at the same (h, team) for contrast
        for (h, X, w) in [(9, 'A', 'seam'), (9, 'B', 'sub2r0'), (9, 'B', 'sub2r1'), (10, 'A', 'sub4r0'), (10, 'A', 'sub4r2'),
                          (10, 'A', 'sub4r3'), (11, 'B', 'sub8r3'), (10, 'A', 'sub4r1'), (9, 'A', 'sub2r0'), (11, 'B', 'sub8r0')]:
            run(col, 'rot8irr', h, X, w, tag='r40')
    if part in ('all', 'rot4'):
        c4 = {v: rot4(v) for v in range(1, 2 ** H + 1)}
        for (h, X, w) in [(9, 'A', 'sub2r0'), (9, 'B', 'sub2r1'), (10, 'A', 'sub4r0'), (10, 'B', 'sub4r2'), (9, 'A', 'seam'), (11, 'B', 'sub8r3')]:
            run(c4, 'rot4', h, X, w, tag='rot4ctrl')
    if part in ('all', 'core'):
        # R41: h=11 B sub8 r3, only Pi {11,35,51,59} (= 3 mod 8, chart {1,4,6,7}) first; then each one removed
        Pi_all, Ws = windows(col, 11, 'B'); W = Ws['sub8r3']
        core = [11, 35, 51, 59]
        assert all(col[p] == 'B' for p in core)
        run(col, 'rot8irr', 11, 'B', 'sub8r3', Pi=core, W=W, tag='core_pi4')
        for p in core:
            run(col, 'rot8irr', 11, 'B', 'sub8r3', Pi=[x for x in core if x != p], W=W, tag=f'core_minus_{p}')
        # chart form: n = (x - 3)/8, reflectors {1,4,6,7}
        Wc = [(x - 3) // 8 for x in W]
        run(col, 'rot8irr_chart', 11, 'B', 'sub8r3_chart', Pi=[1, 4, 6, 7], W=Wc, tag='core_chart')
