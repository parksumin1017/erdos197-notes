"""Cross-validation: Python RUP checker vs C port on genuine and corrupted (CNF, proof) pairs."""
import random, time, copy, json, gzip
import fanprove3, ladder3, certgen, rup_check, rup_c
import certcheck
fanprove3.SEEDCFG.update({'al':8,'be':[-1,-0.5,0,0.5,1],'ga':[-1,-0.5,0,0.5,1,1.5,2]})
ladder3.SMART['on'] = True
cap = {}
orig = rup_check.check
def grab(cnf, proof): cap['cnf'] = [list(c) for c in cnf]; cap['proof'] = list(proof); return orig(cnf, proof)
rup_check.check = grab
rng = random.Random(7); agree = dis = 0; rows = []
cases = [((0,0,1),[0.111,0.171,0.235,0.285],False), ((3,2,5),[0.05,0.09,0.205,0.245],False),
         ((1,4,3),[0.12,0.16,0.205,0.245],True), ((6,1,7),[0.025,0.055,0.412,0.442],False),
         ((2,7,1),[0.30,0.33,0.06,0.09],False), ((5,5,5),[0.16,0.19,0.27,0.30],True)]
for r, cell, ev in cases:
    c = certgen.make_cert(*r, *cell, evenN=ev, scale=200)
    certcheck.check(c); cnf, proof = cap['cnf'], cap['proof']
    lem = [i for i, l in enumerate(proof) if not l.startswith('d') and l.split() != ['0']]
    variants = {'genuine': (cnf, proof)}
    variants['drop 20% CNF clauses'] = ([cl for cl in cnf if rng.random() > 0.2], proof)
    p2 = list(proof); i = rng.choice(lem); t = p2[i].split(); t[0] = str(-int(t[0])); p2[i] = ' '.join(t); variants['flip lit in a lemma'] = (cnf, p2)
    variants['truncate proof 50%'] = (cnf, proof[:len(proof)//2])
    variants['remove empty clause'] = (cnf, [l for l in proof if l.split() != ['0']])
    p3 = list(proof); 
    for _ in range(30): p3.insert(rng.randrange(len(p3)), 'd ' + ' '.join(map(str, rng.choice(cnf))) + ' 0')
    variants['30 random deletions'] = (cnf, p3)
    for name, (cn, pr) in variants.items():
        t0 = time.time(); a = orig(cn, pr); t1 = time.time(); b = rup_c.check(cn, pr); t2 = time.time()
        same = a == b; agree += same; dis += not same
        rows.append(f'{str(r):10s} {name:24s} python={a!s:5s} C={b!s:5s} {"agree" if same else "DISAGREE"}  py {t1-t0:.1f}s  C {t2-t1:.2f}s')
        print(rows[-1], flush=True)
print(f'agree {agree}, disagree {dis}')
