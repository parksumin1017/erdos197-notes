"""chart_wh.py -- Round 6, task 1: the finite landscape of Conjecture W-H at chart level.
Instance: reflector set R (small non-negative integers, placed first), window (N, 2N+e] minus holes; holes are
log-arcs of the window: x is removed iff (log2(x/N) - phi) mod 1 < w for some hole (phi, w).  Exact SAT: total order,
no monotone 3-AP among R ∪ window, R before every window value.
Equivalent ThFG form (room 3 R27): a = x - N in [1, L], L = N + e; every reflector z gives fan units
(2a + (N - z)) before a whenever both are present; plus all 3-APs inside the window.
usage: python3 chart_wh.py scan N   (runs the pre-registered grid, appends to logs/chart_wh.jsonl)"""
import sys, os, json, math, time, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
from r5_mus import build

RSETS = {'A2': (0, 1), 'B2': (0, 3), 'C2': (0, 2), 'A3': (0, 1, 3), 'B3': (0, 3, 5), 'A4': (0, 3, 5, 6),
         'A5': (0, 1, 3, 4, 7), 'A7': (0, 1, 2, 3, 5, 6, 8)}


def window(N, e, holes):
    out = []
    for x in range(N + 1, 2 * N + e + 1):
        l = math.log2(x / N)
        if any(((l - p) % 1.0) < w for p, w in holes): continue
        out.append(x)
    return out


def run(Rname, N, e, holes, tag):
    R = list(RSETS[Rname]) if isinstance(Rname, str) else list(Rname)
    W = window(N, e, holes); t0 = time.time(); s, groups = build(W, R); sat = s.solve(assumptions=list(groups))
    row = dict(exp='chart_wh', R=Rname if isinstance(Rname, str) else list(Rname), N=N, e=e, holes=holes, tag=tag,
               n=len(W), result='SAT' if sat else 'UNSAT', secs=round(time.time() - t0, 2))
    open(os.path.join(LOGS, 'chart_wh.jsonl'), 'a').write(json.dumps(row) + '\n'); return row


if __name__ == '__main__':
    mode, N = sys.argv[1], int(sys.argv[2]); which = sys.argv[3].split(',') if len(sys.argv) > 3 else list(RSETS)
    if mode == 'fine':                       # 32 phases, e = 8, one hole 1/8 and two holes 1/8 apart 1/2
        for Rn in which:
            for k in range(32):
                run(Rn, N, 8, [(k / 32, 1 / 8)], 'fine one w=1/8')
                run(Rn, N, 8, [(k / 32, 1 / 8), ((k / 32 + 0.5) % 1, 1 / 8)], 'fine two w=1/8 apart 1/2')
            print(Rn, 'fine done', flush=True)
        sys.exit()
    if mode == 'shift':                      # no holes: reflector pair (z, z+1), window (N, 2N+e]; boundary in e vs z
        for z in (0, 2, 4, 6, 8, 10, 12):
            for e in range(-12, 9):
                run((z, z + 1), N, e, [], f'shift z={z}')
        sys.exit()
    for Rn in which:
        for e in (0, 8):
            run(Rn, N, e, [], 'none')
            for w in (1 / 16, 1 / 8, 1 / 4):
                for k in range(16): run(Rn, N, e, [(k / 16, w)], f'one w={w}')
            for k in range(16): run(Rn, N, e, [(k / 16, 1 / 8), ((k / 16 + 0.5) % 1, 1 / 8)], 'two w=1/8 apart 1/2')
        print(Rn, 'done', flush=True)
