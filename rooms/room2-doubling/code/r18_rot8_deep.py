"""r18_rot8_deep.py -- does rot8irr meet the Lean gadgets (T1 Theorem I / T2 Gadget P / T3 Gadget F, chart mod d)
in infinitely many blocks?  Deep scan to 2^H (bytearray colouring, numpy run-ends), every d <= 16 and class c, fixed
anchor = largest a < 2^9 with a, a+d in X, a = c (mod d).  Same configuration definitions as r18_scope.py.
Also records theta_t = frac(t*golden), J0[t] mod 4 and t mod 2 at every hit (to see whether hits follow the phase).
usage: python3 r18_rot8_deep.py H"""
import sys, os, math, json
import numpy as np
H = int(sys.argv[1]); N = 2 ** H; ALPHA = (5 ** 0.5 - 1) / 2
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'r18_rot8_deep.json')


def build():
    isA = np.zeros(N + 1, dtype=bool)
    for v in range(1, 9): isA[v] = v % 2 == 1
    J0 = {}; acc = 0
    for t in range(3, H + 1):
        J0[t] = acc; th = (t * ALPHA) % 1.0; acc += int(8 + 8 * th) - int(8 * th) + 1
    for t in range(3, H):
        lo, hi = 2 ** t + 1, 2 ** (t + 1); ownA = (t % 2 == 1); th = (t * ALPHA) % 1.0
        # cell boundaries: cell(v) = floor(8*(log2 v - t) + 8 th) changes where 2^{t + (k - 8th)/8} is crossed
        bnds = [2 ** (t + (k - 8 * th) / 8) for k in range(0, 18)]
        cellv = lambda v: int(8 * (math.log2(v) - t) + 8 * th)
        mino = np.zeros(hi - lo + 1, dtype=bool)
        x = next(v for v in range(lo, lo + 4) if v % 4 == (-J0[t]) % 4)
        while x <= hi:
            mino[x - lo] = True; nx = x + 4
            if nx <= hi and cellv(nx) != cellv(x): nx = x + 3
            x = nx
        isA[lo:hi + 1] = mino if ownA else ~mino
    return isA, J0


def run_end(inX):
    L = len(inX); R = np.empty(L, dtype=np.int64); nxt = L - 1
    # vectorised: index of next False at or after i, minus 1
    falses = np.flatnonzero(~inX)
    pos = np.searchsorted(falses, np.arange(L))
    nf = np.where(pos < len(falses), falses[np.minimum(pos, len(falses) - 1)], L)
    return nf - 1


if __name__ == '__main__':
    isA, J0 = build()
    blk = lambda x: int(x).bit_length() - 1 if x & (x - 1) else int(x).bit_length() - 2
    res = {}
    for X in 'AB':
        inTeam = isA if X == 'A' else ~isA
        for d in range(1, 17):
            for c in range(d):
                cands = [a for a in range(max(1, c), 2 ** 9) if a % d == c and inTeam[a] and inTeam[a + d]]
                if not cands: continue
                a = cands[-1]; L = (N - a) // d
                inX = inTeam[a + d * np.arange(L + 1)]
                R = run_end(inX)
                hits = {}
                M = np.arange(8, (L - 6) // 2 + 1); ok = R[M] >= 2 * M + 6
                for m in M[ok]: hits.setdefault('T1', set()).add(blk(a + d * int(m)))
                cc = np.arange(8, (L - 20) // 3 + 1); s = 2 * cc - 1
                ok = inX[cc] & inX[cc + 1] & (R[s] >= 3 * cc + 20)
                for k in cc[ok]: hits.setdefault('T2', set()).add(blk(a + d * int(2 * k - 1)))
                cc = np.arange(40, (L - 19) // 2 + 1); i0 = cc - 1; s = (3 * cc) // 2 - 14; e = 2 * cc + 19
                ok = inX[i0] & inX[i0 + 1] & inX[i0 + 2] & inX[i0 + 3] & (R[s] >= e)
                for k in cc[ok]: hits.setdefault('T3', set()).add(blk(a + d * int((3 * k) // 2 - 14)))
                for T, hs in hits.items():
                    hs = sorted(t for t in hs if 9 <= t <= H - 2)
                    if hs:
                        res.setdefault(f'{X}_{T}', {})[f'd{d}c{c}a{a}'] = hs
    summary = {}
    for k, v in res.items():
        allh = sorted(set(h for hs in v.values() for h in hs))
        summary[k] = dict(union_heights=allh, n_union=len(allh), of=H - 2 - 9 + 1,
                          best_fixed=max(v.items(), key=lambda kv: len(kv[1])))
    phase = {t: dict(theta=round((t * ALPHA) % 1, 4), J0mod4=J0[t] % 4, owner_of_minority='A' if t % 2 else 'B') for t in range(9, H - 1)}
    json.dump(dict(H=H, summary=summary, detail=res, phase=phase), open(OUT, 'w'))
    for k, v in summary.items(): print(k, v['n_union'], '/', v['of'], v['union_heights'], 'best', v['best_fixed'])
