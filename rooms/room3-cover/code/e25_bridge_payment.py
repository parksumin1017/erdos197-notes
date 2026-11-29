"""e25: doubling-bridge payment on Theorem C sweep colourings (NOTES §15).

Bridge with a placed reflector: if z (in a finite initial segment Π of team X's omega-order) precedes x and 2x − z ∈ X,
then 2x − z must precede x (else z, x, 2x − z is an increasing 3-AP).  Iterating (Prop P), x must come after its whole
in-team descendant tree Desc_Π(x) under y ↦ 2y − z (z ∈ Π).  "Payment" of x := |Desc_Π(x)| = forced inversions
(larger values forced before x).  Finite for all x  ⟺  no infinite orbit with reflectors in Π (König).
We compute Desc_Π(x) for sample seeds x on the e22 colourings (base gaps {3,4,5}, holes per mode), Π = X ∩ [1, Pmax],
horizon 2^K: size, top block reached, and whether it hits the horizon (= truncated, i.e. effectively infinite).
usage: python3 e25_bridge_payment.py mode kappa Pmax K seed nseeds"""
import sys, json, os, random, math
from collections import deque
mode, kappa, Pmax, K, seed, nseeds = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
N = 2 ** K; rng = random.Random(seed)
def lam(x): return math.log2(x) % 1.0
def blk(v): return v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
col = bytearray(N + 1)   # 1 = A, 2 = B
for v in range(1, 9): col[v] = 1 if v % 2 else 2
phi = {1: 0.0, 2: 0.5}; voids = {}
for t in range(3, K):
    owner = 1 if t % 2 else 2; other = 3 - owner
    lo, hi = 2 ** t + 1, 2 ** (t + 1)
    S = set(); x = lo + rng.randrange(3)
    while x <= hi:
        S.add(x); x += rng.choice([3, 4, 5])
    if mode != 'none' and t >= 6:
        eps = min(0.9, kappa / t) if mode == 'sweep' else 0.25
        a = phi[owner] if mode == 'sweep' else 0.3
        before = len(S); S = {v for v in S if ((lam(v) - a) % 1.0) >= eps}
        voids[t] = round(1 - len(S) / before, 3)
        if mode == 'sweep': phi[owner] = (phi[owner] + eps / 2) % 1.0
    for v in range(lo, hi + 1): col[v] = owner if v in S else other
row = dict(exp='e25', mode=mode, kappa=kappa, Pmax=Pmax, K=K, seed=seed, voids=voids, teams={})
for T, name in ((1, 'A'), (2, 'B')):
    Pi = [z for z in range(1, Pmax + 1) if col[z] == T]
    t_seed = (4 * Pmax).bit_length() + 1
    cand = [v for v in range(2 ** t_seed + 1, 2 ** (t_seed + 1) + 1) if col[v] == T]
    seeds = rng.sample(cand, min(nseeds, len(cand)))
    out = []
    for x in seeds:
        seen = {x}; dq = deque([x]); top = blk(x); hit = False
        while dq:
            y = dq.popleft()
            for z in Pi:
                w = 2 * y - z
                if w > N: hit = True; continue
                if col[w] == T and w not in seen:
                    seen.add(w); dq.append(w); top = max(top, blk(w))
            if len(seen) > 2_000_000: hit = True; break
        out.append(dict(x=x, payment=len(seen) - 1, top_block=top, hits_horizon=hit))
    pays = sorted(o['payment'] for o in out)
    row['teams'][name] = dict(seed_block=t_seed, n=len(out), all_finite=not any(o['hits_horizon'] for o in out),
                              payment_median=pays[len(pays) // 2], payment_max=pays[-1],
                              top_block_max=max(o['top_block'] for o in out),
                              top_block_median=sorted(o['top_block'] for o in out)[len(out) // 2])
print(json.dumps(row))
os.makedirs('data', exist_ok=True); open('data/e25_bridge_payment.jsonl', 'a').write(json.dumps(row) + '\n')
