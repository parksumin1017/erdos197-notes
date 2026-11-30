"""chart_wh2.py -- Round 6: two extra W-H probes at N = 256, e = 8.
 (1) one hole of log-width 1/4 at phi = k/16 for R = A2 {0,1} and A4 {0,3,5,6};
 (2) 24 random configurations of 3 holes of width 1/8 (seed 6), each hole kept inside [delta, 1-delta-w], delta = 1/32,
     R = A2 and the pair (8, 9) with e = 0.
usage: python3 chart_wh2.py"""
import random, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from chart_wh import run
for Rn in ('A2', 'A4'):
    for k in range(16): print(run(Rn, 256, 8, [(k / 16, 0.25)], 'N256 one w=1/4')['result'][0], end='', flush=True)
    print(' ', Rn, 'w=1/4')
rng = random.Random(6); d = 1 / 32
for i in range(24):
    holes = [(round(rng.uniform(d, 1 - d - 0.125), 4), 0.125) for _ in range(3)]
    a = run('A2', 256, 8, holes, 'N256 three random w=1/8 clear')['result'][0]
    b = run((8, 9), 256, 0, holes, 'N256 three random w=1/8 clear, pair (8,9) e=0')['result'][0]
    print(i, holes, a, b, flush=True)
