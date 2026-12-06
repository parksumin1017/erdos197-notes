"""w_chain.py -- Round 9 §4: a human-readable forced chain for the M = F_9 = 34 core (Pi = (3,4), c = 4).
Forward propagation over the 26 MUS APs: anchors give p ≺ w; AP (a,b,c) forbids b between a and c, so
a ≺ b ⇒ c ≺ b and b ≺ a ⇒ b ≺ c; plus transitivity.  Every derived fact keeps its premises; the proof printed is the
dependency cone of the first contradiction (u ≺ v and v ≺ u) — no case split was needed.
usage: python3 w_chain.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, 'logs', 'w_chain_9.json'))); aps = [tuple(a) for a in d['aps']]; C = d['core']; pis = d['pis']
why = {}
for p in pis:
    for w in C: why[(p, w)] = ('anchor', ())
def add(f, r, prem):
    if f in why: return False
    why[f] = (r, prem); return True
contra = None; ch = True
while ch and not contra:
    ch = False
    for (a, b, c) in aps:
        for x, z in ((a, c), (c, a)):
            if (x, b) in why and add((z, b), f'AP({a},{b},{c})', ((x, b),)): ch = True
            if (b, x) in why and add((b, z), f'AP({a},{b},{c})', ((b, x),)): ch = True
    for (u, v) in list(why):
        for (v2, w) in list(why):
            if v2 == v and u != w and add((u, w), 'trans', ((u, v), (v2, w))): ch = True
    for (u, v) in why:
        if (v, u) in why: contra = (u, v); break
need = []; seen = set(); stack = [contra, (contra[1], contra[0])]
while stack:
    f = stack.pop()
    if f in seen: continue
    seen.add(f); r, prem = why[f]; need.append((f, r, prem)); stack.extend(prem)
order = {f: i for i, f in enumerate(why)}
need.sort(key=lambda t: order[t[0]])
lines = [f"{u} ≺ {v}   [{r}{'' if not prem else ' from ' + ', '.join(f'{a}≺{b}' for a, b in prem)}]" for (u, v), r, prem in need if r != 'anchor' or u in pis]
used_anchor = sorted({f for f, r, p in need if r == 'anchor'})
txt = [f'anchor facts used: ' + ', '.join(f'{a}≺{b}' for a, b in used_anchor)] + [l for l in lines if 'anchor' not in l] + [f'CONTRADICTION: {contra[0]} ≺ {contra[1]} and {contra[1]} ≺ {contra[0]}']
open(os.path.join(HERE, 'logs', 'w_chain_9.txt'), 'w').write('\n'.join(txt) + '\n'); print('\n'.join(txt)); print('steps', len(txt) - 2)
