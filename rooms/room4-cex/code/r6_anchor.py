"""r6_anchor.py -- Round 6, task 2: rot8irr majority class windows with TWO fixed anchors (Lemma-OCT style).
For team X (majority of O_h), modulus q, class r: anchors p < p+q, both in X, p ≡ r (mod q), chart value
z = (p - r)/q >= zmin, taken from below 2^{h-1}; Pi = {p, p+q} placed first; window = X ∩ (r mod q) ∩ O_h.
Also reports the window's holes as log-arcs (lambda = log2 v - h) of the missing class values, merged.
usage: python3 r6_anchor.py colouring q h_lo h_hi [zmin=8] [limit=500]"""
import sys, os, json, math, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
import r4_alt
from r5_mus import build


def arcs(miss, h, q):
    out = []
    for v in miss:
        a, b = math.log2(v) - h, math.log2(v + q) - h
        if out and a - out[-1][1] < 1e-9 + (math.log2(v) - math.log2(v - q)) * 1.01: out[-1][1] = b
        else: out.append([a, b])
    return [(round(a, 3), round(b, 3)) for a, b in out]


if __name__ == '__main__':
    kind, q, hlo, hhi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    zmin = int(sys.argv[5]) if len(sys.argv) > 5 else 8; limit = int(sys.argv[6]) if len(sys.argv) > 6 else 500
    col = r4_alt.make(kind, hhi + 3)
    for h in range(hlo, hhi + 1):
        X = 'A' if h % 2 == 0 else 'B'            # majority of O_h (A minority iff h odd)
        for r in range(q):
            cand = [p for p in range(r if r else q, 2 ** (h - 1), q) if (p - r) // q >= zmin and col[p] == X and col[p + q] == X]
            if not cand: continue
            p = cand[0]; Pi = [p, p + q]
            sec = [v for v in range(2 ** h + 1, 2 ** (h + 1) + 1) if v % q == r]
            W = [v for v in sec if col[v] == X]; miss = [v for v in sec if col[v] != X]
            if len(W) > limit: continue
            t0 = time.time(); s, groups = build(W, Pi); sat = s.solve(assumptions=list(groups))
            ar = arcs(miss, h, q)
            bottom = any(a <= 0.02 for a, b in ar); top = any(b >= 0.98 for a, b in ar)
            row = dict(exp='r6_anchor', colouring=kind, q=q, r=r, h=h, team=X, anchors=Pi, z=(p - r) // q, n=len(W),
                       holes=ar, hole_at_bottom=bottom, hole_at_top=top, result='SAT' if sat else 'UNSAT',
                       secs=round(time.time() - t0, 1))
            print(json.dumps(row), flush=True); open(os.path.join(LOGS, 'r6_anchor.jsonl'), 'a').write(json.dumps(row) + '\n')
