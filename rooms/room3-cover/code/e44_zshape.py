"""e44: path (a) test — does bridge+AP+TR propagation from Π' = {0,1} ever force a Z(M)-shaped block precedence
(a whole block E = (s+L/4, s+L/2] before a whole window W = (s+L, s+2L], L ≥ 16, the hypothesis of Kasel's zone
system up to translation)?  Run on the largest non-contradicting windows (N, cN] (closure is then consistent) and
report the largest L with a Z-shaped precedence, and the fraction of E×W pairs forced for the best (s, L).
usage: python3 e44_zshape.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e28_core import fast_contra, explicit
out = []
for N in (32, 64, 128):
    Pi = [0, 1]
    # largest top T in (2N, 4N] with no contradiction on (N, T]
    T = 2 * N
    while T < 4 * N and not fast_contra(list(range(N + 1, T + 2)), Pi, None, None): T += 1
    V = list(range(N + 1, T + 1)); Vs = set(V)
    seeds = [(2 * x - z, x, z) for x in V for z in Pi if (2 * x - z) in Vs]
    aps = [(a, (a + c) // 2, c) for i, a in enumerate(V) for c in V[i + 1:] if (a + c) % 2 == 0]
    c, rel, _ = explicit(V, seeds, aps)
    assert c is None
    R = set(rel)
    best = (0, None, 0.0)
    for L in range(8, (T - N) + 1, 4):
        for s in range(N - L // 4, T - 2 * L + 1):
            E = [e for e in range(s + L // 4 + 1, s + L // 2 + 1) if e in Vs]
            W = [w for w in range(s + L + 1, s + 2 * L + 1) if w in Vs]
            if len(E) < L // 4 or len(W) < L: continue
            f = sum((e, w) in R for e in E for w in W) / (len(E) * len(W))
            if f == 1.0 and L > best[0]: best = (L, s, f)
            if L == best[0] or best[1] is None: pass
    # best fraction at L = 16
    frac16 = 0.0
    for s in range(N - 4, T - 32 + 1):
        E = [e for e in range(s + 5, s + 9) if e in Vs]; W = [w for w in range(s + 17, s + 33) if w in Vs]
        if len(E) == 4 and len(W) == 16:
            frac16 = max(frac16, sum((e, w) in R for e in E for w in W) / 64)
    r = dict(exp='e44', N=N, max_consistent_top=T, top_over_N=round(T / N, 3), n_forced_pairs=len(R),
             largest_full_Z_L=best[0], best_fraction_L16=round(frac16, 3))
    out.append(r); print(json.dumps(r), flush=True)
open('data/e44_zshape.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
