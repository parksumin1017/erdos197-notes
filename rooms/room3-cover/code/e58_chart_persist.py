"""e58: two-anchor chart tests (NOTES §22.2–22.3), the frame of case2_frontier.md §2 (Observation 5).
Colourings: theoremC bases (sturm34, rand34, det34) with eps, plus unstructured controls
  'bernalt:RHO' — each value of O_t independently in the block owner's team with prob RHO (else the other team),
  'bern50'      — each value independently A/B with prob 1/2 (no alternation).
Mode persist: fixed anchor pair f < g in X ∩ [1,64] with q = g − f, windows W_h = {x ∈ X : x ≡ f (q),
  7/8·2^h < x ≤ 9/4·2^h}, h = h_lo..h_hi; decide "f, g first, no monotone 3-AP in {f,g} ∪ W_h" exactly
  (e54.decide: eager transitivity ≤ EAGER_MAX, else lazy; time limit).
Mode forall: every pair f < g ≤ 64 in X; chart set C(f,g) ∩ [2, X] grown in steps until UNSAT or |W| > cap
  (∀-pair criterion: if every pair of K has a gadget, K is not permutable; here only pairs ≤ 64 are tested).
usage: python3 e58_chart_persist.py persist COL eps team f g h_lo h_hi [tl]
       python3 e58_chart_persist.py forall  COL eps team cap"""
import sys, os, json, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for d in ('export', os.path.join('..', 'export')):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), d))
from theoremC import colour
from e54_exact_window import decide

def make_colour(name, eps, thi, seed=1):
    if name.startswith('bernalt') or name == 'bern50':
        rng = random.Random(seed); col = {}
        for v in range(1, 2 ** (thi + 1) + 1):
            if v <= 8: col[v] = 'A' if v % 2 else 'B'; continue
            t = v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
            if name == 'bern50': col[v] = 'A' if rng.random() < 0.5 else 'B'
            else:
                own = 'A' if t % 2 else 'B'; oth = 'B' if own == 'A' else 'A'
                col[v] = own if rng.random() < float(name.split(':')[1]) else oth
        return col
    return colour(name, eps, seed, thi)[0]

mode = sys.argv[1]
if mode == 'persist':
    name, eps, X, f, g, hlo, hhi = sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8])
    tl = float(sys.argv[9]) if len(sys.argv) > 9 else 3600
    col = make_colour(name, eps, hhi + 2); q = g - f
    assert col[f] == X and col[g] == X
    for h in range(hlo, hhi + 1):
        W = [x for x in range(7 * 2 ** h // 8 + 1, 9 * 2 ** h // 4 + 1) if x % q == f % q and col[x] == X]
        st, info = decide([f, g], W, tl)
        r = dict(exp='e58', mode=mode, col=name, eps=eps, team=X, f=f, g=g, q=q, h=h, n_W=len(W), status=st, **info)
        print(json.dumps(r), flush=True); open('data/e58_chart_persist.jsonl', 'a').write(json.dumps(r) + '\n')
        if st == 'TIMEOUT': break
else:
    name, eps, X, cap = sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
    col = make_colour(name, eps, 16)
    K = [z for z in range(1, 65) if col[z] == X]
    res = {'UNSAT': 0, 'SAT_at_cap': 0}; sat_pairs = []
    t0 = time.time()
    for i, f in enumerate(K):
        for g in K[i + 1:]:
            q = g - f; Xmax = 40; found = False
            while True:
                W = [f + q * k for k in range(2, Xmax + 1) if f + q * k <= 2 ** 17 and col[f + q * k] == X]
                st, _ = decide([f, g], W, 600)
                if st == 'UNSAT': found = True; break
                if len(W) >= cap or f + q * Xmax > 2 ** 17: break
                Xmax = int(Xmax * 1.5)
            if found: res['UNSAT'] += 1
            else: res['SAT_at_cap'] += 1; sat_pairs.append((f, g, Xmax, len(W)))
    r = dict(exp='e58', mode=mode, col=name, eps=eps, team=X, cap=cap, pairs=len(K) * (len(K) - 1) // 2, **res,
             sat_pairs=sat_pairs[:40], secs=round(time.time() - t0, 1))
    print(json.dumps(r), flush=True); open('data/e58_chart_persist.jsonl', 'a').write(json.dumps(r) + '\n')
