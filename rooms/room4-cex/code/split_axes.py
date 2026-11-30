"""split_axes.py -- Round 5: check Kasel's GAP-AFFORD‴-SPLIT colouring axes (notes/83 §0) on a colouring of [1, 2^H]:
 (a) everywhere-split, floor f(t) = max(2, t-5): each team has >= f(t) values in every block B(t) = (2^t, 2^{t+1}];
 (b) window-diffuse: each team has >= a/4 values in every window (a, 2a], a >= 32 (all a up to 2^{H-1});
 (c) per-block minority gaps >= 3;
 (d) HSPLIT: every class mod 4 and mod 8 bichromatic in every block t >= 6.
 Extra (not an axis): ASPLIT at m = 3, 5, 6, 7 (bichromatic sections), max class-run ratio d <= 16 (chart reach).
 Axis (e) (orbit censor) is a proxy and is not checked.
usage (library): report(col, H, t_lo=6)"""
import math


def report(col, H, t_lo=6):
    out = dict(a=[], b=[], c=[], d=[], asplit=[])
    for t in range(t_lo, H):
        vals = range(2 ** t + 1, 2 ** (t + 1) + 1); f = max(2, t - 5)
        nA = sum(col[v] == 'A' for v in vals); nB = 2 ** t - nA
        if min(nA, nB) < f: out['a'].append((t, nA, nB))
        mino = 'A' if nA < nB else 'B'; S = [v for v in vals if col[v] == mino]
        g = min((b - a for a, b in zip(S, S[1:])), default=99)
        if g < 3: out['c'].append((t, g))
        for m in (4, 8):
            for c in range(m):
                if len({col[v] for v in vals if v % m == c}) < 2: out['d'].append((t, m, c))
        for m in (3, 5, 6, 7):
            for c in range(m):
                if len({col[v] for v in vals if v % m == c}) < 2: out['asplit'].append((t, m, c))
    # (b) prefix sums
    N = 2 ** H; pa = [0] * (N + 1)
    for v in range(1, N + 1): pa[v] = pa[v - 1] + (col[v] == 'A')
    worst = None
    for a in range(32, N // 2 + 1):
        cA = pa[2 * a] - pa[a]; cB = a - cA; m = min(cA, cB) - a / 4
        if worst is None or m < worst[0]: worst = (m, a, cA, cB)
        if m < 0 and len(out['b']) < 5: out['b'].append((a, cA, cB))
    out['b_worst_slack'] = worst
    out['ok'] = {k: (len(out[k]) == 0) for k in 'abcd'}
    return out
