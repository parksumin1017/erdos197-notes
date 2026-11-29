"""e14: doubling-orbit reachability (lem:orbit) for gap-3 alternating colorings over many blocks.

Reflectors F = T ∩ [1, Fmax] (any omega-order eventually has all of them in a finite prefix, and lem:orbit only
needs F ⊆ T finite).  Seeds: T ∩ O_{t0} with t0 chosen so every seed > 4·max F.  A value w is reached if
(w + f)/2 is a reached value < w for some f ∈ F with matching parity.  We report, per block, the fraction of T reached.
Persistence of a positive reached fraction up to the top block = a finite shadow of an infinite orbit
(supercritical); extinction = subcritical at this horizon.
For lattice colorings persistence is a THEOREM (e13 transfer table); for random ones it is evidence only.
usage: python3 e14_orbit_reach.py kind M0 K Fmax seed   (kind: rand | altw | lat3 | alt3z | octave3 | rot4)"""
import sys, json, os, random
from lpcore import make_coloring, blocks

kind, M0, K, Fmax, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
N = M0 * 2 ** K
if kind in ('rand', 'altw', 'lat3'):
    col = make_coloring(M0, K, 1 / 3 if kind != 'altw' else 0.3, kind, seed, 1)
    for v in range(1, M0 + 1):            # values below the first block: alternate continuation (block -1 style)
        col[v] = 'A' if v % 3 == 0 else 'B'
elif kind == 'alt3z':
    col = {}
    for v in range(1, N + 1):
        t = v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
        mn = 'A' if t % 2 else 'B'; col[v] = mn if v % 3 == 0 else ('B' if mn == 'A' else 'A')
elif kind == 'octave3':                   # DEGS-type control: team A = octaves t ≡ 0 mod 3 (no presence elsewhere)
    col = {}
    for v in range(1, N + 1):
        t = v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
        col[v] = 'A' if t % 3 == 0 else 'B'
elif kind == 'rot4':                      # ROT4 (notes/74): team A = two octave-quarters rotating one quarter per octave
    col = {}
    for v in range(1, N + 1):
        t = v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
        q = min(3, (4 * (v - 2 ** t - 1)) // (2 ** t)) if t >= 2 else 0
        col[v] = 'A' if (q - t) % 4 in (0, 1) else 'B'
row = dict(exp='e14', kind=kind, M0=M0, K=K, Fmax=Fmax, seed=seed, teams={})
for T in 'AB':
    F = [v for v in range(1, Fmax + 1) if col.get(v) == T]
    lo = 4 * max(F) if F else 4
    t0 = lo.bit_length()
    reached = bytearray(N + 1)
    for v in range(2 ** t0 + 1, min(2 ** (t0 + 1), N) + 1):
        if col.get(v) == T: reached[v] = 1
    for w in range(2 ** (t0 + 1) + 1, N + 1):
        if col.get(w) != T: continue
        for f in F:
            if (w + f) % 2 == 0:
                u = (w + f) // 2
                if u < w and reached[u]: reached[w] = 1; break
    per = []
    for t in range(t0, N.bit_length() - 1):
        lo_, hi_ = 2 ** t + 1, min(2 ** (t + 1), N)
        tot = sum(1 for v in range(lo_, hi_ + 1) if col.get(v) == T)
        got = sum(reached[v] for v in range(lo_, hi_ + 1))
        per.append(round(got / tot, 3) if tot else None)
    row['teams'][T] = dict(nF=len(F), F_residues=sorted({f % 3 for f in F}), reached_frac_by_block=per,
                           survives_to_top=bool(per and per[-1] and per[-1] > 0))
print(json.dumps(row))
os.makedirs('data', exist_ok=True); open('data/e14_orbit_reach.jsonl', 'a').write(json.dumps(row) + '\n')
