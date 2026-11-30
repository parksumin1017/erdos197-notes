"""g = 1 segment (the 3rd room's Lemma W0 = ThFG(q = N-1, p = N; L)): q/L in [0.32, 0.47), g = 1.
Cover by g-constant cones (w = 0, r_g = 1: two rays (s, 2s a, 0), (s, 2s b, 0)), all 64 residues (r_M, r_q) per
family, EVERY proof with a full certificate checked by the independent checker (RUP step in rupc).
Usage: python3 segcert.py k K -> segcert_k.jsonl"""
import sys, os, json, time, signal, hashlib, gzip
os.environ['RUPC'] = '1'
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import fanprove3, ladder3, certgen
from certcheck import check
k, K = int(sys.argv[1]), int(sys.argv[2])
CELLS = [(0.31, 0.34), (0.335, 0.365), (0.36, 0.39), (0.385, 0.415), (0.41, 0.44), (0.435, 0.465), (0.46, 0.49)]
HALF = {'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, -0.5, 0, 0.5, 1, 1.5, 2]}
BASE = {'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, 0, 1, 2]}
CONFIGS = [('half+smart', HALF, True), ('half+old', HALF, False), ('base+old', BASE, False)]
jobs = [(c, (rM, rq, 1), ev) for ev in (False, True) for c in CELLS for rM in range(8) for rq in range(8)][k::K]
outp = os.path.join(HERE, f'segcert_{k}.jsonl'); done = set()
if os.path.exists(outp):
    for l in open(outp): done.add(json.dumps(json.loads(l)['job']))
os.makedirs(os.path.join(HERE, 'segcerts'), exist_ok=True)
class TO(Exception): pass
def hh(s, f): raise TO()
signal.signal(signal.SIGALRM, hh)
out = open(outp, 'a'); print('jobs', len(jobs), 'done', len(done), flush=True)
for c, r, ev in jobs:
    key = [list(c), list(r), ev]
    if json.dumps(key) in done: continue
    rec = {'job': key, 'status': 'NOTPROVED'}; t0 = time.time()
    for name, cfg, smart in CONFIGS:
        fanprove3.SEEDCFG.clear(); fanprove3.SEEDCFG.update(cfg); ladder3.SMART['on'] = smart
        try:
            signal.alarm(600)
            cert = certgen.make_cert(*r, c[0], c[1], 0, 0, evenN=ev, scale=200, gconst=True)
            if cert is None: continue
            ok, errs, S = check(cert)
            blob = json.dumps(cert, sort_keys=True).encode()
            fn = f"seg_{'even' if ev else 'odd'}_{c[0]}_{c[1]}_{r[0]}{r[1]}{r[2]}.json.gz"
            with gzip.open(os.path.join(HERE, 'segcerts', fn), 'wb') as f: f.write(blob)
            rec = {'job': key, 'status': 'OK' if ok else 'REJECTED', 'cfg': name, 'S': str(S), 'claimedS': cert['S'],
                   'sha256': hashlib.sha256(blob).hexdigest(), 'file': fn, 'errs': errs[:2]}
            break
        except TO: rec = {'job': key, 'status': 'TIMEOUT', 'cfg': name}
        finally: signal.alarm(0)
    rec['sec'] = round(time.time() - t0, 1)
    out.write(json.dumps(rec) + '\n'); out.flush()
print('DONE', flush=True)
