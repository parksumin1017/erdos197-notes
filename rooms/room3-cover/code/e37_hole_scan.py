"""e37: does the det34 contradiction depend on WHERE the team's own hole arc sits?  Window (2^a,2^b], team X =
det34 base team minus X-minority values with λ ∈ [α, α+w) (same arc in every X-minority block of the window;
the other team's holes are ignored, which only REMOVES values from X, so a contradiction here is a contradiction
for every Theorem C colouring whose X-arc at those heights is [α,α+w)).  Π = X ∩ [1, Pmax] (hole-free).
usage: python3 e37_hole_scan.py"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
from theoremC import team_of
from e28_core import fast_contra
def blk(v): return v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
out = []
for team, a, b in [('A', 9, 11), ('A', 11, 13), ('A', 13, 15), ('B', 10, 12), ('B', 12, 14), ('B', 9, 11)]:
    base = [v for v in range(2 ** a + 1, 2 ** b + 1) if team_of(v, 'det34', 'none') == team]
    for Pmax in (16, 64):
        Pi = [z for z in range(1, Pmax + 1) if team_of(z, 'det34', 'none') == team]
        for w in (0.1, 0.2):
            fails = []
            for j in range(40):
                al = j / 40
                W = [v for v in base if not (('A' if blk(v) % 2 else 'B') == team and ((math.log2(v) % 1) - al) % 1 < w)]
                if not fast_contra(W, Pi, None, None): fails.append(al)
            r = dict(exp='e37', team=team, window=[a, b], Pmax=Pmax, width=w, n_positions=40, n_fail=len(fails), fail_starts=fails)
            out.append(r); print(json.dumps(r), flush=True)
open('data/e37_hole_scan.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
