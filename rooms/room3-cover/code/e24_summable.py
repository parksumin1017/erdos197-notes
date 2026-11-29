"""e24: necessity side of the covering law (Theorem D, NOTES §14) — summable holes cannot kill all orbits.

Same base colouring as e22 (alternating, gap-3 minorities with gaps in {3,4,5}).  Holes in X-minority blocks t >= 6:
  summ  : n_t dense random hole arcs per block with total log-width W_t = w0 * 2^{-(t-6)/2}   (Σ W_t < ∞)
  sweep : the non-summable sweep of e22 (ε_t = kappa/t, overlapping)            (control: all orbits die)
For each team: reachability from ALL seeds of one block (reflectors F = T ∩ [1, Fmax]); at the top block we compare
the log-positions actually reached with the prediction of Theorem D: reached ⊇ (circle \\ expanded union of later
hole arcs), and NO Cantor-type gaps inside that complement.  Bins of width 1/512 on the circle.
usage: python3 e24_summable.py mode param Fmax K seed"""
import sys, json, os, random, math
mode, param, Fmax, K, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
N = 2 ** K; rng = random.Random(seed); B = 512
def lam(x): return math.log2(x) % 1.0
col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}
holes = {'A': [], 'B': []}; phi = {'A': 0.0, 'B': 0.5}; mass = {'A': 0.0, 'B': 0.0}
for t in range(3, K):
    owner = 'A' if t % 2 else 'B'; other = 'B' if owner == 'A' else 'A'
    lo, hi = 2 ** t + 1, 2 ** (t + 1)
    S = set(); x = lo + rng.randrange(3)
    while x <= hi:
        S.add(x); x += rng.choice([3, 4, 5])
    arcs = []
    if t >= 6:
        if mode == 'summ':
            W = param * 2 ** (-(t - 6) / 2); n = 4
            arcs = [(rng.random(), W / n) for _ in range(n)]
        else:
            eps = min(0.9, param / t); arcs = [(phi[owner], eps)]; phi[owner] = (phi[owner] + eps / 2) % 1.0
        mass[owner] += sum(w for _, w in arcs)
        S = {v for v in S if not any(((lam(v) - a) % 1.0) < w for a, w in arcs)}
    holes[owner].append((t, arcs))
    for v in range(lo, hi + 1): col[v] = owner if v in S else other
row = dict(exp='e24', mode=mode, param=param, Fmax=Fmax, K=K, seed=seed, hole_mass=mass, teams={})
for T in 'AB':
    F = [v for v in range(1, Fmax + 1) if col[v] == T]
    t0 = (4 * max(F)).bit_length()
    reached = bytearray(N + 1)
    for v in range(2 ** t0 + 1, 2 ** (t0 + 1) + 1):
        if col[v] == T: reached[v] = 1
    for w in range(2 ** (t0 + 1) + 1, N + 1):
        if col.get(w) != T: continue
        for f in F:
            if (w + f) % 2 == 0:
                u = (w + f) // 2
                if u < w and reached[u]: reached[w] = 1; break
    # top X-minority block
    tops = [t for t in range(t0, K) if (t % 2 == 1) == (T == 'A')]
    tt = tops[-1]
    bins_reached = {int(B * lam(v)) for v in range(2 ** tt + 1, 2 ** (tt + 1) + 1) if reached[v]}
    # predicted surviving set: bins not covered by any hole arc of X-minority blocks in (t0, tt]
    covered = set()
    for (t, arcs) in holes[T]:
        if t0 < t <= tt:
            for a, w in arcs:
                for b in range(B):
                    mid = (b + 0.5) / B
                    if ((mid - a) % 1.0) < w + 1.0 / B or ((a - mid) % 1.0) < 1.0 / B: covered.add(b)
    free = set(range(B)) - covered
    row['teams'][T] = dict(seed_block=t0, top_block=tt, reached_bins=len(bins_reached), predicted_free_bins=len(free),
                           free_but_unreached=len(free - bins_reached), reached_inside_holes=len(bins_reached & covered),
                           survives=len(bins_reached) > 0)
print(json.dumps(row))
os.makedirs('data', exist_ok=True); open('data/e24_summable.jsonl', 'a').write(json.dumps(row) + '\n')
