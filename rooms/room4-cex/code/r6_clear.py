"""r6_clear.py -- Round 6, task 2: for rot8irr, per block O_h and per class r mod 4, the majority team's class-r
section holes (log-arcs lambda = log2 v - h of the class values NOT in the majority) and whether they stay clear of
lambda ≡ 0 by delta (bottom (2^h, 2^h·2^delta) and top (2^{h+1}·2^{-delta}, 2^{h+1}]).  Cell holes (arcs wider than 0.01) decide 'clear'; single skipped values (step-rule switches) are reported
separately (tiny_bottom).  Also the hole shape statistics
(number of arcs of width > 0.01, max width, total measure) that Conjecture W-H must cover.
usage: [KIND=rot8b] python3 r6_clear.py h_lo h_hi delta"""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
import r4_alt
from r6_anchor import arcs
hlo, hhi, delta = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
KIND = os.environ.get('KIND', 'rot8irr'); col = r4_alt.make(KIND, hhi + 2); q = 4; out = []
for h in range(hlo, hhi + 1):
    X = 'A' if h % 2 == 0 else 'B'; clear = []; shapes = []
    for r in range(q):
        sec = [v for v in range(2 ** h + 1, 2 ** (h + 1) + 1) if v % q == r]
        miss = [v for v in sec if col[v] != X]; ar = arcs(miss, h, q)
        big = [(a, b) for a, b in ar if b - a > 0.01]
        ok = not any(a < delta or b > 1 - delta for a, b in big)          # arcs wider than 0.01 only (cell holes)
        tiny_bottom = any(a < delta for a, b in ar if b - a <= 0.01)
        clear.append(ok); shapes.append((len(big), round(max([b - a for a, b in big], default=0), 3), round(sum(b - a for a, b in ar), 3)))
    row = dict(h=h, majority=X, clear_classes=[r for r in range(q) if clear[r]], shapes=shapes)
    out.append(row); print(row)
json.dump(out, open(os.path.join(LOGS, f'r6_clear_{KIND}_{hlo}_{hhi}_{delta}.json'), 'w'))
import collections
for X in 'AB':
    c = collections.Counter(r for row in out if row['majority'] == X for r in row['clear_classes'])
    print(X, 'clear counts per class over its majority blocks:', dict(c), ' blocks:', sum(1 for row in out if row['majority'] == X))
print('min #clear classes per block:', min(len(row['clear_classes']) for row in out))
print('max arcs, max width, max total:', max(s[0] for row in out for s in row['shapes']), max(s[1] for row in out for s in row['shapes']), max(s[2] for row in out for s in row['shapes']))
