"""e53: SPLIT axes (Kasel notes/83 §0) and main/chart_lemma Cor. 3 exposure for Theorem C families with
non-periodic {3,4} bases (NOTES §21.1).  Axes, per block t (6 ≤ t ≤ t_hi):
 (a) split floor: each team has ≥ max(2, t−5) elements of O_t;
 (b) window-diffuse: each team ≥ 1/4 of every (a, 2a], 32 ≤ a ≤ 2^{t_hi};  (reported: worst ratio)
 (c) minority gaps ≥ 3 inside each block;
 (d) HSPLIT: every class mod 4 and mod 8 bichromatic in every block;
 Cor3: for q ≤ 64, the fewest exceptions with which a team owns a full class section r mod q of O_t
       (0 = a whole section owned → main Cor. 3 kills if it recurs; bounded → Cor. 3 with C kills).
usage: python3 e53_split_axes.py base eps seed t_hi"""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'export'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
from theoremC import colour
base, eps, seed, thi = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
col, holes = colour(base, eps, seed, thi)
H = 2 ** (thi + 1)
pre = {'A': [0] * (H + 1)}
for v in range(1, H + 1): pre['A'][v] = pre['A'][v - 1] + (col[v] == 'A')
worst_b = 1.0; worst_a = None
for a in range(32, 2 ** thi + 1):
    nA = pre['A'][2 * a] - pre['A'][a]; f = min(nA, a - nA) / a
    if f < worst_b: worst_b, worst_a = f, a
rows = []
for t in range(6, thi + 1):
    lo, hi = 2 ** t + 1, 2 ** (t + 1); own = 'A' if t % 2 else 'B'
    cnt = {X: sum(1 for v in range(lo, hi + 1) if col[v] == X) for X in 'AB'}
    S = [v for v in range(lo, hi + 1) if col[v] == own]
    gmin = min(b - a for a, b in zip(S, S[1:]))
    hs = all(len({col[v] for v in range(lo, hi + 1) if v % m == c}) == 2 for m in (4, 8) for c in range(m))
    best = (10 ** 9, None)
    for q in range(1, 65):
        for r in range(q):
            sec = [v for v in range(lo, hi + 1) if v % q == r]
            for X in 'AB':
                ex = sum(1 for v in sec if col[v] != X)
                if ex < best[0]: best = (ex, (q, r, X, len(sec)))
    rows.append(dict(t=t, a_floor_ok=min(cnt.values()) >= max(2, t - 5), c_gap_min=gmin, d_hsplit=hs,
                     cor3_min_exceptions=best[0], cor3_where=best[1]))
res = dict(exp='e53', base=base, eps=eps, seed=seed, t_hi=thi, b_worst_window_fraction=round(worst_b, 4), b_worst_a=worst_a,
           b_ok=worst_b >= 0.25, blocks=rows)
print(json.dumps(res)); open('data/e53_split_axes.jsonl', 'a').write(json.dumps(res) + '\n')
