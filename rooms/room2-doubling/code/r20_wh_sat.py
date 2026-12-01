"""r20_wh_sat.py -- Round 20: exact SAT checks for the review of room 4's W-H / rot8b (room4-cex d52282d).
Decider: room 2's own r18_decide.decide (order variables, every 3-AP, early set first, lazy transitivity; SAT orders
re-checked by check_order).  Job groups:
  actual   rot8b's actual majority class-r sections mod 4 at heights h, anchors p, p+4 (z = (p-r)/4: smallest z >= 8
           with both in X) placed first;  expected (room 4): UNSAT iff the class is clear
  transfer the actual chart holes of W-H-applicable rot8b sections (r20_wh_geom.json, h >= 12), put on the W-H
           instance (N, 2N] at N = 256 / 512 with reflector pair (z, z+1)
  corner   W-H(8,20,0.03,0.13,0.36) at the corners of its hypothesis box, R45(iv)'s failing configuration reduced to
           its admissible two-hole subsets, a z-scan 8..20, non-power-of-two N, and probes just OUTSIDE the box
           (to see which hypotheses are load-bearing)
W-H instance: window x in (N, 2N], x removed iff alpha <= log2(x/N) < alpha + w for a hole (alpha, w).
usage: python3 r20_wh_sat.py ROOM4_CODE_DIR group[,group] [procs]"""
import sys, os, json, math, time
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
LOG = os.path.join(HERE, '..', 'data', 'r20_wh_sat.jsonl')


def wh_window(N, holes):
    return [x for x in range(N + 1, 2 * N + 1) if not any(a <= math.log2(x / N) < a + w for a, w in holes)]


def job(spec):
    import r18_decide as D
    t0 = time.time()
    if spec['kind'] == 'actual':
        import r20_rot8b
        col = r20_rot8b.rot8b(spec['h'] + 2); h, r, X = spec['h'], spec['r'], spec['X']
        z = next(z for z in range(8, 64) if col[4 * z + r] == X and col[4 * z + r + 4] == X)
        E = [4 * z + r, 4 * z + r + 4]
        W = [v for v in range(2 ** h + 1, 2 ** (h + 1) + 1) if v % 4 == r and col[v] == X]
        spec = dict(spec, z=z)
    else:
        z = spec['z']; E = [z, z + 1]; W = wh_window(spec['N'], spec['holes'])
    out = D.decide(W, E, return_order=True)
    row = dict(spec, n=len(W), verdict=out['verdict'], secs=round(time.time() - t0, 1))
    if out['verdict'] == 'SAT':
        ok, why = D.check_order(out['order'], E, W); row['order_check'] = 'ok' if ok else why
    return row


def jobs(groups, R4):
    J = []
    if 'actual' in groups:
        geom = json.load(open(os.path.join(HERE, '..', 'data', 'r20_wh_geom.json')))
        for c in geom['chart']:
            if c['h'] <= 11:
                J.append(dict(kind='actual', h=c['h'], r=c['r'], X=c['X'], room4_clear=c['room4_clear'], WH_applicable=c['WH_applicable']))
    if 'transfer' in groups:
        geom = json.load(open(os.path.join(HERE, '..', 'data', 'r20_wh_geom.json')))
        for c in geom['chart']:
            if c['h'] >= 12 and c['WH_applicable']:
                hs = [tuple(x) for x in c['holes']]
                for z in (8, 20): J.append(dict(kind='transfer', src=f"h{c['h']}r{c['r']}", N=256, z=z, holes=hs))
                if c['h'] >= 17: J.append(dict(kind='transfer', src=f"h{c['h']}r{c['r']}", N=512, z=8, holes=hs))
    if 'corner' in groups:
        box = {'E1 bottom+gap': [(0.03, 0.13), (0.52, 0.13)], 'E2 top+gap': [(0.35, 0.13), (0.84, 0.13)],
               'E3 bottom+top': [(0.03, 0.13), (0.84, 0.13)], 'E4 one bottom': [(0.03, 0.13)], 'E5 one top': [(0.84, 0.13)],
               'E6 top end 0.93': [(0.30, 0.13), (0.80, 0.13)],
               'R45iv#10 sub {1,3}': [(0.2678, 0.125), (0.8042, 0.125)],
               'R45iv#7 sub {1,3}': [(0.3039, 0.125), (0.7172, 0.125)]}   # last one has gap 0.288 < 0.36: OUTSIDE
        for name, hs in box.items():
            for N in (256, 512):
                for z in ((8, 14, 20) if N == 256 else (8,)):
                    J.append(dict(kind='corner', name=name, N=N, z=z, holes=hs))
        for z in range(9, 20):
            if z != 14: J.append(dict(kind='corner', name='E1 z-scan', N=256, z=z, holes=box['E1 bottom+gap']))
        for N in (255, 300, 383, 457):
            J.append(dict(kind='corner', name='E3 odd N', N=N, z=8, holes=box['E3 bottom+top']))
        outside = {'O1 bottom 0.01': [(0.01, 0.13), (0.50, 0.13)], 'O2 bottom 0.0': [(0.0, 0.13), (0.50, 0.13)],
                   'O3 top end 0.99': [(0.37, 0.13), (0.86, 0.13)], 'O4 top end 1.0': [(0.37, 0.13), (0.87, 0.13)],
                   'O5 gap 0.25': [(0.20, 0.13), (0.58, 0.13)], 'O6 gap 0.12': [(0.20, 0.13), (0.45, 0.13)],
                   'O7 width 0.20': [(0.10, 0.20), (0.66, 0.20)], 'O8 width 0.26 one': [(0.40, 0.26)],
                   'O9 three holes': [(0.05, 0.10), (0.40, 0.10), (0.75, 0.10)]}
        for name, hs in outside.items():
            for z in (8, 20): J.append(dict(kind='corner', name=name, N=256, z=z, holes=hs))
    return J


if __name__ == '__main__':
    R4, groups = sys.argv[1], sys.argv[2].split(','); procs = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    J = jobs(groups, R4); print(len(J), 'jobs', flush=True)
    with Pool(procs) as P:
        for row in P.imap_unordered(job, J):
            print(json.dumps(row), flush=True); open(LOG, 'a').write(json.dumps(row) + '\n')
