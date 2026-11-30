"""r5_fixedq.py -- Round 5: fixed-modulus chart windows.  For a colouring, team X, modulus q (fixed across heights)
and residue r: window = X ∩ {x ≡ r mod q} ∩ O_h (skipped if > 300 values), Pi = X ∩ [1, 64] first, exact SAT; on
UNSAT the exact MUS (r5_mus.mus) — size growth with h at FIXED (q, r) is the question (bounded certificate vs
whole-block certificate).  Also reports the window's holes in the chart: log-measure of the class section NOT in X.
usage: [LIMIT=500] [TEAM=A|B] python3 r5_fixedq.py colouring q h_lo h_hi [mus]"""
import sys, os, json, math, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
from tc_common import rot4
import r4_alt
from r5_mus import build, mus

kind, q, hlo, hhi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); domus = 'mus' in sys.argv[5:]
LIMIT = int(os.environ.get('LIMIT', '300')); PIMAX = int(os.environ.get('PIMAX', '64')); ONLY = os.environ.get('TEAM')   # PM round 6: LIMIT up to 500 for h = 11, 12
H = hhi + 3; col = {v: rot4(v) for v in range(1, 2 ** H + 1)} if kind == 'rot4' else r4_alt.make(kind, H)
for h in range(hlo, hhi + 1):
    for X in 'AB':
        Pi = [v for v in range(1, PIMAX + 1) if col[v] == X]
        for r in range(q):
            sec = [v for v in range(2 ** h + 1, 2 ** (h + 1) + 1) if v % q == r]
            W = [v for v in sec if col[v] == X]
            if len(W) > LIMIT or len(W) < 8 or (ONLY and X != ONLY): continue
            miss = [v for v in sec if col[v] != X]
            holes = round(sum(math.log2(v + q) - math.log2(v) for v in miss) / 1.0, 3)
            t0 = time.time(); s, groups = build(W, Pi); sat = s.solve(assumptions=list(groups))
            row = dict(exp='r5_fixedq', colouring=kind, q=q, r=r, h=h, team=X, n=len(W), frac=round(len(W) / len(sec), 3),
                       hole_logmeasure=holes, n_pi_in_class=sum(1 for p in Pi if p % q == r),
                       result='SAT' if sat else 'UNSAT')
            if not sat and domus:
                core = mus(s, groups)
                aps = [groups[g][1] for g in core if groups[g][0] == 'ap']; pis = sorted(groups[g][1] for g in core if groups[g][0] == 'pi')
                pts = sorted({p for a in aps for p in a if p not in set(Pi)})
                row.update(mus_aps=len(aps), mus_pi=pis, mus_points=len(pts), mus_span=(pts[0], pts[-1]) if pts else None)
            row['secs'] = round(time.time() - t0, 1)
            print(json.dumps(row), flush=True); open(os.path.join(LOGS, 'r5_fixedq.jsonl'), 'a').write(json.dumps(row) + '\n')
