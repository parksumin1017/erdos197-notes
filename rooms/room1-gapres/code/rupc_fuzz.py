"""Fuzz: Python vs C RUP checker on random 3-CNFs (n=40..70, ratio ~4.3) with CaDiCaL DRUP proofs and mutants."""
import random
from pysat.solvers import Cadical153
import rup_check, rup_c
rng = random.Random(11); agree = dis = 0; acc = {True: 0, False: 0}
for it in range(400):
    n = rng.randrange(40, 71); m = int(n * rng.uniform(4.0, 4.8))
    cnf = [[v * rng.choice((1, -1)) for v in rng.sample(range(1, n + 1), 3)] for _ in range(m)]
    s = Cadical153(bootstrap_with=cnf, with_proof=True); sat = s.solve()
    proof = [] if sat else list(s.get_proof()); s.delete()
    if sat: proof = ['0']  # bogus refutation of a satisfiable formula
    kind = rng.choice(['as is', 'drop lemma', 'flip', 'drop clause', 'truncate'])
    lem = [i for i, l in enumerate(proof) if not l.startswith('d') and l.split() != ['0']]
    p = list(proof); c = [list(x) for x in cnf]
    if kind == 'drop lemma' and lem: p.pop(rng.choice(lem))
    elif kind == 'flip' and lem:
        i = rng.choice(lem); t = p[i].split(); t[0] = str(-int(t[0])); p[i] = ' '.join(t)
    elif kind == 'drop clause': c.pop(rng.randrange(len(c)))
    elif kind == 'truncate': p = p[:len(p) // 2]
    a = rup_check.check([list(x) for x in c], p); b = rup_c.check(c, p)
    agree += a == b; dis += a != b; acc[a] += 1
    if a != b: print('DISAGREE', it, kind, a, b)
print(f'cases 400: agree {agree}, disagree {dis}; python accepts {acc[True]}, rejects {acc[False]}')
