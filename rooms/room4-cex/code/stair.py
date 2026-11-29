"""stair.py M [--mods 3,4,8] [--amin 4] [--mode mixed|anyadvdisp] [--kmax K] [--save]
Colouring-only checker (no order variables) for the DD-k staircase mechanism, blocks B0..B3 of the
alternating designation ABAB (B = minority of B1, B3; majority of B0, B2).

Variables: colouring a_v (True = A); roles for y in B1: adv_y, disp_y (exclusive; both false = idle).
SPLIT-Y [PROVED]: a B-value y of B1 lying in a mono H-triple (u, y, 2y-u), u in B0, 2y-u in B2, is adv or disp.
Descent D(v) (upward implications only, sound for survivor search):
    v in B3 and v in B                                  => D(v)
    v in B2, v in B, anchor a in B1 with a in B, not disp_a, 2v-a in B, D(2v-a)   => D(v)
Lemma DD-k [PROVED]: y in B1 not adv, u in B0, w0 = 2y-u in B2, all in B, D(w0)  => contradiction.
mode mixed: require some H-value of B1 with role disp AND some B-value of B1 with role not-disp
    (the regime where DD-k can fire); UNSAT => every mixed role assignment is killed by DD-k.
--kmax K limits staircase length (D carries a depth index) ; default unlimited (acyclic anyway).
Colouring constraints: minority gap>=3, minority <= |B|/2, minority >= ceil(|B|/4) (diffuse),
ASPLIT mods on blocks with |B| >= amin*mod.
"""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import argparse, json, sys, time
sys.path.insert(0, _ROOT)
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195
from cex import log

p = argparse.ArgumentParser()
p.add_argument("M", type=int); p.add_argument("--mods", default="3,4,8"); p.add_argument("--amin", type=int, default=4)
p.add_argument("--mode", default="mixed"); p.add_argument("--kmax", type=int, default=0)
p.add_argument("--fixB1", default=""); p.add_argument("--enum", type=int, default=1)
p.add_argument("--save", action="store_true")
a = p.parse_args()
M = a.M; mods = tuple(int(x) for x in a.mods.split(',') if x)
L = 4; desig = "ABAB"
blocks = [list(range(M * 2 ** i + 1, M * 2 ** (i + 1) + 1)) for i in range(L)]
blk = {v: i for i, b in enumerate(blocks) for v in b}
top = [0]; cls = []
def new(): top[0] += 1; return top[0]
A = {v: new() for b in blocks for v in b}
def inB(v): return -A[v]
def inT(t, v): return A[v] if t == "A" else -A[v]
def atleast(lits, k):
    if k <= 0: return
    e = CardEnc.atleast(lits=lits, bound=k, top_id=top[0], encoding=EncType.seqcounter); top[0] = max(top[0], e.nv); cls.extend(e.clauses)
def atmost(lits, k):
    e = CardEnc.atmost(lits=lits, bound=k, top_id=top[0], encoding=EncType.seqcounter); top[0] = max(top[0], e.nv); cls.extend(e.clauses)
for i, b in enumerate(blocks):
    t = desig[i]; o = "B" if t == "A" else "A"
    atleast([inT(t, v) for v in b], -(-len(b) // 4)); atmost([inT(t, v) for v in b], len(b) // 2); atleast([inT(o, v) for v in b], 1)
    for v in b:
        for g in (1, 2):
            if v + g <= b[-1]: cls.append([-inT(t, v), -inT(t, v + g)])
    for mod in mods:
        if len(b) >= a.amin * mod:
            for c in range(mod):
                sec = [v for v in b if v % mod == c]; cls.append([A[v] for v in sec]); cls.append([-A[v] for v in sec])
if a.fixB1:
    P = set(int(x) for x in a.fixB1.split(','))
    for v in blocks[1]: cls.append([inB(v)] if v in P else [-inB(v)])
B0, B1, B2, B3 = blocks
ADV = {y: new() for y in B1}; DIS = {y: new() for y in B1}
for y in B1:
    cls.append([-ADV[y], -DIS[y]]); cls.append([-ADV[y], inB(y)]); cls.append([-DIS[y], inB(y)])
# SPLIT-Y
Hpairs = []
for y in B1:
    for u in B0:
        w0 = 2 * y - u
        if B2[0] <= w0 <= B2[-1]:
            Hpairs.append((y, u, w0))
            cls.append([-inB(y), -inB(u), -inB(w0), ADV[y], DIS[y]])
# descent D (optionally depth-indexed)
K = a.kmax
if K == 0:
    D = {v: new() for v in B2 + B3}
    for v in B3: cls.append([-inB(v), D[v]])
    for v in B2:
        for aa in B1:
            nv = 2 * v - aa
            if nv in D:
                cls.append([-inB(v), -inB(aa), DIS[aa], -inB(nv), -D[nv], D[v]])
    def Dlit(v): return D[v]
else:
    Dk = {}  # Dk[(v,k)]: descent from v reaching B3 within k steps
    for k in range(0, K + 1):
        for v in B2 + B3:
            Dk[(v, k)] = new()
            if v in B3: cls.append([-inB(v), Dk[(v, k)]])
            elif k > 0:
                for aa in B1:
                    nv = 2 * v - aa
                    if nv in set(B2 + B3):
                        cls.append([-inB(v), -inB(aa), DIS[aa], -inB(nv), -Dk[(nv, k - 1)], Dk[(v, k)]])
    def Dlit(v): return Dk[(v, K)]
# DD-k kill
for (y, u, w0) in Hpairs:
    cls.append([-inB(y), ADV[y], -inB(u), -inB(w0), -Dlit(w0)])
# regime
if a.mode == "mixed":
    E = []
    for (y, u, w0) in Hpairs:
        e = new(); E.append(e)
        for l in (inB(y), inB(u), inB(w0), DIS[y]): cls.append([-e, l])
    cls.append(E)
    F = []
    for y in B1:
        f = new(); F.append(f); cls.append([-f, inB(y)]); cls.append([-f, -DIS[y]])
    cls.append(F)
s = Cadical195(bootstrap_with=cls)
t0 = time.time(); found = []
for it in range(a.enum):
    ok = s.solve()
    if not ok: break
    mdl = set(l for l in s.get_model() if l > 0)
    col = {v: ("A" if A[v] in mdl else "B") for b in blocks for v in b}
    b1 = [y for y in B1 if col[y] == "B"]
    roles = {y: ("adv" if ADV[y] in mdl else "disp" if DIS[y] in mdl else "idle") for y in b1}
    found.append({"B_in_B1": b1, "roles": roles, "col": "".join(col[v] for v in sorted(col))})
    # block this B1-pattern + role vector to enumerate distinct survivors
    s.add_clause([(-A[y] if col[y] == "A" else A[y]) for y in B1] +
                 [(-ADV[y] if roles.get(y) == "adv" else ADV[y]) for y in b1] +
                 [(-DIS[y] if roles.get(y) == "disp" else DIS[y]) for y in b1])
row = {"exp": "stair", "M": M, "mods": mods, "amin": a.amin, "mode": a.mode, "kmax": K, "fixB1": a.fixB1,
       "verdict": "SAT" if found else "UNSAT", "n_found": len(found), "secs": round(time.time() - t0, 1),
       "vars": top[0], "clauses": len(cls)}
if found:
    row["first"] = {k: found[0][k] for k in ("B_in_B1", "roles")}
    if a.save:
        json.dump(found, open(f"{_DATA}/logs/stair_M{M}_{a.mode}_k{K}_{'-'.join(map(str,mods))}.json", "w"))
log(row)
