"""Minimal independent RUP proof checker (forward checking, deletions honoured, 2-watched literals).
Accepts a CNF (list of clauses) and a DRUP proof (list of lines 'l1 l2 ... 0' or 'd l1 ... 0').
Returns True iff every lemma is RUP w.r.t. the current database and the empty clause is derived.
(CaDiCaL without preprocessing emits RUP lemmas; any RAT-only lemma makes this checker fail = safe side.)"""
from collections import defaultdict

class DB:
    def __init__(self):
        self.clauses = {}; self.watch = defaultdict(list); self.next = 0; self.units = []
        self.key = defaultdict(list)
    def add(self, cl):
        cl = list(dict.fromkeys(cl))
        cid = self.next; self.next += 1; self.clauses[cid] = cl
        self.key[tuple(sorted(cl))].append(cid)
        if len(cl) == 1: self.units.append(cid)
        elif len(cl) >= 2:
            self.watch[cl[0]].append(cid); self.watch[cl[1]].append(cid)
        return cid
    def delete(self, cl):
        k = tuple(sorted(set(cl)))
        if self.key[k]:
            cid = self.key[k].pop(); c = self.clauses.pop(cid)
            if len(c) == 1: self.units.remove(cid)

    def propagate(self, assumps):
        val = {}
        trail = []
        def assign(l):
            if val.get(-l): return False
            if l not in val: val[l] = True; trail.append(l)
            return True
        for l in assumps:
            if not assign(l): return True
        for cid in self.units:
            if not assign(self.clauses[cid][0]): return True
        i = 0
        while i < len(trail):
            l = trail[i]; i += 1
            fl = -l
            wl = self.watch[fl]; j = 0
            while j < len(wl):
                cid = wl[j]
                c = self.clauses.get(cid)
                if c is None: wl[j] = wl[-1]; wl.pop(); continue
                if c[0] == fl: c[0], c[1] = c[1], c[0]
                if c[1] != fl:  # stale watch
                    wl[j] = wl[-1]; wl.pop(); continue
                if val.get(c[0]): j += 1; continue
                found = False
                for k in range(2, len(c)):
                    if not val.get(-c[k]):
                        c[1], c[k] = c[k], c[1]
                        self.watch[c[1]].append(cid); wl[j] = wl[-1]; wl.pop(); found = True; break
                if found: continue
                if val.get(-c[0]): return True  # conflict
                if not assign(c[0]): return True
                j += 1
        return False

def check(cnf, proof_lines):
    db = DB()
    for cl in cnf:
        if not cl: return True
        db.add(cl)
    for line in proof_lines:
        t = line.split()
        if not t: continue
        if t[0] == 'd':
            db.delete([int(x) for x in t[1:-1]]); continue
        lem = [int(x) for x in t[:-1]]
        if not db.propagate([-l for l in lem]):
            return False
        if not lem: return True
        db.add(lem)
    return db.propagate([])
