"""e46: R23 checked on actual colourings (docs/lemmaW.md §4).  For det34 + ε rule, team X, X-minority block O_t and
class r ∈ {t, t+3} (mod 7) with an odd-difference reflector pair {z1, z2} ⊆ X ∩ [1, 64], z ≡ r: verify
 (1) every x ∈ (2^t, 2^{t+2}], x ≡ r, outside X's own hole arc in O_t, is in X (membership from export/theoremC),
 (2) the scaled set {(x − r)/7} with Π′ = {(z1 − r)/7, (z2 − r)/7} contradicts under the three rules,
 (3) the Lemma W0 instance it contains ({0,1} after translation, window (N, 4N − 10], hole = full arc) contradicts.
usage: python3 e46_R23_instances.py eps"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
from theoremC import colour
from e28_core import fast_contra
eps = sys.argv[1]
col, holes = colour('det34', eps, 1, 16)
out = []
for t in range(9, 16):
    X = 'A' if t % 2 else 'B'
    for r in sorted({t % 7, (t + 3) % 7}):
        Zr = [z for z in range(1, 65) if col[z] == X and z % 7 == r]
        pairs = [(a, b) for i, a in enumerate(Zr) for b in Zr[i + 1:] if ((b - a) // 7) % 2 == 1]
        if not pairs: out.append(dict(t=t, team=X, r=r, pair=None)); print(json.dumps(out[-1])); continue
        z1, z2 = min(pairs, key=lambda ab: ab[1] - ab[0])
        a0, w = holes[t][1], holes[t][2]
        cls = [x for x in range(2 ** t + 1, 2 ** (t + 2) + 1) if x % 7 == r]
        outside_hole = [x for x in cls if not (x <= 2 ** (t + 1) and ((math.log2(x) % 1) - a0) % 1 < w)]
        member_ok = all(col[x] == X for x in outside_hole)
        S = [(x - r) // 7 for x in cls if col[x] == X]
        P = [(z1 - r) // 7, (z2 - r) // 7]
        c2 = fast_contra(S, P, None, None)
        # Lemma W0 instance: translate by P[0]; N0 = least scaled value − 1 − P[0]
        s0 = P[0]; Nn = min(S) - 1 - s0
        hole_arc_n = (a0 - math.log2(7)) % 1
        W0 = [n for n in range(Nn + 1, 4 * Nn - 10 + 1)
              if not (n <= 2 * Nn and ((math.log2(n + s0) % 1) - hole_arc_n + 0.02) % 1 < w + 0.04)]
        sub_ok = set(n + s0 for n in W0) <= set(S)
        c3 = fast_contra(W0, [0, P[1] - P[0]], None, None) if (P[1] - P[0]) == 1 else None
        r_ = dict(t=t, team=X, r=r, pair=[z1, z2], scaled_pair=P, hole=[round(a0, 3), w], member_ok=member_ok,
                  scaled_contradiction=c2, W0_N=Nn, W0_subset_of_scaled=sub_ok, W0_contradiction=c3)
        out.append(r_); print(json.dumps(r_), flush=True)
open('data/e46_R23_instances.jsonl', 'a').write(''.join(json.dumps(dict(r, eps=eps)) + '\n' for r in out))
