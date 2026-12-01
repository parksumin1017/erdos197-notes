"""theta_mus.py -- Round 7, task 1c: compare the exact MUS of (A) a θ class-0 UNSAT window (N = 128, (N, 3N],
rho = 1/16) with (B) a W-H instance (pair (8, 9), N = 256, window (N, 2N] minus two holes of width 1/8 at
lambda 0.08 and 0.63).  For each MUS: number of APs, bridges (APs with an endpoint among the reflectors) split by
the octave of the middle point and of the image, internal APs by octave span, and the doubling depth
(longest chain x -> 2x - z inside the MUS).
usage: python3 theta_mus.py"""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
from r5_mus import build, mus
from theta_wh import cls, L
from chart_wh import window as whwin
import collections


def analyse(name, W, R, N):
    s, g = build(W, R); assert not s.solve(assumptions=list(g)); core = mus(s, g)
    aps = [g[x][1] for x in core if g[x][0] == 'ap']; Rs = set(R)
    oct_ = lambda x: int(math.floor(math.log2(x / N))) if x > N else -1
    bridges = [a for a in aps if a[0] in Rs]; internal = [a for a in aps if a[0] not in Rs]
    br = collections.Counter((oct_(a[1]), oct_(a[2])) for a in bridges)
    it = collections.Counter(oct_(a[2]) - oct_(a[0]) for a in internal)
    # doubling depth: graph x -> y for bridges (z, x, y): y = 2x - z
    nxt = collections.defaultdict(list)
    for z, x, y in bridges: nxt[x].append(y)
    memo = {}
    def depth(x):
        if x not in memo: memo[x] = 1 + max((depth(y) for y in nxt.get(x, [])), default=0)
        return memo[x]
    d = max((depth(x) for x in list(nxt)), default=0)
    pts = sorted({p for a in aps for p in a if p not in Rs})
    row = dict(case=name, mus_aps=len(aps), bridges=len(bridges), internal=len(internal),
               bridge_octaves={str(k): v for k, v in sorted(br.items())}, internal_octave_span={str(k): v for k, v in sorted(it.items())},
               doubling_depth=d, points=len(pts), span=(pts[0], pts[-1]), span_log2=round(math.log2(pts[-1] / pts[0]), 3))
    print(json.dumps(row)); open(os.path.join(LOGS, 'theta_mus.jsonl'), 'a').write(json.dumps(row) + '\n')


N = 128; rho = 1 / 16
WA = [x for x in range(N + 1, 3 * N + 1) if cls((math.log2(x / N) / L + rho) % 1.0) == 0]
analyse('theta class0 N=128 (N,3N] rho=1/16, R={0,1}', WA, [0, 1], N)
WB = whwin(256, 0, [(0.08, 0.125), (0.63, 0.125)])
analyse('W-H pair (8,9) N=256 (N,2N] holes 0.08,0.63 w=1/8', WB, [8, 9], 256)
