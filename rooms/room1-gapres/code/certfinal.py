"""Round 4 sec.5: full (not sampled) certificate verification of every (cell, residue) proof that the R-FINAL
cover uses: the fanstate/fanstate_even state cells, the EXTRA cones (odd family), and the ADD_CELLS files
(asymfill, stallpatch, bandfix).  Same pipeline as certall.py: regenerate the proof with recording (certgen),
then the independent checker certcheck (re-derives every justification, rebuilds the CNF, checks the DRUP proof).
All jobs are certified at scale 200.  For cells whose original scale is unknown (a < 0.05), the cover checker
uses the intersection of the scale-200 and scale-1000 boxes, which lies inside the scale-200 box, so a scale-200
certificate covers what the cover checker counts.  Resumable, one JSON line per job; stops at the first REJECTED.
Usage: python3 certfinal.py k K   (shard k of K)   |   python3 certfinal.py count"""
import sys, json, time, signal, hashlib, os
os.environ['RUPC'] = '1'
ADD = {'fanstate': ['asym_fanstate_0.jsonl', 'stallpatch_fanstate.jsonl', 'bandfix_fanstate.jsonl'],
       'fanstate_even': ['asym_fanstate_even_0.jsonl', 'stallpatch_fanstate_even.jsonl', 'bandfix_fanstate_even.jsonl']}
EXTRA = [[0.27,0.35,0.01,0.10,False],[0.34,0.43,0.01,0.10,False],
         [0.0,0.09,0.01,0.06,False],[0.0,0.09,0.05,0.10,False],[0.0,0.09,0.09,0.14,False],[0.0,0.09,0.13,0.20,False],
         [0.16,0.25,0.0,0.011,True],[0.16,0.25,0.01,0.06,False],[0.16,0.25,0.09,0.14,False],[0.16,0.25,0.19,0.30,False],
         [0.24,0.33,0.09,0.14,False],[0.16,0.25,0.05,0.10,False],[0.16,0.25,0.13,0.20,False],[0.24,0.33,0.05,0.10,False],
         [0.0,0.09,0.29,0.40,False]]

def all_jobs():
    from fanadapt import RES_ALL
    jobs = set()
    def add(cell, res, even):
        key = (tuple(res), tuple(round(z, 9) for z in cell[:4]), cell[4], even)
        jobs.add(key)
    for prefix, even in (('fanstate', False), ('fanstate_even', True)):
        for k in (0, 1):
            for cell, proved, S in json.load(open(f'{prefix}.{k}'))['done']:
                for r in proved: add(cell, r, even)
        if not even:
            for c in EXTRA:
                for r in RES_ALL: add(c, r, even)
        for f in ADD[prefix]:
            if not os.path.exists(f): continue
            for l in open(f):
                d = json.loads(l)
                if 'cell' in d:
                    for r in d['proved']: add(d['cell'], r, even)
    return sorted(jobs, key=lambda j: (j[3], j[1], j[0], str(j[2])))

if __name__ == '__main__':
    jobs = all_jobs()
    if sys.argv[1] == 'count':
        print(len(jobs)); sys.exit()
    import fanprove3, ladder3, certgen
    from certcheck import check
    k, K = int(sys.argv[1]), int(sys.argv[2])
    HALF = {'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, -0.5, 0, 0.5, 1, 1.5, 2]}
    BASE = {'al': 8, 'be': [-1, -0.5, 0, 0.5, 1], 'ga': [-1, 0, 1, 2]}
    CONFIGS = [('half+smart', HALF, True), ('half+old', HALF, False), ('base+old', BASE, False)]
    jobs = jobs[k::K]
    outp = f'certfinal_{k}.jsonl'
    done = set()
    if os.path.exists(outp):
        for line in open(outp): done.add(json.dumps(json.loads(line)['job']))
    class TO(Exception): pass
    def hh(s, f): raise TO()
    signal.signal(signal.SIGALRM, hh)
    out = open(outp, 'a'); t0 = time.time(); n = 0
    print('jobs', len(jobs), 'already done', len(done), flush=True)
    for r, cell, fr, even in jobs:
        key = [list(r), list(cell), fr, even]
        if json.dumps(key) in done: continue
        res = {'job': key, 'status': 'NOTPROVED'}
        ts = time.time()
        for name, cfg, smart in CONFIGS:
            fanprove3.SEEDCFG.clear(); fanprove3.SEEDCFG.update(cfg); ladder3.SMART['on'] = smart
            try:
                signal.alarm(600)
                cert = certgen.make_cert(*r, *cell, freeg=(fr is True), evenN=even, scale=200,
                                         freeq=(fr == 'q'), gconst=(fr == 'gconst'))
                if cert is None: continue
                ok, errs, S = check(cert)
                h = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()[:16]
                res = {'job': key, 'status': 'OK' if ok else 'REJECTED', 'cfg': name, 'S': str(S),
                       'just': len(cert['just']), 'proof': len(cert['proof']), 'sha': h, 'errs': errs[:2]}
                break
            except TO:
                res = {'job': key, 'status': 'TIMEOUT', 'cfg': name}
            finally:
                signal.alarm(0)
        res['sec'] = round(time.time() - ts, 1)
        out.write(json.dumps(res) + '\n'); out.flush(); n += 1
        if res['status'] == 'REJECTED':
            print('REJECTED -> stop', json.dumps(res), flush=True); sys.exit(2)
        if n % 100 == 0: print(n, f'{time.time()-t0:.0f}s', flush=True)
    print('DONE', flush=True)
