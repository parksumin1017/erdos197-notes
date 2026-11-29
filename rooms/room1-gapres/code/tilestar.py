"""Certified tiling of the extension D* \\ D (D* = {x >= 0, x + y < 0.51} minus COR).
Every proof is checked by the prover; every 50th job also gets a full certificate checked by the independent
checker (certcheck, RUP step in rupc). Output: holefill_<prefix>_star<k>.jsonl (cells with certified residues)
and certstar_<prefix>_<k>.jsonl (one record per job). Resumable. Usage: python3 tilestar.py <prefix> k K [part]
part: 'q' (free-q column x in [0, b)), 'diag' (strip 0.47 <= x + y < 0.51), 'corner' (free-g cells near x = 0.5)."""
import sys, json, time, signal, hashlib, os
os.environ['RUPC'] = '1'
import fanprove3, ladder3, certgen
from certcheck import check
prefix, k, K = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); part = sys.argv[4] if len(sys.argv) > 4 else 'all'
even = 'even' in prefix
RES = [(rM, rq, rg) for rM in range(8) for rq in range(8) for rg in (1, 3, 5, 7)]
HALF = {'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, -0.5, 0, 0.5, 1, 1.5, 2]}
BASE = {'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, 0, 1, 2]}
CONFIGS = [('half+smart', HALF, True), ('half+old', HALF, False), ('base+old', BASE, False)]
cells = []
if part in ('q', 'all'):
    y = 0.185
    while y < 0.515:
        cells.append([0.0, 0.003, round(y, 4), round(y + 0.05, 4), 'q']); y += 0.045
if part in ('diag', 'all'):
    x = 0.0
    while x < 0.45:
        ylo = max(0.0095, 0.465 - x - 0.025); yhi = 0.515 - x
        cells.append([round(x, 4), round(x + 0.025, 4), round(ylo, 4), round(yhi, 4), False]); x += 0.02
if part in ('corner', 'all'):
    for x in (0.44, 0.46, 0.48):
        cells.append([x, round(x + 0.035, 4), 0.0, 0.011, True])
        cells.append([x, round(x + 0.035, 4), 0.0095, round(0.515 - x, 4), False])
jobs = [(tuple(c), r) for c in cells for r in RES][k::K]
outp = f'certstar_{prefix}_{k}.jsonl'; done = set()
if os.path.exists(outp):
    for line in open(outp): done.add(json.dumps(json.loads(line)['job']))
class TO(Exception): pass
def hh(s, f): raise TO()
signal.signal(signal.SIGALRM, hh)
out = open(outp, 'a'); cellout = open(f'holefill_{prefix}_star{k}.jsonl', 'a')
print('jobs', len(jobs), 'done', len(done), flush=True)
n = 0; t0 = time.time(); CERT_EVERY = 50
for cell, r in jobs:
    key = [list(cell), list(r)]
    if json.dumps(key) in done: continue
    a, b, c, d, fr = cell
    res = {'job': key, 'status': 'NOTPROVED'}; ts = time.time()
    for name, cfg, smart in CONFIGS:
        fanprove3.SEEDCFG.clear(); fanprove3.SEEDCFG.update(cfg); ladder3.SMART['on'] = smart
        try:
            signal.alarm(150)
            if n % CERT_EVERY == 0:   # sampled: full certificate + independent check
                cert = certgen.make_cert(*r, a, b, c, d, freeg=(fr is True), evenN=even, scale=200, freeq=(fr == 'q'))
                if cert is None: continue
                ok, errs, S = check(cert)
                res = {'job': key, 'status': 'OK' if ok else 'REJECTED', 'cfg': name, 'S': str(S), 'cert': True,
                       'sha': hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()[:16]}
            else:
                pr = fanprove3.run(*r, a, b, c, d, freeg=(fr is True), evenN=even, scale=200, freeq=(fr == 'q'))
                if not pr[0]: continue
                res = {'job': key, 'status': 'OK', 'cfg': name, 'S': str(pr[1]), 'cert': False}
            break
        except TO:
            res = {'job': key, 'status': 'TIMEOUT', 'cfg': name}
        finally:
            signal.alarm(0)
    res['sec'] = round(time.time() - ts, 1)
    out.write(json.dumps(res) + '\n'); out.flush()
    if res['status'] == 'OK': cellout.write(json.dumps([list(cell), [list(r)], '?']) + '\n'); cellout.flush()
    n += 1
    if n % 100 == 0: print(n, f'{time.time()-t0:.0f}s', flush=True)
print('DONE', flush=True)
