"""e59: doubling towers (case2_frontier §7) inside two-anchor charts, and logarithmic densities (NOTES §22.4).
For every anchor pair f < g in X ∩ [1,64] (q = g − f), chart set K = {i ≥ 2 : f + q i ∈ X}.  A depth-d tower
T(A, ℓ, d) = ⋃_{k<d} [2^k(A−1)+1, 2^k(A+ℓ)] ⊆ K (anchors 0,1 of the chart).  For base positions with
f + qA ∈ (2^h, 2^{h+1}] we record the largest ℓ and largest ℓ/A over all pairs and A, for d = 2, 3, 4, and
whether T3's hypothesis ℓ ≥ A/4 + 3 (d = 3, proved by the prover) is ever met.  Also: log density
(1/ln N) Σ_{x ≤ N, x ∈ X} 1/x at N = 2^{h+1}, and the per-block share Σ_{x ∈ O_t ∩ X} 1/x / ln 2.
usage: python3 e59_towers.py COL eps h_lo h_hi"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'e58_chart_persist.py')).read().split("mode = sys.argv[1]")[0]
ns = {'__file__': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'e58_chart_persist.py')}; exec(src, ns)
name, eps, hlo, hhi = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
TOP = hhi + 3
col = ns['make_colour'](name, eps, TOP)
LIM = 2 ** (TOP + 1)
out = []
for X in 'AB':
    K0 = [z for z in range(1, 65) if col[z] == X]
    best = {h: {d: (0, 0.0, None) for d in (2, 3, 4)} for h in range(hlo, hhi + 1)}
    t3hit = {h: False for h in range(hlo, hhi + 1)}
    for i, f in enumerate(K0):
        for g in K0[i + 1:]:
            q = g - f; imax = (LIM - f) // q
            inK = bytearray(imax + 2)
            for k in range(2, imax + 1): inK[k] = col[f + q * k] == X
            run = [0] * (imax + 3)
            for k in range(imax, 0, -1): run[k] = run[k + 1] + 1 if inK[k] else 0
            for h in range(hlo, hhi + 1):
                Alo = max(3, (2 ** h - f) // q + 1); Ahi = (2 ** (h + 1) - f) // q
                for A in range(Alo, Ahi + 1):
                    for d in (2, 3, 4):
                        lm = None
                        for kk in range(d):
                            s = 2 ** kk * (A - 1) + 1
                            if s > imax: lm = -1; break
                            v = run[s] // (2 ** kk) - 1
                            lm = v if lm is None else min(lm, v)
                        if lm is None or lm < 0: continue
                        if lm > best[h][d][0]: best[h][d] = (lm, round(lm / A, 4), (f, g, A))
                        if d == 3 and lm >= A / 4 + 3: t3hit[h] = True
    for h in range(hlo, hhi + 1):
        N = 2 ** (h + 1)
        ld = sum(1 / x for x in range(1, N + 1) if col[x] == X) / math.log(N)
        blk = sum(1 / x for x in range(2 ** h + 1, 2 ** (h + 1) + 1) if col[x] == X) / math.log(2)
        r = dict(exp='e59', col=name, eps=eps, team=X, h=h, log_density=round(ld, 4), block_log_share=round(blk, 4),
                 best_tower={d: list(best[h][d]) for d in (2, 3, 4)}, T3_hypothesis_met=t3hit[h])
        out.append(r); print(json.dumps(r), flush=True)
open('data/e59_towers.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
