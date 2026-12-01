"""r20_wh_followup.py -- Round 20 follow-up to the E3 corner SAT of W-H(8,20,0.03,0.13,0.36) at N = 256:
interior points of the box (clearance 0.035 / 0.04), larger N, and the z-threshold, all with two holes at the bottom
and the top.  Same decider and instance as r20_wh_sat.py.  usage: python3 r20_wh_followup.py [procs]"""
import sys, os, json
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from r20_wh_sat import job, LOG
J = []
for d in (0.03, 0.035, 0.04, 0.05):
    hs = [(d, 0.13), (1 - d - 0.13, 0.13)]
    for N in (256, 512):
        for z in (8, 11, 14, 17, 20):
            J.append(dict(kind='corner', name=f'F clear {d}', N=N, z=z, holes=hs))
for N in (768, 1024):
    J.append(dict(kind='corner', name='F clear 0.03', N=N, z=20, holes=[(0.03, 0.13), (0.84, 0.13)]))
if __name__ == '__main__':
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 2) as P:
        for row in P.imap_unordered(job, J):
            print(json.dumps(row), flush=True); open(LOG, 'a').write(json.dumps(row) + '\n')
