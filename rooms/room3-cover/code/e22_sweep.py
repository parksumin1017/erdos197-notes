"""e22: sweeping-hole colourings (Theorem C, NOTES §13) and orbit confinement, numerically.

Alternating colouring on dyadic blocks O_t (t >= 3).  The minority of O_t (owner A for odd t, B for even t) is a
random gap-3 set with gaps in {3,4,5} (so 4-runs exist in majority blocks and RUN4 steering is available), MINUS a
'hole' = all minority values x with log-position λ(x) = log2(x) mod 1 in an arc H_t = [φ_t, φ_t + ε_t).
modes:  none   - no holes (control: ALT-ORBIT steering should give orbits)
        fixed  - holes at a fixed arc (control: orbits survive at other log-positions)
        sweep  - ε_t = kappa / t, φ advances by ε_t / 2 per own-minority block (overlapping sweep)
Reachability as e14 (reflectors F = T ∩ [1, Fmax], seeds = all of T in one block above 4·max F); we also record
the log-position range of reached points per block (confinement: it can only drift DOWN, by a summable amount).
usage: python3 e22_sweep.py mode kappa Fmax K seed"""
import sys, json, os, random, math
mode, kappa, Fmax, K, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
N = 2 ** K
rng = random.Random(seed)
def blk(v): return v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
def lam(x): return math.log2(x) % 1.0
col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}
phi = {'A': 0.0, 'B': 0.5}; holes = {}
for t in range(3, K):
    owner = 'A' if t % 2 else 'B'; other = 'B' if owner == 'A' else 'A'
    lo, hi = 2 ** t + 1, 2 ** (t + 1)
    S = set(); x = lo + rng.randrange(3)
    while x <= hi:
        S.add(x); x += rng.choice([3, 4, 5])
    if mode != 'none' and t >= 6:
        eps = min(0.9, kappa / t) if mode == 'sweep' else 0.25
        a = phi[owner] if mode == 'sweep' else 0.3
        def inhole(v, a=a, eps=eps): return ((lam(v) - a) % 1.0) < eps
        removed = {v for v in S if inhole(v)}
        S -= removed
        holes[t] = dict(owner=owner, arc=[round(a, 4), round(eps, 4)], void_rel=round(len(removed) / max(1, len(removed) + len(S)), 3))
        if mode == 'sweep': phi[owner] = (phi[owner] + eps / 2) % 1.0
    for v in range(lo, hi + 1): col[v] = owner if v in S else other
row = dict(exp='e22', mode=mode, kappa=kappa, Fmax=Fmax, K=K, seed=seed, holes=holes, teams={})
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
    per = []
    for t in range(t0, K):
        vs = [v for v in range(2 ** t + 1, 2 ** (t + 1) + 1) if col.get(v) == T]
        rv = [v for v in vs if reached[v]]
        per.append(dict(t=t, frac=round(len(rv) / len(vs), 3) if vs else None,
                        lam_cover=round(len({int(64 * lam(v)) for v in rv}) / 64, 3)))
    row['teams'][T] = dict(seed_block=t0, per_block=per, survives=bool(per[-1]['frac']))
print(json.dumps(row))
os.makedirs('data', exist_ok=True); open('data/e22_sweep.jsonl', 'a').write(json.dumps(row) + '\n')
