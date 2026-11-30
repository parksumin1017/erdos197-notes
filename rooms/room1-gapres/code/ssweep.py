"""Recompute the threshold S of every (cell, residue) proof whose state entry has S = '?'.
Re-runs the prover (configs: half+smart, half+old, base+old) and records S of the proof found.
Usage: python3 ssweep.py k K   -> ssweep_k.jsonl (resumable)"""
import sys, json, os, signal, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fanprove3, ladder3
k, K = int(sys.argv[1]), int(sys.argv[2])
HALF = {'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, -0.5, 0, 0.5, 1, 1.5, 2]}
BASE = {'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, 0, 1, 2]}
CONFIGS = [('half+smart', HALF, True), ('half+old', HALF, False), ('base+old', BASE, False)]
jobs = []
for pre, even in (('fanstate', False), ('fanstate_even', True)):
    for kk in (0, 1):
        for cell, proved, S in json.load(open(os.path.join(HERE, f'{pre}.{kk}')))['done']:
            if S == '?':
                for r in proved: jobs.append((tuple(cell), tuple(r), even))
jobs = sorted(set(jobs))[k::K]
outp = os.path.join(HERE, f'ssweep_{k}.jsonl'); done = set()
if os.path.exists(outp):
    for l in open(outp): done.add(json.dumps(json.loads(l)['job']))
class TO(Exception): pass
def hh(s, f): raise TO()
signal.signal(signal.SIGALRM, hh)
out = open(outp, 'a')
print('jobs', len(jobs), 'done', len(done), flush=True)
for cell, r, even in jobs:
    key = [list(cell), list(r), even]
    if json.dumps(key) in done: continue
    a, b, c, d, fr = cell; rec = {'job': key, 'S': None}
    for name, cfg, smart in CONFIGS:
        fanprove3.SEEDCFG.clear(); fanprove3.SEEDCFG.update(cfg); ladder3.SMART['on'] = smart
        try:
            signal.alarm(120)
            pr = fanprove3.run(*r, a, b, c, d, freeg=(fr is True), evenN=even, scale=200, freeq=(fr == 'q'))
            if pr[0]: rec = {'job': key, 'S': str(pr[1]), 'cfg': name}; break
        except TO: pass
        finally: signal.alarm(0)
    out.write(json.dumps(rec) + '\n'); out.flush()
print('DONE', flush=True)
