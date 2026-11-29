"""stair2.py M [--mods 3,4,8] [--amin 4] [--mode any|mixed|alladv|alldisp] [--enum n] [--rules dd,k3,b0]
Tightened colouring-only checker on blocks B0..B4 (ABABA).  Roles for B-values of B1 (adv/disp/idle,
exclusive) as in stair.py.  Sound kill rules (each derived by hand from the per-colouring certificates):

dd  (Lemma DD-k, block 2): y notAdv, u in B0, w0=2y-u in B2, descent D(w0) to B3   => kill
k3  (block-3 staircase, from the all-adv certificates):
     Low(v):  x in B∩B2, anchor a (B1, notDisp), w=2x-a in B∩B2, v=2w-x in B∩B3        [w<x and AP (x,w,v) => w<v]
     Pre(v):  x' in B∩B2, anchor a'', v=2x'-a'' in B∩B3                              [v<x' : v advanced at seam 2]
     Z(v):    anchor a', 2v-a' in B∩B4                                               [AP (a',v,2v-a')]
     Low & Pre & Z & v in B => kill.   Proof: if a'<v then 2v-a'<v, v displaced at seam 3 and advanced at
     seam 2 (double duty, single use on B3); else v<a'<w (a' notDisp, w in B2) and w<v: cycle.
b0  (B0 anchors, from the all-disp certificates):  u in B∩B0, y,y2 in B∩B1 with y notAdv and y2 = 2y-u
     (so u<y => y2<y) ; then y2 is advanced?? no -- y2 in B1.  Rule used: if y2 notDisp and y notAdv then
     AP (u,y,y2): u<y forces y2<y; y2 notDisp gives y2 < every B2 value; nothing contradictory by itself,
     so b0 is encoded as a FACT generator feeding dd: y notAdv & y2=2y-u in B => y2 behaves as an anchor
     for the descent from w0 = 2y-u' only if y2<w0, which holds when y2 notDisp.  (Already covered by dd's
     anchor set, so b0 adds nothing new -- kept as a no-op flag for the record.)
Regimes: mixed = some H-value disp and some B1 value notDisp; alladv = no H-value disp; alldisp = every
B-value of B1 disp; any = no restriction.  UNSAT => every colouring+role choice in the regime is killed
by the selected rules (a proof modulo the hand lemmas).  SAT => the rules are avoidable (relaxation)."""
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
p.add_argument("--mode", default="any"); p.add_argument("--enum", type=int, default=1)
p.add_argument("--rules", default="dd,k3"); p.add_argument("--fixB1", default=""); p.add_argument("--save", action="store_true")
a = p.parse_args()
M = a.M; mods = tuple(int(x) for x in a.mods.split(',') if x); rules = set(a.rules.split(','))
L = 5; desig = "ABABA"
blocks = [list(range(M * 2 ** i + 1, M * 2 ** (i + 1) + 1)) for i in range(L)]
top = [0]; cls = []
def new(): top[0] += 1; return top[0]
A = {v: new() for b in blocks for v in b}
def inB(v): return -A[v]
def inT(t, v): return A[v] if t == "A" else -A[v]
def card(lits, k, kind):
    if kind == "ge" and k <= 0: return
    e = (CardEnc.atleast if kind == "ge" else CardEnc.atmost)(lits=lits, bound=k, top_id=top[0], encoding=EncType.seqcounter)
    top[0] = max(top[0], e.nv); cls.extend(e.clauses)
for i, b in enumerate(blocks):
    t = desig[i]; o = "B" if t == "A" else "A"
    card([inT(t, v) for v in b], -(-len(b) // 4), "ge"); card([inT(t, v) for v in b], len(b) // 2, "le"); card([inT(o, v) for v in b], 1, "ge")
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
B0, B1, B2, B3, B4 = blocks; S2 = set(B2); S3 = set(B3); S4 = set(B4)
ADV = {y: new() for y in B1}; DIS = {y: new() for y in B1}
for y in B1:
    cls.append([-ADV[y], -DIS[y]]); cls.append([-ADV[y], inB(y)]); cls.append([-DIS[y], inB(y)])
def anchor_lits(aa):   # clause literals that are FALSE when aa is a valid anchor (in B and not displaced)
    return [-inB(aa), DIS[aa]]
Hp = []
for y in B1:
    for u in B0:
        w0 = 2 * y - u
        if w0 in S2:
            Hp.append((y, u, w0)); cls.append([-inB(y), -inB(u), -inB(w0), ADV[y], DIS[y]])
if "dd" in rules:
    D = {v: new() for v in B2 + B3}
    for v in B3: cls.append([-inB(v), D[v]])
    for v in B2:
        for aa in B1:
            nv = 2 * v - aa
            if nv in D: cls.append([-inB(v)] + anchor_lits(aa) + [-inB(nv), -D[nv], D[v]])
    for (y, u, w0) in Hp: cls.append([-inB(y), ADV[y], -inB(u), -inB(w0), -D[w0]])
if "k3" in rules:
    Low = {v: new() for v in B3}; Pre = {v: new() for v in B3}; Z = {v: new() for v in B3}
    for x in B2:
        for aa in B1:
            w = 2 * x - aa
            if w in S2:
                v = 2 * w - x
                if v in S3: cls.append([-inB(x)] + anchor_lits(aa) + [-inB(w), -inB(v), Low[v]])
            elif w in S3:
                cls.append([-inB(x)] + anchor_lits(aa) + [-inB(w), Pre[w]])
    for v in B3:
        for aa in B1:
            z = 2 * v - aa
            if z in S4: cls.append([-inB(v)] + anchor_lits(aa) + [-inB(z), Z[v]])
        cls.append([-inB(v), -Low[v], -Pre[v], -Z[v]])
if "ap6" in rules:
    # AP-6 obstruction [PROVED, read off the M=12 all-adv certificate]: values p-2d, p, p+d, p+2d, p+3d, p+4d all in B,
    # p, p+d, p+2d in B1 and NOT displaced (so they precede every B-value of B2), p+3d, p+4d in B2  => order cycle.
    allv = set(v for b in blocks for v in b)
    for p0 in B1:
        for d in range(1, len(B1)):
            q = [p0 - 2 * d, p0, p0 + d, p0 + 2 * d, p0 + 3 * d, p0 + 4 * d]
            if q[0] not in allv or q[3] not in set(B1) or q[4] not in S2 or q[5] not in S2: continue
            cls.append([-inB(v) for v in q] + [DIS[q[1]], DIS[q[2]], DIS[q[3]]])
if a.mode == "mixed":
    E = []
    for (y, u, w0) in Hp:
        e = new(); E.append(e)
        for l in (inB(y), inB(u), inB(w0), DIS[y]): cls.append([-e, l])
    cls.append(E)
    F = []
    for y in B1:
        f = new(); F.append(f); cls.append([-f, inB(y)]); cls.append([-f, -DIS[y]])
    cls.append(F)
elif a.mode == "alladv":
    for y in B1: cls.append([-DIS[y]])
elif a.mode == "alldisp":
    for y in B1: cls.append([-inB(y), DIS[y]])
s = Cadical195(bootstrap_with=cls)
t0 = time.time(); found = []
for it in range(a.enum):
    if not s.solve(): break
    mdl = set(l for l in s.get_model() if l > 0)
    col = {v: ("A" if A[v] in mdl else "B") for b in blocks for v in b}
    b1 = [y for y in B1 if col[y] == "B"]
    roles = {y: ("adv" if ADV[y] in mdl else "disp" if DIS[y] in mdl else "idle") for y in b1}
    found.append({"B_in_B1": b1, "roles": roles, "col": "".join(col[v] for v in sorted(col))})
    s.add_clause([(-A[y] if col[y] == "A" else A[y]) for y in B1] + [(-ADV[y] if roles[y] == "adv" else ADV[y]) for y in b1]
                 + [(-DIS[y] if roles[y] == "disp" else DIS[y]) for y in b1])
row = {"exp": "stair2", "M": M, "mods": mods, "mode": a.mode, "rules": sorted(rules), "fixB1": a.fixB1,
       "verdict": "SAT" if found else "UNSAT", "n_found": len(found), "secs": round(time.time() - t0, 1)}
if found:
    row["first"] = {k: found[0][k] for k in ("B_in_B1", "roles")}
    if a.save:
        json.dump(found, open(f"{_DATA}/logs/stair2_M{M}_{a.mode}_{'-'.join(sorted(rules))}.json", "w"))
log(row)
