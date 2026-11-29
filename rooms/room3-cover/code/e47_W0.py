"""e47: Lemma W0 exactly as R23 needs it (docs/lemmaW.md §2): Π′ = {0, 1}, V = (N, 4N − 10] minus
{n ≤ 2N + 6 : λ(n) ∈ [α, α + 1/8)}; 40 starts α; N = 2^h·u, h = 6..11, u ∈ {1, 1.23, 1.5, 1.77}.
Fast engine for all; the dependency-free code/lemmaW_check.py re-runs every case with N ≤ 200.
usage: python3 e47_W0.py"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e28_core import fast_contra
from lemmaW_check import check, build
out = []; tot = 0; fails = 0; indep = 0; indep_fail = 0
for h in range(6, 12):
    for u in (1.0, 1.23, 1.5, 1.77):
        N = int(2 ** h * u); nf = 0
        for j in range(40):
            al = j / 40; holes = [('lo6', al, 0.125)]
            V = build(N, 4 * N - 10, holes)
            ok = fast_contra(V, [0, 1], None, None); tot += 1; nf += not ok
            if N <= 200:
                ok2 = check(N, 4 * N - 10, [0, 1], holes)[0]; indep += 1; indep_fail += not ok2
        fails += nf; out.append(dict(exp='e47', N=N, n_fail_of40=nf))
r = dict(exp='e47', total=tot, failures=fails, independent_checked=indep, independent_failures=indep_fail)
print(json.dumps(r)); out.append(r)
open('data/e47_W0.jsonl', 'a').write(''.join(json.dumps(x) + '\n' for x in out))
