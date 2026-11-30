"""e55: growing-modulus chart test (NOTES §21.3).  For each modulus d ≤ D and block range, the longest run of
consecutive class-r values (step d) all owned by ONE team, measured as value ratio x_end/x_start, restricted to
runs starting at ≥ 2^t.  Lemma OCT / main Cor. 3 need ratio ≥ 2 (one octave, far fixed anchors) for a FIXED d
infinitely often; here we record, per t, the least d that achieves ratio ≥ 2 (and the best ratio for d ≤ 64).
usage: python3 e55_class_runs.py base eps t_lo t_hi D"""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'export'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
from theoremC import colour
base, eps, tlo, thi, D = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
col, _ = colour(base, eps, 1, thi + 1)
out = []
for t in range(tlo, thi + 1):
    lo, hi = 2 ** t + 1, 2 ** (t + 2)
    best64 = 0.0; first_d = None
    for d in range(1, D + 1):
        bestd = 0.0
        for r in range(d):
            x = lo + ((r - lo) % d); start = None; cur = None
            while x <= hi:
                c = col[x]
                if c != cur: start, cur = x, c
                bestd = max(bestd, x / start)
                x += d
        if d <= 64: best64 = max(best64, bestd)
        if first_d is None and bestd >= 2.0: first_d = d
        if first_d is not None and d > 64: break
    r_ = dict(exp='e55', base=base, eps=eps, t=t, best_ratio_d_le_64=round(best64, 3), least_d_with_octave_run=first_d)
    out.append(r_); print(json.dumps(r_), flush=True)
open('data/e55_class_runs.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
