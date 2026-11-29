"""e34: single-block, single-residue-class cores (NOTES §16.5).
(1) ℕ control in factor-2 windows (N, 2N], Π = [0..L] (scaled picture; ℕ is NOT 3-permutable, DEGS 1977).
(2) det34 colourings: in a block O_s where team X is the MAJORITY (s even for A, odd for B), X ⊇ whole classes
    r mod 7, r ∉ {s, s+3} — untouched by X's own holes (they live in X-minority blocks) and only enlarged by the other
    team's holes.  Window V = {x ∈ O_s : x ≡ r (7)}, Π_r = X ∩ [1, 64] ∩ (r mod 7).  Seeds need z ≡ r (7).
usage: python3 e34_class_window.py"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'export'))
from e28_core import fast_contra
from theoremC import team_of
out = []
def rec(r):
    out.append(r); print(json.dumps(r), flush=True)
for L in (2, 3, 4, 6, 8):
    for h in range(4, 13):
        W = list(range(2 ** h + 1, 2 ** (h + 1) + 1)); Pi = list(range(0, L + 1))
        rec(dict(part='nat_factor2', L=L, h=h, contradiction=fast_contra(W, Pi, None, None)))
for team in 'AB':
    X64 = [z for z in range(1, 65) if team_of(z, 'det34', 'none') == team]
    for s in range(8, 17):
        own = 'A' if s % 2 else 'B'
        if own == team: continue
        for r in range(7):
            if r in (s % 7, (s + 3) % 7): continue
            Pr = [z for z in X64 if z % 7 == r]
            V = [x for x in range(2 ** s + 1, 2 ** (s + 1) + 1) if x % 7 == r]
            assert all(team_of(x, 'det34', 'kappa/t:6') == team for x in V)
            c = fast_contra(V, Pr, None, None) if Pr else False
            rec(dict(part='det34_class', team=team, s=s, r=r, Pi_r=Pr, contradiction=c))
open('data/e34_class_window.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
