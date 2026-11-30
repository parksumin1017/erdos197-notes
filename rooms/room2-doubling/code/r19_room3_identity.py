"""r19_room3_identity.py -- independent re-implementation of room 3's sturm34 / rand34 Theorem C colourings
(room3-cover d40ff66 export/theoremC.py, eps 'const:0.083333', hole_from 6, phases A 0, B 0.5), compared value by
value with room 3's own colour() up to 2^H; also the R18 room-2 variants (different base, eps 1/10, phase B 0.3).
usage: python3 r19_room3_identity.py ROOM3_EXPORT_DIR ROOM4_CODE_DIR H"""
import sys, os, math, random, json
R3, R4, H = sys.argv[1], sys.argv[2], int(sys.argv[3]); N = 2 ** H
sys.path.insert(0, R3); import theoremC


def tc(base_block, eps=1 / 12, phB=0.5):
    col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}; ph = {'A': 0.0, 'B': phB}
    for t in range(3, H):
        own = 'A' if t % 2 else 'B'; oth = 'B' if own == 'A' else 'A'; lo, hi = 2 ** t + 1, 2 ** (t + 1)
        S = base_block(t, lo, hi)
        if t >= 6:
            S = {v for v in S if ((math.log2(v) % 1 - ph[own]) % 1) >= eps}; ph[own] = (ph[own] + eps / 2) % 1
        for v in range(lo, hi + 1): col[v] = own if v in S else oth
    return col


AL = 3 + (3 - 5 ** 0.5) / 2
sturm = lambda t, lo, hi: {math.floor(n * AL + 0.5) for n in range(int(lo / AL) - 2, int(hi / AL) + 3)} & set(range(lo, hi + 1))


def rand_factory(seed):
    rng = random.Random(seed)
    def blk(t, lo, hi):
        S = set(); x = lo + rng.randrange(3)
        while x <= hi: S.add(x); x += rng.choice([3, 4])
        return S
    return blk


res = {}
for name, mk, base, seed in [('sturm34', lambda: tc(sturm), 'sturm34', 1),
                             ('rand34_s1', lambda: tc(rand_factory(1)), 'rand34', 1),
                             ('rand34_s2', lambda: tc(rand_factory(2)), 'rand34', 2)]:
    r3, _ = theoremC.colour(base, 'const:0.083333', seed, H - 1); m = mk()
    c0, _ = theoremC.colour(base, 'none', seed, H - 1); t = H - 1; own = 'A' if t % 2 else 'B'
    P = [v for v in range(2 ** t + 1, 2 ** (t + 1) + 1) if c0[v] == own]; g = [b - a for a, b in zip(P, P[1:])]
    res[name] = dict(diffs=sum(r3[v] != m[v] for v in range(1, N + 1)), four_gap_freq_block=round(g.count(4) / len(g), 4))
sys.argv = [sys.argv[0], R4, str(H)]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r18_scope as S18
for name, kind, base, seed in [('R18_sturm_vs_room3', 'sturm', 'sturm34', 1), ('R18_rand_vs_room3', 'rand', 'rand34', 1)]:
    r3, _ = theoremC.colour(base, 'const:0.083333', seed, H - 1); m = S18.tc_on_base(S18.base34(kind))
    res[name] = dict(diff_fraction=round(sum(r3[v] != m[v] for v in range(1, N + 1)) / N, 4))
res['H'] = H
print(json.dumps(res))
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'r19_room3_identity.json'), 'w'))
