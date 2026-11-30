"""Certificate generator for parametric ODD-KILL cone proofs (fan theory).
Writes one gzipped JSON certificate per (cell, residue) with: region (rays, free), window, anchors, named
points, variable naming, rule justifications, transitivity instances, DRUP proof, claimed threshold."""
import sys, json, gzip, time
import fanprove3, cert3

def make_cert(rM, rq, rg, a, b, c, d, freeg=False, evenN=False, scale=100, freeq=False, gconst=False):
    rec = {'just': [], 'trans': []}
    box = {}
    def patched(reg, W, anchors, pts, max_iter=20000):
        box['reg'] = reg; box['W'] = W; box['anchors'] = anchors
        return cert3.prove3(reg, W, anchors, pts, max_iter=max_iter, record=rec)
    old = fanprove3.prove3; fanprove3.prove3 = patched
    try:
        ok, S, n, st, t = fanprove3.run(rM, rq, rg, a, b, c, d, freeg=freeg, evenN=evenN, scale=scale, freeq=freeq, gconst=gconst)
    finally:
        fanprove3.prove3 = old
    if not ok: return None
    reg = box['reg']
    return {'params': {'rM': rM, 'rq': rq, 'rg': rg, 'cone': [a, b, c, d], 'freeg': freeg, 'freeq': freeq, 'gconst': gconst, 'evenN': evenN, 'scale': scale},
            'rays': reg.rays, 'free': sorted(reg.free), 'W': box['W'], 'anchors': box['anchors'],
            'pts': rec['pts'], 'V': rec['V'], 'just': rec['just'], 'trans': rec['trans'],
            'proof': rec['proof'], 'S': str(rec['S']),
            'bound': (list(__import__('boundedregion').BOUND['u']) if 'boundedregion' in sys.modules and __import__('boundedregion').BOUND['u'] else None)}

if __name__ == '__main__':
    out = sys.argv[1]; args = json.loads(sys.argv[2])
    t0 = time.time(); cert = make_cert(*args['res'], *args['cone'], freeg=args.get('free', False),
                                      evenN=args.get('even', False), scale=args.get('scale', 100))
    if cert is None: print('not proved'); sys.exit(1)
    with gzip.open(out, 'wt') as f: json.dump(cert, f)
    print(f'certificate {out}: pts={len(cert["pts"])} just={len(cert["just"])} trans={len(cert["trans"])} '
          f'proof lines={len(cert["proof"])} S={cert["S"]} ({time.time()-t0:.1f}s)')
