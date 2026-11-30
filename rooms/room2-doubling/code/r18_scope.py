"""r18_scope.py -- Round 18: which test colourings are inside the reach of known theorems (SCOPE_COR3.md).

Tools (all transported along a chart i -> a + d*i of a residue class c mod d, anchors FIXED, d <= 16):
  T1  Corollary 3 / Lemma 1' / Lopez Theorem I [Lean, audited]: anchors chart 0,1; window [M, 2M+6] ⊆ X, M >= 8.
  T2  Lopez Gadget P / Corollary P [Lean, 'not audited']: anchors chart 0,1; {c, c+1} ∪ [2c-1, 3c+20] ⊆ X, c >= 8.
  T3  Lopez Gadget F [Lean, mission 7, AI-audited only]: anchors chart 1,2 (forcing 2x-1, 2x-2 before x);
      [c, c+3] ∪ [floor(3c/2)-13, 2c+20] ⊆ X, c >= 40.
For every team X, modulus d <= 16, class c: the anchor pair is the LARGEST a < 2^9 with a, a+d in X, a = c (mod d)
(fixed for all heights).  A tool 'hits block t' if a configuration exists whose interval part starts in O_t.
Persistent = hits every block t in [t_lo, H-2].  Persistence over the tested range is EVIDENCE for 'infinitely
often' (finite check), and for the structured families the reason is explained in SCOPE_COR3.md.

Also Kasel's SPLIT axes, re-implemented verbatim from notes/83 §0 / experiments/e187b_witness_audit.py:
 (a) f(t) <= |A ∩ B(t)| <= |B(t)| - f(t), f = max(2, t-5), t >= 5;   (b) floor(a/4) <= |A ∩ (a,2a]| <= a - floor(a/4),
 32 <= a <= hor/2;  (c) strict-minority gaps >= 3 (tie: either side);  (d) every class mod 4 and mod 8 with >= 2 members
 bichromatic in every block t >= 6.  Plus the max class-run ratio over d <= 16 (chart reach of T1).
usage: python3 r18_scope.py ROOM4_CODE_DIR H
"""
import sys, os, math, json, random
R4 = sys.argv[1]; H = int(sys.argv[2]); sys.path.insert(0, R4)
import r4_alt                      # room 4, read-only: altlat, altshift, rotlin, rotlog, rot8irr
from tc_common import rot4         # room 4, read-only: ROT4 control
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'r18_scope.json')
N = 2 ** H


def det34_tc(eps=0.1, wrap=False):
    col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}; ph = {'A': 0.95 if wrap else 0.0, 'B': 0.95 if wrap else 0.3}
    for t in range(3, H):
        own = 'A' if t % 2 else 'B'; oth = 'B' if own == 'A' else 'A'; phi = ph[own]
        for v in range(2 ** t + 1, 2 ** (t + 1) + 1):
            m = v % 7 in (t % 7, (t + 3) % 7) and not (t >= 6 and ((math.log2(v) % 1 - phi) % 1) < eps)
            col[v] = own if m else oth
        if not wrap: ph[own] = (ph[own] + eps / 2) % 1
    return col


def alt3z():
    col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}
    for t in range(3, H):
        own = 'A' if t % 2 else 'B'; oth = 'B' if own == 'A' else 'A'
        for v in range(2 ** t + 1, 2 ** (t + 1) + 1): col[v] = own if v % 3 == 0 else oth
    return col


def base34(kind, seed=197):
    """global {3,4}-gap sequence: Sturmian (fraction of 4-gaps = 1 - 1/golden = 0.382) or i.i.d. fair random."""
    al = (3 - 5 ** 0.5) / 2; rng = random.Random(seed); x = 1; k = 0; S = set()
    while x <= N:
        S.add(x)
        g = 3 + (math.floor((k + 1) * al) - math.floor(k * al) if kind == 'sturm' else rng.randint(0, 1))
        x += g; k += 1
    return S


def tc_on_base(S, eps=0.1):
    col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}; ph = {'A': 0.0, 'B': 0.3}
    for t in range(3, H):
        own = 'A' if t % 2 else 'B'; oth = 'B' if own == 'A' else 'A'; phi = ph[own]
        for v in range(2 ** t + 1, 2 ** (t + 1) + 1):
            m = v in S and not (t >= 6 and ((math.log2(v) % 1 - phi) % 1) < eps)
            col[v] = own if m else oth
        ph[own] = (ph[own] + eps / 2) % 1
    return col


def axes(col):
    fails = dict(a=0, b=0, c=0, d=0); worst_b = None
    for t in range(5, H):
        blk = range(2 ** t + 1, 2 ** (t + 1) + 1); f = max(2, t - 5); cA = sum(col[v] == 'A' for v in blk)
        if not (f <= cA <= 2 ** t - f): fails['a'] += 1
        half = 2 ** t / 2; cands = ['A'] if cA < half else (['B'] if cA > half else ['A', 'B'])
        ok = False
        for mt in cands:
            vals = [v for v in blk if col[v] == mt]
            if all(b - a >= 3 for a, b in zip(vals, vals[1:])): ok = True
        if not ok: fails['c'] += 1
        if t >= 6:
            for md in (4, 8):
                for c in range(md):
                    sec = [v for v in blk if v % md == c]
                    s = sum(col[v] == 'A' for v in sec)
                    if len(sec) >= 2 and (s == 0 or s == len(sec)): fails['d'] += 1
    pa = [0] * (N + 1)
    for v in range(1, N + 1): pa[v] = pa[v - 1] + (col[v] == 'A')
    for a in range(32, N // 2 + 1):
        g = a // 4; cA = pa[2 * a] - pa[a]; sl = min(cA - g, a - g - cA)
        if worst_b is None or sl < worst_b: worst_b = sl
        if sl < 0: fails['b'] += 1
    return fails, worst_b


def tools(col, t_lo=9):
    res = {}
    maxratio = {}
    for X in 'AB':
        best = {}
        for d in range(1, 17):
            for c in range(d):
                cands = [a for a in range(max(1, c), 2 ** 9) if a % d == c and col.get(a) == X and col.get(a + d) == X]
                # class-run ratio (chart reach), values >= 2^9
                run_lo = None; mr = 1.0
                for x in range(c if c > 0 else d, N + 1, d):
                    if x < 2 ** 9: continue
                    if col[x] == X:
                        if run_lo is None: run_lo = x
                        mr = max(mr, x / run_lo)
                    else: run_lo = None
                maxratio[(X, d)] = max(maxratio.get((X, d), 1.0), mr)
                if not cands: continue
                a = cands[-1]; L = (N - a) // d
                inX = [col[a + d * i] == X for i in range(L + 1)]
                R = [0] * (L + 2); R[L + 1] = L
                nxt = L
                for i in range(L, -1, -1):
                    if not inX[i]: nxt = i - 1
                    R[i] = nxt                       # last index of the X-run starting at i (i-1 if i not in X)
                blk = lambda i: (a + d * i).bit_length() - 1 if (a + d * i) & (a + d * i - 1) else (a + d * i).bit_length() - 2
                hits = {'T1': set(), 'T2': set(), 'T3': set()}
                for M in range(8, L // 2):
                    if 2 * M + 6 <= L and R[M] >= 2 * M + 6: hits['T1'].add(blk(M))
                for cc in range(8, L // 3):
                    s = 2 * cc - 1
                    if 3 * cc + 20 <= L and inX[cc] and inX[cc + 1] and R[s] >= 3 * cc + 20: hits['T2'].add(blk(s))
                for cc in range(40, L // 2):            # chart j = i + 1 (anchors a, a+d at j = 1, 2)
                    i0 = cc - 1; s = (3 * cc) // 2 - 13 - 1; e = 2 * cc + 20 - 1
                    if e <= L and all(inX[i0 + k] for k in range(4)) and R[s] >= e: hits['T3'].add(blk(s))
                for T in hits:
                    hs = {t for t in hits[T] if t_lo <= t <= H - 2}
                    key = (X, T)
                    if key not in best or len(hs) > best[key][0]:
                        best[key] = (len(hs), d, c, a, sorted(hs))
        for (Xk, T), v in best.items():
            res[f'{Xk}_{T}'] = dict(blocks_hit=v[0], of=H - 2 - t_lo + 1, d=v[1], c=v[2], anchor=v[3], heights=v[4])
    res['max_class_run_ratio'] = {f'{X}_d{d}': round(r, 3) for (X, d), r in maxratio.items() if d in (1, 2, 3, 4, 7, 8, 16)}
    res['max_class_run_ratio_all_d'] = {X: round(max(r for (Y, d), r in maxratio.items() if Y == X), 3) for X in 'AB'}
    return res


if __name__ == '__main__':
    fams = {
        'det34_tc': lambda: det34_tc(), 'det34_wrap': lambda: det34_tc(wrap=True), 'alt3z': alt3z,
        'altlat': lambda: r4_alt.make('altlat', H + 1), 'altshift': lambda: r4_alt.make('altshift', H + 1),
        'rotlin': lambda: r4_alt.make('rotlin', H + 1), 'rotlog': lambda: r4_alt.make('rotlog', H + 1),
        'rot8irr': lambda: r4_alt.make('rot8irr', H + 1), 'rot4': lambda: {v: rot4(v) for v in range(1, N + 1)},
        'sturm_tc': lambda: tc_on_base(base34('sturm')), 'rand34_tc': lambda: tc_on_base(base34('rand')),
    }
    only = sys.argv[3].split(',') if len(sys.argv) > 3 else list(fams)
    out = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for name in only:
        col = fams[name]()
        col = {v: col[v] for v in range(1, N + 1)}
        fails, wb = axes(col)
        r = dict(H=H, axes_fail_counts=fails, axis_b_worst_slack=wb, **tools(col))
        out[name] = r
        print(name, json.dumps({k: v for k, v in r.items() if k in ('axes_fail_counts', 'axis_b_worst_slack', 'max_class_run_ratio_all_d')}),
              {k: (v['blocks_hit'], v['of'], v['d'], v['c']) for k, v in r.items() if k[-2:] in ('T1', 'T2', 'T3')}, flush=True)
        json.dump(out, open(OUT, 'w'))
