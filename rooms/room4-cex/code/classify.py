"""classify.py : structural classification of AP certificates (team B) against the DOUBLING-BRIDGE
pattern  x -> 2x - z  (AP (z, x, 2x-z)).  For an AP (a,b,c) (a<b<c, c = 2b-a) we record the octave
blocks (i_a, i_b, i_c) and B's role in each block (s = sparse minority octave, d = dense majority octave).
bridge  := i_c = i_b + 1  (the step x=b -> 2x-z=c crosses one octave upward; reflector z=a)
long    := i_c >= i_b + 2 ; intra := i_b == i_c."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import json, glob, sys, collections
def role(i, desig="ABABA", T="B"):
    return "s" if desig[i] == T else "d"
def classify(mus, desig="ABABA"):
    c = collections.Counter(); kinds = collections.Counter()
    for a, b, cc, bl in mus:
        ia, ib, ic = bl
        k = "bridge" if ic == ib + 1 else ("intra" if ic == ib else "long")
        c[k] += 1
        kinds[(k, role(ia, desig) + role(ib, desig) + role(ic, desig))] += 1
    return c, kinds
files = sys.argv[1:] or sorted(glob.glob(_DATA + '/logs/apmus_*s0.json'))
out = {}
for f in files:
    r = json.load(open(f)); mus = r["mus"]
    c, kinds = classify(mus)
    n = len(mus)
    out[f.split('/')[-1]] = {"n": n, "bridge": c["bridge"], "intra": c["intra"], "long": c["long"],
                             "top_kinds": [(k[0], k[1], v) for k, v in kinds.most_common(8)]}
    print(f.split('/')[-1][:70], n, dict(c), kinds.most_common(6))
json.dump(out, open(_DATA + '/logs/classify_certs.json', 'w'), indent=1)
