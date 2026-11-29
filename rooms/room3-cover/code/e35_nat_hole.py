"""e35: scaled lemma test (NOTES §16.5).  ℕ-window V = (2^h, 2^(h+2)] minus a log-arc hole of width ε placed in the
lower block (2^h,2^(h+1)] ('lo') or upper block ('hi') at start a ∈ {0, 1/8, ..., 7/8}; Π = {0, 1, ..., L} placed first.
A full residue class r of a det34 team over two consecutive blocks is exactly such a scaled window (x = 7n + r),
with the hole only in the team's minority block.
usage: python3 e35_nat_hole.py"""
import sys, os, json, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e28_core import fast_contra
out = []
for L in (1, 2, 3, 4, 8):
    for h in range(6, 13):
        W0 = list(range(2 ** h + 1, 2 ** (h + 2) + 1)); Pi = list(range(0, L + 1))
        base = fast_contra(W0, Pi, None, None)
        res = dict(exp='e35', L=L, h=h, nohole=base)
        for where in ('lo', 'hi'):
            for eps in (0.05, 0.1, 0.2, 0.4):
                ok = 0
                for j in range(8):
                    a = j / 8
                    def inhole(x):
                        tb = x.bit_length() - 1 if x & (x - 1) else x.bit_length() - 2
                        if (where == 'lo') != (tb == h): return False
                        return ((math.log2(x) % 1.0) - a) % 1.0 < eps
                    W = [x for x in W0 if not inhole(x)]
                    ok += fast_contra(W, Pi, None, None)
                res[f'{where}_{eps}'] = ok
        out.append(res); print(json.dumps(res), flush=True)
open('data/e35_nat_hole.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
