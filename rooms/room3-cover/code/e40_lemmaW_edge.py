"""e40: Lemma W with shortened windows (N, 4N − c], c = 1..4 (boundary bookkeeping of the scaled class window).
usage: python3 e40_lemmaW_edge.py"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e28_core import fast_contra
out = []
for Pi in ([0, 1], [0, 2], [3, 4], [1, 2]):
    for h in range(6, 11):
        for u in (1.0, 1.41):
            N = int(round(2 ** h * u))
            for c in (1, 2, 3, 4):
                base = list(range(N + 1, 4 * N - c + 1)); nf = 0
                for j in range(20):
                    al = j / 20
                    W = [n for n in base if not (n <= 2 * N and ((math.log2(n) % 1) - al) % 1 < 0.1)]
                    nf += not fast_contra(W, Pi, None, None)
                out.append(dict(exp='e40', Pi=Pi, h=h, u=u, N=N, c=c, n_fail_of20=nf))
tot = sum(r['n_fail_of20'] for r in out); print('cases', len(out) * 20, 'failures', tot)
print([r for r in out if r['n_fail_of20']][:10])
open('data/e40_lemmaW_edge.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
