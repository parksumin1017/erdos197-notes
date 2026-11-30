"""chart_wh3.py -- Round 6: random test of the candidate W-H statement (Addendum 6 §3) at chart level.
Reflector pair (z, z+1), z in {8, 12, 16}; window (N, 2N] (e = 0); 2 or 3 holes of log-width w in [0.06, 0.13],
consecutive holes separated by gap >= 0.36, every hole at distance >= 0.03 from lambda ≡ 0 (both ends). Seed 66.
usage: python3 chart_wh3.py N count"""
import random, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from chart_wh import run
N, cnt = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(66); done = 0
while done < cnt:
    k = rng.choice((2, 3)); ws = [rng.uniform(0.06, 0.13) for _ in range(k)]; gaps = [rng.uniform(0.36, 0.5) for _ in range(k - 1)]
    start = rng.uniform(0.03, 0.2); holes = []; x = start
    for i in range(k):
        holes.append((round(x, 4), round(ws[i], 4))); x += ws[i] + (gaps[i] if i < k - 1 else 0)
    if holes[-1][0] + holes[-1][1] > 0.97: continue
    z = rng.choice((8, 12, 16)); row = run((z, z + 1), N, 0, holes, f'W-H candidate random N={N}')
    print(done, z, holes, row['result'], row['n'], row['secs'], flush=True); done += 1
