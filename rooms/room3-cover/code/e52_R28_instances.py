"""e52: R28 on actual det34 colourings with NON-rotating holes (docs/lemmaW.md §11).  For each X-minority block O_t
and class r ∈ {t, t+3} (mod 7): find the maximal runs of class-r values (step 7) lying in X inside
(2^{t−1}, 2^{t+2}]; pick a fixed anchor pair a, a+7 ∈ X, a ≡ r, a + 7 < 2^{t−1}; look for M ≥ 8 with the chart window
{a + 7i : M ≤ i ≤ 2M + 6} inside a run (Lopez et al. Theorem I via the chart of chart_lemma.md Lemma 1′).  The induced
instance is Theorem I at M, i.e. W₀(M−1, 2M+6) = ThFG(M−2, M−1; M+7); it is re-decided by room 1's sat_fan.
usage: python3 e52_R28_instances.py EPS_RULE t_lo t_hi"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for d in ('export', os.path.join('..', 'export')):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), d))
sys.path.insert(0, os.environ.get('ROOM1_CODE', '/tmp/room1'))
from theoremC import colour
from fan import sat_fan
rule, tlo, thi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
col, holes = colour('det34', rule, 1, thi + 2)
out = []
for t in range(tlo, thi + 1):
    X = 'A' if t % 2 else 'B'; _, phi, e = holes[t][:3]
    for r in sorted({t % 7, (t + 3) % 7}):
        a = next(a for a in range(1, 2 ** (t - 1)) if a % 7 == r and col[a] == X and col[a + 7] == X)
        xs = [x for x in range(2 ** (t - 1) + 1, 2 ** (t + 2) + 1) if x % 7 == r]
        runs, cur = [], []
        for x in xs:
            if col[x] == X: cur.append(x)
            else:
                if cur: runs.append((cur[0], cur[-1]))
                cur = []
        if cur: runs.append((cur[0], cur[-1]))
        found = None
        for (x0, x1) in runs:
            M = max(8, math.ceil((x0 - a) / 7))
            if a + 7 * (2 * M + 6) <= x1: found = (x0, x1, M); break
        r_ = dict(exp='e52', rule=rule, t=t, team=X, phi=phi, eps=e, r=r, anchors=[a, a + 7],
                  runs_log2=[[round(math.log2(x0), 3), round(math.log2(x1), 3)] for x0, x1 in runs])
        if found:
            x0, x1, M = found
            win = [a + 7 * i for i in range(M, 2 * M + 7)]
            r_.update(window_x=[win[0], win[-1]], M=M, all_in_X=all(col[x] == X for x in win),
                      theoremI_instance_sat=sat_fan(M + 7, M - 2, M - 1) if M <= 400 else 'skipped (M>400; Theorem I, Lean)')
        else:
            r_.update(window_x=None)
        out.append(r_); print(json.dumps(r_), flush=True)
open('data/e52_R28_instances.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
