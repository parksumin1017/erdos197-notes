"""e19: constructive check of Lemma RUN4 / Theorem B (NOTES §12).

Setting: dyadic blocks O_t = (2^t, 2^{t+1}]; team T is the majority in blocks of one parity and the minority in the
other (alternating).  S_t := the other team's values in a T-majority block (assumed gap >= 3).
Lemma RUN4: let O_s be a T-majority block whose T-part A = O_s \\ S_s contains 4 consecutive integers, and put F := A.
For a T-minority value u in O_t (t large, u not near the bottom of its block), let R_u := {f ∈ F : 2u − f ∈ S_{t+1}}
(gap >= 3) and A' := F \\ R_u.  Then A' contains c, c+1, and 2c + (F ∪ (F+2)) ⊇ 2c + [2^s + 3, 2^{s+1}], so the
two-step targets {4u − 2f − f' : f ∈ A', f' ∈ F} contain an interval of length 2^s − 2.  If that interval meets
T ∩ O_{t+2}, u has a two-step successor v = 2(2u − f) − f' in T ∩ O_{t+2}, and iterating gives an orbit with
reflectors from the finite set F.
This script builds that orbit literally on a finite coloring and verifies every step and every claim of the proof
(consecutive pair present, interval covered, w ∈ T, v ∈ T).
usage: python3 -I e19_run4_orbit.py source(rand|altw|lat3|witness:<file>) [M0 K seed]"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def blk(v): return v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2

src = sys.argv[1]
if src.startswith('witness:'):
    d = json.load(open(src.split(':', 1)[1])); hor = d['hor']; Aset = set(d['A'])
    col = {v: ('A' if v in Aset else 'B') for v in range(1, hor + 1)}
else:
    from lpcore import make_coloring
    M0, K, seed = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    col = make_coloring(M0, K, 1 / 3 if src != 'altw' else 0.3, src, seed, 1); hor = M0 * 2 ** K
tmax = blk(hor)
def team_blocks(T):
    maj, mino = [], []
    for t in range(3, tmax + 1):
        vals = range(2 ** t + 1, 2 ** (t + 1) + 1)
        n = sum(1 for v in vals if col.get(v) == T)
        (maj if n > 2 ** t / 2 else mino).append(t)
    return maj, mino
def run4(T, s):
    run = 0
    for v in range(2 ** s + 1, 2 ** (s + 1) + 1):
        run = run + 1 if col.get(v) == T else 0
        if run >= 4: return v - 3
    return None
def gap3_ok(T, s):
    S = [v for v in range(2 ** s + 1, 2 ** (s + 1) + 1) if col.get(v) != T]
    return all(b - a >= 3 for a, b in zip(S, S[1:]))
row = dict(exp='e19', source=src, hor=hor, teams={})
for T in 'AB':
    maj, mino = team_blocks(T)
    cands = [s for s in maj if gap3_ok(T, s) and run4(T, s) is not None]
    rec = dict(majority_blocks=maj, minority_blocks=mino, run4_blocks=cands)
    if not cands:
        rec['verdict'] = 'no T-majority block with a 4-run and gap-3 complement: RUN4 not applicable'
        row['teams'][T] = rec; continue
    s = cands[0]; F = [v for v in range(2 ** s + 1, 2 ** (s + 1) + 1) if col.get(v) == T]; Fs = set(F)
    # seed: a T-minority value in a minority block t0 with 2^t0 >> 2^s, relative position ~ 3/4
    starts = [t for t in mino if t >= s + 4]
    if not starts:
        rec['verdict'] = 'horizon too short above the reflector block'; row['teams'][T] = rec; continue
    t0 = starts[0]
    u = next(v for v in range(2 ** t0 + 3 * 2 ** t0 // 4, 2 ** (t0 + 1)) if col.get(v) == T)
    orbit = [u]; ok = True; checks = []
    while True:
        t = blk(u)
        if t + 2 > tmax: break
        R = {f for f in F if col.get(2 * u - f) != T}           # f with 2u-f in the other team (S_{t+1})
        Ap = [f for f in F if f not in R]
        pair = next((c for c in Ap if c + 1 in set(Ap)), None)
        if pair is None: ok = False; checks.append(('no consecutive pair', u)); break
        # interval claim: 2c + (F ∪ (F+2)) contains 2c + [2^s+3, 2^{s+1}]
        cover = set(2 * pair + f for f in F) | set(2 * pair + 2 + f for f in F)
        interval_ok = all(2 * pair + n in cover for n in range(2 ** s + 3, 2 ** (s + 1) + 1))
        # find a two-step successor v = 4u - 2f - f' in T, f ∈ A', f' ∈ F
        v = None
        for f in Ap:
            w = 2 * u - f
            if col.get(w) != T: continue
            for fp in F:
                cand = 2 * w - fp
                if blk(cand) == t + 2 and col.get(cand) == T:
                    v = (f, w, fp, cand); break
            if v: break
        checks.append(dict(u=u, consecutive_pair=pair, interval_claim=interval_ok, successor=v is not None))
        if v is None or not interval_ok: ok = False; break
        u = v[3]; orbit.append(u)
    rec.update(reflector_block=s, nF=len(F), orbit=orbit, steps_two_block=len(orbit) - 1, all_claims_hold=ok,
               last_check=checks[-1] if checks else None,
               minority_maxholes={t: max(b - a for a, b in zip(*(lambda L: (L, L[1:]))([2 ** t] + [v for v in range(2 ** t + 1, 2 ** (t + 1) + 1) if col.get(v) == T] + [2 ** (t + 1) + 1])))
                                  for t in mino if t > s})
    row['teams'][T] = rec
print(json.dumps(row))
os.makedirs('data', exist_ok=True); open('data/e19_run4_orbit.jsonl', 'a').write(json.dumps(row) + '\n')
