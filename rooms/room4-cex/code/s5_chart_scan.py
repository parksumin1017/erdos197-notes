"""s5_chart_scan.py -- Round 4, task 1 (structure check only, finite data): in Kasel's S5 / alternating-corner
witnesses (A given, B = complement in [1, hor]), (i) per dyadic block O_t: minority team and whether the minority
is a single residue class mod 4 (lattice) or how many mod-4 classes it meets; (ii) chart windows: team X, modulus
d <= 16, class c, anchor pair a, a+d in X with a+d <= 64 (initial segment), and a run of consecutive class-c
elements of X containing {a + d i : M <= i <= 2M+6} with M >= 8 (Lopez Theorem I / main chart_lemma Remark).
Reports, per team, the number of (d, c, anchor) with a window and the heights of the windows.
usage: python3 s5_chart_scan.py witness.json"""
import sys, os, json, math, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
f = sys.argv[1]; W = json.load(open(f)); hor = W['hor']; A = set(W['A'])
col = {v: ('A' if v in A else 'B') for v in range(1, hor + 1)}
blocks = []
for t in range(2, int(math.log2(hor))):
    vals = range(2 ** t + 1, 2 ** (t + 1) + 1); nA = sum(col[v] == 'A' for v in vals)
    mino = 'A' if nA < 2 ** t / 2 else 'B'; mv = [v for v in vals if col[v] == mino]
    cls = sorted({v % 4 for v in mv}); full = [c for c in cls if all(col[v] == mino for v in vals if v % 4 == c)]
    blocks.append(dict(t=t, minority=mino, dens=round(len(mv) / 2 ** t, 3), classes_mod4=cls, full_classes=full))
wins = collections.defaultdict(list)
for X in 'AB':
    for d in range(1, 17):
        for c in range(d):
            cl = [v for v in range(c if c else d, hor + 1, d)]
            inX = [col[v] == X for v in cl]
            anchors = [cl[i] for i in range(len(cl) - 1) if inX[i] and inX[i + 1] and cl[i + 1] <= 64]
            if not anchors: continue
            # maximal runs of X inside the class
            runs = []; i = 0
            while i < len(cl):
                if inX[i]:
                    j = i
                    while j + 1 < len(cl) and inX[j + 1]: j += 1
                    runs.append((cl[i], cl[j])); i = j + 1
                else: i += 1
            for a in anchors:
                for (u0, u1) in runs:
                    M = max(8, -(-(u0 - a) // d)); top = (u1 - a) // d
                    if top >= 2 * M + 6:
                        wins[X].append(dict(d=d, c=c, a=a, M=M, lo=a + d * M, hi=a + d * (2 * M + 6), run=(u0, u1)))
# long runs with ANY anchor: for each team, the class runs (d <= 16) of ratio >= 2 starting above 64,
# and how many W0 windows (distinct M, anchor = the run's own first two elements) fit in them
longruns = collections.defaultdict(list)
for X in 'AB':
    for d in range(1, 17):
        for c in range(d):
            cl = [v for v in range(c if c else d, hor + 1, d)]; i = 0
            while i < len(cl):
                if col[cl[i]] == X:
                    j = i
                    while j + 1 < len(cl) and col[cl[j + 1]] == X: j += 1
                    u0, u1 = cl[i], cl[j]
                    if u0 >= 64 and u1 >= 2 * u0:
                        a = u0; nwin = sum(1 for M in range(8, (u1 - a) // d + 1) if (u1 - a) // d >= 2 * M + 6)
                        longruns[X].append(dict(d=d, c=c, run=(u0, u1), ratio=round(u1 / u0, 2), windows_with_own_anchor=nwin))
                    i = j + 1
                else: i += 1
out = dict(file=os.path.basename(f), hor=hor, blocks=blocks,
           longruns={X: sorted(v, key=lambda r: -r['ratio'])[:4] for X, v in longruns.items()},
           n_longruns={X: len(v) for X, v in longruns.items()},
           windows={X: dict(count=len(v), max_lo=max([w['lo'] for w in v], default=None),
                            by_d=dict(collections.Counter(w['d'] for w in v)),
                            highest=sorted(v, key=lambda w: -w['lo'])[:3]) for X, v in wins.items()})
print(json.dumps({k: v for k, v in out.items() if k != 'blocks'}, indent=0)[:2500])
for b in blocks: print(b)
open(os.path.join(LOGS, 's5_chart_scan.jsonl'), 'a').write(json.dumps(out) + '\n')
