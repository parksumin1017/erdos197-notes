"""r18_rot8_phase.py -- phase-shifted rot8irr (theta_t = frac(theta0 + t*golden)); fraction of (theta0, t) with a Gadget
F / Gadget P / Theorem I chart configuration (d <= 16, fixed anchors < 2^9) in blocks t = 15..19, where the fixed anchors
give negligible advantage.  A positive, stable fraction means the hit set in phase space has positive measure, so by
equidistribution of (t*golden) the true rot8irr (theta0 = 0) hits infinitely often (heuristic, not a proof).
usage: python3 r18_rot8_phase.py H n_theta"""
import sys, os, math, json
import numpy as np
import r18_rot8_deep as D
H = int(sys.argv[1]); K = int(sys.argv[2]); D.H = H; D.N = 2 ** H
out = []
for k in range(K):
    th0 = k / K
    D.ALPHA_SHIFT = th0
    orig = D.build
    def build_shift():
        isA = np.zeros(D.N + 1, dtype=bool)
        for v in range(1, 9): isA[v] = v % 2 == 1
        J0 = {}; acc = 0
        th = lambda t: (th0 + t * D.ALPHA) % 1.0
        for t in range(3, H + 1):
            J0[t] = acc; acc += int(8 + 8 * th(t)) - int(8 * th(t)) + 1
        for t in range(3, H):
            lo, hi = 2 ** t + 1, 2 ** (t + 1); ownA = (t % 2 == 1); tt = th(t)
            cellv = lambda v: int(8 * (math.log2(v) - t) + 8 * tt)
            mino = np.zeros(hi - lo + 1, dtype=bool)
            x = next(v for v in range(lo, lo + 4) if v % 4 == (-J0[t]) % 4)
            while x <= hi:
                mino[x - lo] = True; nx = x + 4
                if nx <= hi and cellv(nx) != cellv(x): nx = x + 3
                x = nx
            isA[lo:hi + 1] = mino if ownA else ~mino
        return isA, J0
    isA, J0 = build_shift()
    blk = lambda x: int(x).bit_length() - 1 if x & (x - 1) else int(x).bit_length() - 2
    hits = {}
    for X in 'AB':
        inTeam = isA if X == 'A' else ~isA
        for d in range(1, 17):
            for c in range(d):
                cands = [a for a in range(max(1, c), 2 ** 9) if a % d == c and inTeam[a] and inTeam[a + d]]
                if not cands: continue
                a = cands[-1]; L = (D.N - a) // d; inX = inTeam[a + d * np.arange(L + 1)]; R = D.run_end(inX)
                M = np.arange(8, (L - 6) // 2 + 1); ok = R[M] >= 2 * M + 6
                for m in M[ok]: hits.setdefault((X, 'T1'), set()).add(blk(a + d * int(m)))
                cc = np.arange(8, (L - 20) // 3 + 1); s = 2 * cc - 1; ok = inX[cc] & inX[cc + 1] & (R[s] >= 3 * cc + 20)
                for q in cc[ok]: hits.setdefault((X, 'T2'), set()).add(blk(a + d * int(2 * q - 1)))
                cc = np.arange(40, (L - 19) // 2 + 1); i0 = cc - 1; s = (3 * cc) // 2 - 14; e = 2 * cc + 19
                ok = inX[i0] & inX[i0 + 1] & inX[i0 + 2] & inX[i0 + 3] & (R[s] >= e)
                for q in cc[ok]: hits.setdefault((X, 'T3'), set()).add(blk(a + d * int((3 * q) // 2 - 14)))
    row = dict(theta0=th0)
    for (X, T), hs in hits.items():
        row[f'{X}_{T}'] = sorted(t for t in hs if 15 <= t <= H - 2)
    out.append(row); print(json.dumps(row), flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'r18_rot8_phase.json'), 'w'))
