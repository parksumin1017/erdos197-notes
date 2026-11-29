"""Patch exact-coverage seams: for each patch cell, run the residues having an uncovered elementary piece whose
representative point lies inside the patch (from exact_unc_<prefix>.json). Output holefill_<prefix>_patch.jsonl."""
import sys, json, signal
import fanprove3, ladder3
fanprove3.SEEDCFG.update({'al':8,'be':[-1,-0.5,0,0.5,1],'ga':[-1,-0.5,0,0.5,1,1.5,2]})
prefix = sys.argv[1]; patches = json.loads(sys.argv[2]); even = 'even' in prefix
P = json.load(open(f'exact_unc_{prefix}.json'))
class TO(Exception): pass
def hh(s, f): raise TO()
signal.signal(signal.SIGALRM, hh)
out = open(f'holefill_{prefix}_patch{sys.argv[3] if len(sys.argv)>3 else ""}.jsonl', 'a')
for a, b, c, d, free in patches:
    rs = set()
    for r, xb, yb in P:
        x = (xb[0] + xb[1]) / 2; y = (yb[0] + yb[1]) / 2
        if a < x < b and ((free and 0 <= y < d) or (c < y < d)): rs.add(tuple(r))
    proved = []; failed = []
    for r in sorted(rs):
        ok = False
        for smart in (True, False):
            ladder3.SMART['on'] = smart
            try:
                signal.alarm(60); ok = fanprove3.run(*r, a, b, c, d, freeg=free, evenN=even, scale=200)[0]
            except TO: ok = False
            finally: signal.alarm(0)
            if ok: break
        (proved if ok else failed).append(list(r))
    out.write(json.dumps([[a, b, c, d, free], proved, '?']) + '\n'); out.flush()
    print([a, b, c, d, free], len(proved), 'failed', failed, flush=True)
