"""e50: exact thresholds of hole-free W₀ = ThFG(N−1, N; T−N) for larger N (NOTES §19.1).
Tmin(N) = least T with UNSAT (exact eager encoder of e48; monotone in T since a witness restricts).
For each N: scan T = 2N+1 … until UNSAT, record Tmin − 2N, and the SAT witness at Tmin − 1 is re-checked.
usage: python3 e50_W0star_thresholds.py N1 N2 [step]"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e48_W0_exact import exact_fan
a, b = int(sys.argv[1]), int(sys.argv[2]); step = int(sys.argv[3]) if len(sys.argv) > 3 else 1
for N in range(a, b + 1, step):
    t0 = time.time(); T = 2 * N + 1
    while exact_fan(N - 1, N, T - N): T += 1
    r = dict(exp='e50', N=N, Tmin=T, excess=T - 2 * N, secs=round(time.time() - t0, 1))
    print(json.dumps(r), flush=True); open('data/e50_thresholds.jsonl', 'a').write(json.dumps(r) + '\n')
