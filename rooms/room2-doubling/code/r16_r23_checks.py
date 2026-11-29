"""r16_r23_checks.py -- room 3 R23 ('Lemma W => R19') arithmetic, recomputed independently (own det34 implementation).

det34: O_t = (2^t, 2^{t+1}], minority residues {t, t+3} mod 7, minority owner A iff t odd, v <= 8: A iff v odd.
Holes: in each own-minority block t >= hole_from, minority values with (lambda(x) - phi_t) mod 1 < eps go to the
majority team; phi_t ARBITRARY per block (random) or the sweep rule (+eps/2 per own block).
K1  class claim: for X = minority owner of O_t and r in {t, t+3} mod 7, every x in O_t ∪ O_{t+1} with x = r (mod 7)
    is in X unless x is in X's own hole of O_t.  Checked for t = 6..17, 200 random phase vectors, eps in {0.1, 0.2}.
K2  scaled hole: in n = (x - r)/7 coordinates the hole is {n : lambda(7n + r) in H}; its lambda(n)-arc width.
K3  reflector table Pi'_r = (X ∩ [1,64] ∩ r - r)/7 for every t mod 14, with hole_from = 6 (room 3 convention,
    [1,64] hole-free) and hole_from = 3 (room 4 generator convention) over 200 random phase vectors.
"""
import math, random, json, os
random.seed(16)


def colour(K, eps, phases, hole_from):
    col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}
    holes = {}
    for t in range(3, K):
        owner = 'A' if t % 2 else 'B'; other = 'B' if owner == 'A' else 'A'
        lo, hi = 2 ** t + 1, 2 ** (t + 1)
        H = set()
        for v in range(lo, hi + 1):
            mino = v % 7 in (t % 7, (t + 3) % 7)
            if mino and t >= hole_from and ((math.log2(v) % 1.0 - phases[t]) % 1.0) < eps:
                mino = False; H.add(v)
            col[v] = owner if mino else other
        holes[t] = H
    return col, holes


out = {}
# K1
bad = 0; checked = 0
for eps in (0.1, 0.2):
    for trial in range(200):
        phases = {t: random.random() for t in range(0, 20)}
        col, holes = colour(19, eps, phases, 3)
        for t in range(6, 18):
            X = 'A' if t % 2 else 'B'
            for r in (t % 7, (t + 3) % 7):
                for x in range(2 ** t + 1, 2 ** (t + 2) + 1):
                    if x % 7 != r: continue
                    checked += 1
                    if col[x] != X and x not in holes[t]:
                        bad += 1
out['K1_class_claim'] = dict(checked=checked, violations=bad)
# K2
widths = []
for t in range(8, 18):
    for trial in range(50):
        phi = random.random(); r = random.choice((t % 7, (t + 3) % 7))
        Hn = [(x - r) // 7 for x in range(2 ** t + 1, 2 ** (t + 1) + 1)
              if x % 7 == r and ((math.log2(x) % 1.0 - phi) % 1.0) < 0.1]
        if not Hn: continue
        lam = sorted(((math.log2(n) % 1.0) for n in Hn))
        # arc width on the circle: complement of the largest gap
        gaps = [lam[i + 1] - lam[i] for i in range(len(lam) - 1)] + [lam[0] + 1 - lam[-1]]
        w = 1 - max(gaps)
        # include one integer step at each end (the arc is between consecutive excluded points)
        widths.append((t, w))
out['K2_scaled_hole_width'] = dict(max_inner_width=round(max(w for _, w in widths), 6),
                                   note='inner width of the removed n-set; arc width <= this + O(2^-t) on each side')
# K3
tab = {}
for hf in (6, 3):
    for team in 'AB':
        for tm in range(14):
            if (tm % 2 == 1) != (team == 'A'): continue
            classes = (tm % 7, (tm + 3) % 7)
            seen = []
            trials = 1 if hf == 6 else 200
            for trial in range(trials):
                phases = {t: random.random() for t in range(0, 8)}
                col, _ = colour(7, 0.1, phases, hf)
                X = [v for v in range(1, 65) if col[v] == team]
                pis = tuple(tuple(sorted((v - r) // 7 for v in X if v % 7 == r)) for r in classes)
                seen.append(pis)
            pair_always = all(any(len(p) >= 2 for p in s) for s in seen)
            pair_never = all(not any(len(p) >= 2 for p in s) for s in seen)
            tab[f'hf{hf}_{team}_t{tm}'] = dict(classes=classes, example=seen[0], pair_always=pair_always,
                                               pair_never=pair_never, distinct=len(set(seen)))
out['K3_reflector_table'] = tab
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'r16_r23_checks.json'), 'w'))
