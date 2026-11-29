"""e49: R26 on actual det34 Theorem C colourings (docs/lemmaW.md §9).  For an X-minority block O_t with hole
H_t = [φ, φ+ε): condition U (φ + ε ≤ 1/4) gives the hole-free class run x ∈ [2^{t+φ+ε}, 2^{t+2}]; condition L
(3/4 ≤ φ ≤ 1 − ε) gives the run x ∈ (2^{t−1}, 2^{t+φ}).  In a class r ∈ {t, t+3} with a pair z₁, z₂ ∈ X∩[1,64],
z₂ − z₁ = 7, the window of log-span 1.75 at the run start, scaled (n = (x−r)/7) and translated by z′ = (z₁−r)/7, is
ThFG(N″−1, N″; L) with L/N″ ≈ 2^{1.75} − 1.  Check: every class value of the window is in X (theoremC), the point
(q/L, g/L) is in D minus COR, and the instance is UNSAT by room 1's sat_fan (lazy, complete) and, when L ≤ 70, by the
eager encoder of e48.
usage: python3 e49_R26_instances.py eps phiA0 phiB0 t_lo t_hi"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for d in ('export', os.path.join('..', 'export')):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), d))
sys.path.insert(0, os.environ.get('ROOM1_CODE', '/tmp/room1'))   # read-only copy of room 1's fan.py:
# git show origin/room1-gapres:rooms/room1-gapres/code/fan.py > /tmp/room1/fan.py
from theoremC import colour
from fan import sat_fan
from e48_W0_exact import exact_fan
eps, pA, pB, tlo, thi = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
col, holes = colour('det34', eps, 1, thi + 2, phiA0=pA, phiB0=pB)
C = 2 ** 1.75; out = []
for t in range(tlo, thi + 1):
    X = 'A' if t % 2 else 'B'; _, phi, e = holes[t][:3]
    if phi + e <= 0.25: cond, xa, xb = 'U', 2 ** (t + phi + e), 2 ** (t + 2)
    elif 0.75 <= phi <= 1 - e: cond, xa, xb = 'L', 2 ** (t - 1), 2 ** (t + phi)
    else:
        out.append(dict(t=t, team=X, phi=round(phi, 3), eps=e, cond=None)); print(json.dumps(out[-1])); continue
    for r in sorted({t % 7, (t + 3) % 7}):
        Z = [z for z in range(1, 65) if col[z] == X and z % 7 == r]
        pr = [(a, a + 7) for a in Z if a + 7 in Z]
        if not pr: continue
        z1, z2 = pr[0]; zp = (z1 - r) // 7
        n0 = math.ceil((xa - r) / 7)                       # first scaled value with x ≥ run start
        Nn = n0 - 1 - zp; Tn = int(C * Nn)                  # translated window (Nn, Tn]
        xmax = 7 * (Tn + zp) + r
        if xmax > xb: continue
        xs = [7 * (n + zp) + r for n in range(Nn + 1, Tn + 1)]
        member = all(col[x] == X for x in xs)
        L = Tn - Nn; q, p = Nn - 1, Nn
        inD = 0.001 < q / L < 0.47 and 0 <= (p - q) / L < 0.47 - q / L and not (7 * q + 10 * (p - q) <= 2 * L)
        lazy = sat_fan(L, q, p)
        eager = exact_fan(q, p, L) if L <= 70 else None
        r_ = dict(exp='e49', eps=eps, phiA0=pA, phiB0=pB, t=t, team=X, phi=round(phi, 3), cond=cond, r=r, pair=[z1, z2],
                  window_x=[xs[0], xs[-1]], all_in_X=member, Nn=Nn, L=L, q_over_L=round(q / L, 4), in_D=inD,
                  sat_fan=lazy, eager=eager)
        out.append(r_); print(json.dumps(r_), flush=True)
open('data/e49_R26_instances.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
