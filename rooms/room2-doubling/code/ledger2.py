"""Stage 2: alternation gadget + Kasel payment ledger.

On top of alt2.build (anchors, gap>=3 minorities, AP-free orders) over 3 blocks:
  inv_T(u,w)  <->  u,w in T, u in B_i, w in B_{i+1}, w before u      (two-way)
  dis_T(u,b)  <->  OR_w inv_T(u,w) at boundary b                     (displaced low member, P3)
  DEMAND (T-FRESH):     each boundary carries >= 1 mint (some team has an inverted pair there)
  SUPPLY (value ledger): |dis_T(., b)| <= cap[T][b]   (single-use colored values per boundary)
  optional NODD: no value is high member at b1 and low member at b2 in the same team (double duty)
Returns SAT/UNSAT plus, on SAT, the realised displaced counts per team/boundary.
"""
import json, sys, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from alt2 import build


def solve(N, PY, PX, pat, kmin, cap, demand=True, nodd=False, out=None, tag='', Zfree=0):
    t0 = time.time()
    cls, y, teams, blocks, W, top = build(N, PY, PX, pat, kmin, Zfree=Zfree)

    def new():
        top[0] += 1
        return top[0]
    B = [b for b, _ in blocks]
    info_vars = {}
    for T in ('Y', 'X'):
        lit, g, U = teams[T]
        mem = (lambda v: y[v]) if T == 'Y' else (lambda v: -y[v])
        for bi in range(len(B) - 1):
            invs = []
            dis = {}
            for u in B[bi]:
                du = []
                for w in B[bi + 1]:
                    x = new()
                    # x <-> mem(u) & mem(w) & (w before u)  ; lit(u,w) true = u before w
                    cls += [[-x, mem(u)], [-x, mem(w)], [-x, -lit(u, w)],
                            [x, -mem(u), -mem(w), lit(u, w)]]
                    du.append(x); invs.append(x)
                d = new()
                cls.append([-d] + du)
                cls += [[d, -x] for x in du]
                dis[u] = d
            info_vars[(T, bi)] = (invs, dis)
            c = cap.get((T, bi))
            if c is not None:
                lits = list(dis.values())
                if c == 0:
                    cls += [[-l] for l in lits]
                else:
                    enc = CardEnc.atmost(lits, bound=c, top_id=top[0], encoding=EncType.seqcounter)
                    top[0] = max(top[0], enc.nv); cls += enc.clauses
    if demand:
        for bi in range(len(B) - 1):
            cls.append(info_vars[('Y', bi)][0] + info_vars[('X', bi)][0])
    if nodd and len(B) >= 3:
        for T in ('Y', 'X'):
            invs0, _ = info_vars[(T, 0)]
            _, dis1 = info_vars[(T, 1)]
            # high member at boundary 0 = some w in B1 with inv(u,w); forbid w also displaced at boundary 1
            k = 0
            for u in B[0]:
                for w in B[1]:
                    cls.append([-invs0[k], -dis1[w]]); k += 1
    s = Cadical153(bootstrap_with=cls)
    ok = s.solve()
    row = dict(tag=tag, Z=Zfree, N=N, pat=pat, kmin=kmin, PY=PY, PX=PX,
               cap={'%s%d' % k: v for k, v in cap.items()}, demand=demand, nodd=nodd,
               verdict='SAT' if ok else 'UNSAT', secs=round(time.time() - t0, 1))
    if ok:
        m = set(l for l in s.get_model() if l > 0)
        row['prefY'] = [z for z in build.PZ if y[z] in m]
        row['dis'] = {'%s%d' % k: sum(1 for d in v[1].values() if d in m) for k, v in info_vars.items()}
        row['inv'] = {'%s%d' % k: sum(1 for x in v[0] if x in m) for k, v in info_vars.items()}
    s.delete()
    print(json.dumps(row), flush=True)
    if out:
        with open(out, 'a') as f:
            f.write(json.dumps(row) + '\n')
    return row
