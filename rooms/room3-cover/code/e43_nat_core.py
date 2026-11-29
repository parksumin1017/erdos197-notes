"""e43: minimal cores of the ℕ-window problem of Lemma W (NOTES §17): V = (N, 4N] (optionally minus a lower-half
log-arc hole), Π' = {p, q} first.  Chunked element deletion with the fast engine (1-minimal), then statistics:
size, value range relative to N, how many core values in each octave, residues mod 2/4.
usage: python3 e43_nat_core.py p q h_lo h_hi [alpha width]"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e28_core import fast_contra
p, q, hlo, hhi = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
al = float(sys.argv[5]) if len(sys.argv) > 5 else None; w = float(sys.argv[6]) if len(sys.argv) > 6 else 0
Pi = [p, q]
for h in range(hlo, hhi + 1):
    N = 2 ** h
    V = [n for n in range(N + 1, 4 * N + 1) if al is None or not (n <= 2 * N and ((math.log2(n) % 1) - al) % 1 < w)]
    if not fast_contra(V, Pi, None, None):
        print(json.dumps(dict(h=h, contradiction=False))); continue
    chunk = max(1, len(V) // 2)
    while True:
        i = 0
        while i < len(V):
            tr = V[:i] + V[i + chunk:]
            if fast_contra(tr, Pi, None, None): V = tr
            else: i += chunk
        if chunk == 1: break
        chunk = max(1, chunk // 2)
    lo = sum(1 for v in V if v <= 2 * N)
    r = dict(exp='e43', Pi=Pi, h=h, N=N, hole=[al, w], core=len(V), lower_octave=lo, upper_octave=len(V) - lo,
             min_rel=round(min(V) / N, 4), max_rel=round(max(V) / N, 4),
             span_lower=[min(V), max([v for v in V if v <= 2 * N] or [0])], mod2=[sum(1 for v in V if v % 2 == k) for k in (0, 1)],
             values=V if len(V) <= 80 else None)
    print(json.dumps(r), flush=True); open('data/e43_nat_core.jsonl', 'a').write(json.dumps(r) + '\n')
