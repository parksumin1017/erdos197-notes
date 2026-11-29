"""r15_verdict.py -- Round 15, part 1: Theorem C colourings (eps = 1/10) against this room's two obstruction routes.

Reads room 4's generator READ-ONLY (rooms/room4-cex/code/theoremC_gen.py, a port of room 3's e22/e26 base).
For every own-minority block O_t = (N, 2N] (N = 2^t) of the minority owner T it measures:
  * hole E = the linear range of the removed log-arc (one interval, or two pieces if the arc wraps past lambda = 0);
  * hole linear relative width |E|/N  (the analogue of this room's window size g);
  * minority density |S|/N, and local density outside the hole |S| / (N - |E|)  (bridge rule R2-04 needs 1/3);
  * 1 - 3 rho (LF slack) and the longest S-free run outside the hole;
  * the other team's induced solid interval inside the hole: relative length and hi/lo ratio
    (route R2-12 needed g >~ 0.56; Lopez P/F needs ratio ~ 3/2).
usage: python3 r15_verdict.py ROOM4_CODE_DIR [t_lo t_hi]
"""
import sys, os, math, json
sys.path.insert(0, sys.argv[1])
from theoremC_gen import colouring      # noqa: E402  (room 4, read-only)

t_lo = int(sys.argv[2]) if len(sys.argv) > 2 else 8
t_hi = int(sys.argv[3]) if len(sys.argv) > 3 else 16
rows = []
for k in range(20):
    phiA = k / 20
    col, holes = colouring(t_hi + 1, phiA, lambda t: 0.1, 3)
    for t in range(t_lo, t_hi + 1):
        N = 2 ** t; T = 'A' if t % 2 else 'B'
        blk = range(N + 1, 2 * N + 1)
        base = [v for v in blk if v % 7 in (t % 7, (t + 3) % 7)]
        S = [v for v in blk if col[v] == T]
        removed = sorted(set(base) - set(S))
        phi = holes[t]['phi']
        # linear hole: x with (log2 x mod 1 - phi) mod 1 < 0.1 (exact definition of the generator)
        E = [v for v in blk if ((math.log2(v) % 1.0 - phi) % 1.0) < 0.1]
        nE = len(E)
        # pieces of E
        pieces = []
        for v in E:
            if pieces and v == pieces[-1][1] + 1: pieces[-1][1] = v
            else: pieces.append([v, v])
        Sset = set(S); Eset = set(E); outside = [v for v in blk if v not in Eset]
        run = best = 0
        for v in outside:
            if v in Sset: run = 0
            else: run += 1; best = max(best, run)
        solid = max(pieces, key=lambda p: p[1] - p[0]) if pieces else None
        rows.append(dict(phiA=phiA, t=t, owner=T, hole_phi=phi, hole_pieces=len(pieces),
                         hole_rel=round(nE / N, 4), dens=round(len(S) / N, 4),
                         local_dens_outside=round(len(S) / (N - nE), 4), base_dens=round(len(base) / N, 4),
                         lf_slack=round(1 - 3 * len(S) / N, 4), max_free_run_outside=best,
                         solid_rel=round((solid[1] - solid[0] + 1) / N, 4) if solid else 0,
                         solid_ratio=round(solid[1] / solid[0], 4) if solid else None,
                         removed=len(removed)))
agg = dict(cases=len(rows),
           max_hole_rel=max(r['hole_rel'] for r in rows), min_hole_rel=min(r['hole_rel'] for r in rows),
           max_local_dens_outside=max(r['local_dens_outside'] for r in rows),
           min_local_dens_outside=min(r['local_dens_outside'] for r in rows),
           min_dens=min(r['dens'] for r in rows), n_dens_below_quarter=sum(r['dens'] < 0.25 for r in rows),
           min_lf_slack=min(r['lf_slack'] for r in rows),
           max_free_run_outside=max(r['max_free_run_outside'] for r in rows),
           max_solid_rel=max(r['solid_rel'] for r in rows), max_solid_ratio=max(r['solid_ratio'] or 0 for r in rows))
print(json.dumps(agg, indent=1))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'r15_verdict.json')
json.dump(dict(agg=agg, rows=rows), open(out, 'w'))
