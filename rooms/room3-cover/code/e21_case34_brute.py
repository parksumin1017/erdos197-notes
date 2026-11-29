"""e21: solver-independent check of the CASE34-SWITCH local lemma (e20), by exhaustive enumeration + DP.

Window I = [0, L).  Enumerate every S0 ⊆ I whose consecutive gaps are in {3,4} with boundary holes <= 4 and an adjacent
3|4 (or 4|3) switch at the centre c = L//2, and every R ⊆ I of the same {3,4} type.  Y = {2f + f' : f ∈ I\\(S0∪R),
f' ∈ I\\S0} ∩ [L, 2L].  The adversary wins iff some {3,4}-gap sequence Q' on [L, 2L] (boundary holes <= 4) avoids Y;
decided by a DP over positions.  Lemma holds  <=>  the adversary wins for NO (S0, R).
usage: python3 e21_case34_brute.py L order(34|43)"""
import sys, json, os
L, order = int(sys.argv[1]), sys.argv[2]

def seqs(n, fixed=None):
    """all subsets of [0,n) with consecutive gaps in {3,4}, first point < 4, last point > n-5; `fixed` = dict pos->0/1"""
    out = []
    def rec(last, cur):
        for g in (3, 4):
            p = last + g
            if p >= n:
                continue
            rec(p, cur + [p])
        if last >= n - 4:
            out.append(cur)
    for first in range(4):
        rec(first, [first])
    if fixed:
        out = [sq for sq in out if all(((p in set(sq)) == bool(v)) for p, v in fixed.items())]
    return out

c = L // 2
if order == '34':
    fix = {c: 1, c + 1: 0, c + 2: 0, c + 3: 1, c + 4: 0, c + 5: 0, c + 6: 0, c + 7: 1}
else:
    fix = {c: 1, c + 1: 0, c + 2: 0, c + 3: 0, c + 4: 1, c + 5: 0, c + 6: 0, c + 7: 1}
S0s = seqs(L, fix); Rs = seqs(L)
lo, hi = L, 2 * L
def adversary_Q_exists(Y):
    # DP: can we place a {3,4}-gap sequence on [lo, hi] avoiding Y, first point within lo..lo+3, last within hi-3..hi
    n = hi - lo + 1
    ok = [False] * n          # ok[i]: a valid sequence prefix ends with a point at lo+i
    for i in range(n):
        y = lo + i
        if y in Y: continue
        if i < 4: ok[i] = True
        for g in (3, 4):
            if i - g >= 0 and ok[i - g]: ok[i] = True
    return any(ok[i] for i in range(n - 4, n))
wins = []
for S0 in S0s:
    A = [f for f in range(L) if f not in set(S0)]
    for R in Rs:
        Rs_ = set(R)
        Ap = [f for f in A if f not in Rs_]
        Y = {2 * f + fp for f in Ap for fp in A if lo <= 2 * f + fp <= hi}
        if adversary_Q_exists(Y):
            wins.append((S0, R))
row = dict(exp='e21', L=L, order=order, n_S0=len(S0s), n_R=len(Rs), adversary_wins=len(wins),
           lemma_holds=len(wins) == 0, example=wins[0] if wins else None)
print(json.dumps(row))
os.makedirs('data', exist_ok=True); open('data/e21_case34_brute.jsonl', 'a').write(json.dumps(row) + '\n')
