"""r19_scope.py -- Round 19: extend SCOPE_COR3 with T4 (main ladder_prover Theorem T3 tower, plus depths 4-7 of its
tower table) and T5 (main ladder_prover Proposition W window), and add room 3's own sturm34 / rand34 colourings
(room3-cover d40ff66, export/theoremC.colour, eps 'const:0.083333', read-only import) and Lopez's eight-arc theta.
[R20] also 'rot8b' (room 4 round-6 family, room 2's value-identical re-implementation r20_rot8b.py).

Tools are transported along a chart i -> a + d*i (class c mod d, d <= 16), anchors FIXED at chart 0, 1
(the largest a < 2^9 with a, a+d in X, a = c mod d), exactly as T1-T3 in r18_scope.py:
  T4_k  tower T(A, l, k) = U_{j<k} [2^j (A-1) + 1, 2^j (A + l)] ⊆ X  (chart), with
        k=3: l >= A/4 + 3, A >= 8         (Theorem T3, all A)
        k=4: l >= 17A/128 + 4, A >= 361;  k=5: l >= 9A/128 + 4, A >= 626
        k=6: l >= 5A/128 + 4, A >= 2510;  k=7: l >= 3A/128 + 4, A >= 946   (tower table; prover + SAT, main)
  T5    window [M, 2M+5] ⊆ X (chart), M >= 8, M != 2 (mod 8), M not in {8, 16, 24}  (Proposition W)
A tool 'hits block t' if a configuration exists whose LAST interval starts in O_t (t in [t_lo, H-2]).
usage: python3 r19_scope.py ROOM4_CODE_DIR ROOM3_EXPORT_DIR H [names]
"""
import sys, os, math, json
R4, R3, H = sys.argv[1], sys.argv[2], int(sys.argv[3])
names = sys.argv[4].split(',') if len(sys.argv) > 4 else None
sys.argv = [sys.argv[0], R4, str(H)]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r18_scope as S                       # this room: axes, T1-T3, own colourings
sys.path.insert(0, R3)
import theoremC                             # room 3, read-only
N = S.N
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', f'r19_scope_H{H}.json')

TOWER = {3: (32, 3, 8), 4: (17, 4, 361), 5: (9, 4, 626), 6: (5, 4, 2510), 7: (3, 4, 946)}   # l >= ceil(p*A/128)+q, A >= A0

THETA_ARCS = [2502/7603, 949/3573, 254/9897, 3283/9867, 428/3665, 1763/7719, 1735/9617, 394/9865]


def theta(phase=0.0):
    """Lopez Addendum 3 eight-arc log-periodic colouring: arcs (log2 lengths) alternate class 0 (=A), 1 (=B)."""
    L = sum(THETA_ARCS); cum = [0.0]
    for x in THETA_ARCS: cum.append(cum[-1] + x)
    col = {}
    for v in range(1, N + 1):
        p = (math.log2(v) + phase) % L
        i = next(j for j in range(8) if p < cum[j + 1]) if p < cum[8] else 7
        col[v] = 'A' if i % 2 == 0 else 'B'
    return col


def blk(x):
    return x.bit_length() - 1 if x & (x - 1) else x.bit_length() - 2


def tools45(col, t_lo=9):
    res = {}
    for X in 'AB':
        best = {}
        for d in range(1, 17):
            for c in range(d):
                cands = [a for a in range(max(1, c), 2 ** 9) if a % d == c and col.get(a) == X and col.get(a + d) == X]
                if not cands: continue
                a = cands[-1]; L = (N - a) // d
                inX = [col[a + d * i] == X for i in range(L + 1)]
                R = [0] * (L + 1); nxt = L
                for i in range(L, -1, -1):
                    if not inX[i]: nxt = i - 1
                    R[i] = nxt
                hits = {f'T4_{k}': set() for k in TOWER}; hits['T5'] = set()
                for k, (p, q, A0) in TOWER.items():
                    for A in range(A0, L):
                        l = -(-p * A // 128) + q
                        if (2 ** (k - 1)) * (A + l) > L: break
                        if all(R[(2 ** j) * (A - 1) + 1] >= (2 ** j) * (A + l) for j in range(k)):
                            hits[f'T4_{k}'].add(blk(a + d * ((2 ** (k - 1)) * (A - 1) + 1)))
                for M in range(8, (L - 5) // 2 + 1):
                    if M % 8 == 2 or M in (8, 16, 24): continue
                    if R[M] >= 2 * M + 5: hits['T5'].add(blk(a + d * M))
                for T in hits:
                    hs = {t for t in hits[T] if t_lo <= t <= H - 2}
                    if T not in best or len(hs) > best[T][0]: best[T] = (len(hs), d, c, a, sorted(hs))
        for T, v in best.items():
            res[f'{X}_{T}'] = dict(blocks_hit=v[0], of=H - 2 - t_lo + 1, d=v[1], c=v[2], anchor=v[3], heights=v[4])
    return res


def room3(base, seed):
    col, _ = theoremC.colour(base, 'const:0.083333', seed, H - 1)
    return col


if __name__ == '__main__':
    fams = {
        'det34_tc': lambda: S.det34_tc(), 'alt3z': S.alt3z,
        'altlat': lambda: S.r4_alt.make('altlat', H + 1), 'rotlin': lambda: S.r4_alt.make('rotlin', H + 1),
        'rotlog': lambda: S.r4_alt.make('rotlog', H + 1), 'rot8irr': lambda: S.r4_alt.make('rot8irr', H + 1),
        'rot4': lambda: {v: S.rot4(v) for v in range(1, N + 1)},
        'sturm_tc_r2': lambda: S.tc_on_base(S.base34('sturm')), 'rand34_tc_r2': lambda: S.tc_on_base(S.base34('rand')),
        'sturm34_r3': lambda: room3('sturm34', 1), 'rand34_r3_s1': lambda: room3('rand34', 1),
        'rand34_r3_s2': lambda: room3('rand34', 2),
        'rot8b': lambda: __import__('r20_rot8b').rot8b(H + 1),
        'theta_ph0': lambda: theta(0.0), 'theta_ph05': lambda: theta(0.5), 'theta_ph1': lambda: theta(1.0),
    }
    out = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for name in (names or list(fams)):
        col = fams[name](); col = {v: col[v] for v in range(1, N + 1)}
        fails, wb = S.axes(col)
        r = dict(H=H, axes_fail_counts=fails, axis_b_worst_slack=wb, **S.tools(col), **tools45(col))
        out[name] = r
        summ = {k: v['blocks_hit'] for k, v in r.items() if isinstance(v, dict) and 'blocks_hit' in v}
        print(name, fails, wb, r['max_class_run_ratio_all_d'], summ, flush=True)
        json.dump(out, open(OUT, 'w'))
