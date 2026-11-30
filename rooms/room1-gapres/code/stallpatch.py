"""Shrink the STALL residual: for the residues uncovered near (1/2, 0), prove free-g cells x in [0.47, 0.4999]."""
import sys, os, json, signal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fanprove3, ladder3
pre = sys.argv[1]; even = 'even' in pre
fanprove3.SEEDCFG.update({'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, -0.5, 0, 0.5, 1, 1.5, 2]})
P = json.load(open(f'exact_unc_{pre}.json'))
rs = sorted({tuple(r) for r, xb, yb in P if xb[0] > 0.4})
class TO(Exception): pass
def h(s, f): raise TO()
signal.signal(signal.SIGALRM, h)
out = open(f'asym_{pre}_0.jsonl', 'a')
for cell in ([0.47, 0.4999, 0.0, 0.011, True], [0.485, 0.4999, 0.0, 0.006, True]):
    proved = []; failed = []
    for r in rs:
        ok = False
        for sm in (True, False):
            ladder3.SMART['on'] = sm
            try:
                signal.alarm(90); ok = fanprove3.run(*r, *cell[:4], freeg=True, evenN=even, scale=200)[0]
            except TO: ok = False
            finally: signal.alarm(0)
            if ok: break
        (proved if ok else failed).append(list(r))
    out.write(json.dumps({'cell': cell, 'proved': proved}) + '\n'); out.flush()
    print(pre, cell, 'proved', len(proved), 'failed', failed, flush=True)
    rs = [tuple(r) for r in failed]
    if not rs: break
