"""e23: verify every arithmetic claim of the hand proof of CASE34-SWITCH(20) (NOTES §13.5) on the exhaustive
enumeration of (S0, R) used in e21."""
import json, sys
sys.argv = ['x', '20', '34']
from e21_case34_brute import seqs
L = 20; c = 10
res = {}
for order, fix, claim_pair, claim_other in (
        ('34', {10: 1, 11: 0, 12: 0, 13: 1, 14: 0, 15: 0, 16: 0, 17: 1}, range(32, 41), range(36, 40)),
        ('43', {10: 1, 11: 0, 12: 0, 13: 0, 14: 1, 15: 0, 16: 0, 17: 1}, range(26, 41), range(37, 41))):
    bad = 0; n = 0
    for S0 in seqs(L, fix):
        A = set(range(L)) - set(S0)
        for R in seqs(L):
            Ap = A - set(R)
            Y = {2 * f + fp for f in Ap for fp in A}
            ok = set(claim_pair) <= Y or set(claim_other) <= Y
            n += 1; bad += (not ok)
    res[order] = dict(cases=n, failures=bad)
print(json.dumps(res)); open('data/e23_check_handproof.json', 'w').write(json.dumps(res))
