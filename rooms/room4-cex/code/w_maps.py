"""w_maps.py -- Round 9 §3: Fibonacci expansion candidates m applied to the core C_k; checks
(i) m(C_k) ⊆ A, (ii) m(C_k) ⊆ (F_{k+2}, c F_{k+2}], (iii) Pi ∪ m(C_k) UNSAT (exact; needs (i) only for meaning),
plus the AP-defect table: for each 3-AP (a, b, 2b-a) inside Pi ∪ C_k, the defect m(a) + m(2b-a) - 2 m(b)."""
import sys, os, json, math, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from w_common import inA, PHI
from w_core import fibk
from kron_common import check
F = math.floor
base = {'m1=floor(x phi^2)': lambda x: F(x * PHI * PHI), 'm2=x+floor(x phi)': lambda x: x + F(x * PHI),
        'm3=floor(x phi)+floor(x phi^2)': lambda x: F(x * PHI) + F(x * PHI * PHI),
        'm4=floor(floor(x phi) phi)': lambda x: F(F(x * PHI) * PHI), 'm5=2x+floor(x phi)-? (x+m2)': lambda x: 2 * x + F(x * PHI)}
Pi = (3, 4); c = 4.0; out = []
for k in (8, 9, 10):
    C = json.load(open(os.path.join(HERE, 'logs', f'w_core_{k}.json')))['core']; M2 = fibk(k + 2)
    for name, f in base.items():
        for e in (-2, -1, 0, 1, 2):
            m = [f(x) + e for x in C]
            i_ = all(inA(y) for y in m); ii = all(M2 < y <= c * M2 for y in m)
            iii = (not check([y for y in m if y not in Pi], Pi)) if len(set(m)) == len(m) else None
            out.append(dict(k=k, map=name, shift=e, in_A=i_, in_window=ii, unsat=iii))
            if i_ and ii and iii: print('ALL3', k, name, e, flush=True)
json.dump(out, open(os.path.join(HERE, 'logs', 'w_maps.json'), 'w'))
cnt = collections.Counter((r['map'], r['shift']) for r in out if r['in_A'] and r['in_window'] and r['unsat'])
print('candidates with (i)-(iii) per k:', dict(cnt))
for r in out:
    if r['in_A']: print('in_A', r)
# AP defect table for m2 (= x + floor(x phi)), k = 9
C = json.load(open(os.path.join(HERE, 'logs', 'w_core_9.json')))['core']; E = sorted(set(C) | set(Pi)); S = set(E)
for name in ('m1=floor(x phi^2)', 'm2=x+floor(x phi)'):
    f = base[name]; d = collections.Counter()
    for a in E:
        for b in E:
            if b > a and 2 * b - a in S: d[f(a) + f(2 * b - a) - 2 * f(b)] += 1
    print('AP defects', name, dict(sorted(d.items())))
