"""Batch certification of every (cell, residue) proof added by the strip / whole-domain / patch runs, plus the
4 earlier timeouts. For each job: regenerate the proof with recording (cert3), then run the independent checker
(certcheck: re-derives every justification, rebuilds the CNF, checks the DRUP proof; RUP step in the C port
rupc, cross-validated against the Python checker). Configs tried in order: half-step seeds + smart selection,
half-step seeds + old selection, integer seeds + old selection. Resumable; one JSON line per job.
Usage: python3 certall.py k K"""
import sys, json, glob, time, signal, hashlib, os
os.environ['RUPC'] = '1'
import fanprove3, ladder3, certgen
from certcheck import check
k, K = int(sys.argv[1]), int(sys.argv[2])
HALF = {'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, -0.5, 0, 0.5, 1, 1.5, 2]}
BASE = {'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, 0, 1, 2]}
CONFIGS = [('half+smart', HALF, True), ('half+old', HALF, False), ('base+old', BASE, False)]
jobs = {}
for f in sorted(glob.glob('holefill_fanstate*.jsonl')):
    even = 'fanstate_even' in f
    for line in open(f):
        cell, proved, S = json.loads(line)
        for r in proved:
            jobs[(tuple(r), tuple(cell[:4]), bool(cell[4]), even)] = 200
OLD = [((3,1,5),(0.41200000000000003,0.446,0.0014999999999999996,0.011),False,True),
       ((1,7,1),(0.357,0.391,0.0014999999999999996,0.011),False,True),
       ((6,2,7),(0.386,0.42000000000000004,0.0,0.0095),True,True),
       ((5,1,5),(0.386,0.42000000000000004,0.0,0.0095),True,True)]
for j in OLD: jobs[j] = 200
jobs = sorted(jobs.items(), key=lambda kv: (kv[0][3], kv[0][1], kv[0][0]))[k::K]
outp = f'certall_{k}.jsonl'
done = set()
if os.path.exists(outp):
    for line in open(outp): done.add(json.dumps(json.loads(line)['job']))
class TO(Exception): pass
def hh(s, f): raise TO()
signal.signal(signal.SIGALRM, hh)
out = open(outp, 'a'); t0 = time.time(); n = 0
print('jobs', len(jobs), 'already done', len(done), flush=True)
for (r, cell, free, even), scale in jobs:
    key = [list(r), list(cell), free, even]
    if json.dumps(key) in done: continue
    res = {'job': key, 'status': 'NOTPROVED'}
    ts = time.time()
    for name, cfg, smart in CONFIGS:
        fanprove3.SEEDCFG.clear(); fanprove3.SEEDCFG.update(cfg); ladder3.SMART['on'] = smart
        try:
            signal.alarm(600)
            cert = certgen.make_cert(*r, *cell, freeg=free, evenN=even, scale=scale)
            if cert is None: continue
            ok, errs, S = check(cert)
            h = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()[:16]
            res = {'job': key, 'status': 'OK' if ok else 'REJECTED', 'cfg': name, 'S': str(S), 'claimedS': cert['S'],
                   'just': len(cert['just']), 'proof': len(cert['proof']), 'sha': h, 'errs': errs[:2]}
            break
        except TO:
            res = {'job': key, 'status': 'TIMEOUT', 'cfg': name}
        finally:
            signal.alarm(0)
    res['sec'] = round(time.time() - ts, 1)
    out.write(json.dumps(res) + '\n'); out.flush(); n += 1
    if n % 100 == 0: print(n, f'{time.time()-t0:.0f}s', flush=True)
print('DONE', flush=True)
