"""e15: the campaign's S5 subcritical witness colorings (Wkasel/erdos197 data/e179_s5_witness_*.json, copied to ext/)
under this room's instruments.
  audit   : per dyadic block O_t: minority owner, minority density, min/max minority gap
  orbit   : lem:orbit reachability (as e14) with reflectors F = T ∩ [1, Fmax], seeds > 4·max F
  demand  : exact value-demand D_j (position-model CP-SAT, e10) at anchor blocks (M0, 2M0, 4M0, 8M0], and Hall/δ
usage: python3 -I e15_witness.py ext/<file>.json mode [M0 secs]   (mode: audit | orbit | demand)"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lpcore import Instance, blocks
from e10_posdemand import demand

fn, mode = sys.argv[1], sys.argv[2]
d = json.load(open(fn)); hor = d['hor']; Aset = set(d['A'])
col = {v: ('A' if v in Aset else 'B') for v in range(1, hor + 1)}
def blk(v): return v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
row = dict(exp='e15', file=os.path.basename(fn), mode=mode, hor=hor, censor_D=d['D'], censor_F=d['F'])
if mode == 'audit':
    out = []
    for t in range(3, hor.bit_length() - 1):
        vals = list(range(2 ** t + 1, 2 ** (t + 1) + 1))
        a = sum(1 for v in vals if col[v] == 'A'); mn = 'A' if a < len(vals) - a else 'B'
        S = [v for v in vals if col[v] == mn]; gaps = [y - x for x, y in zip(S, S[1:])]
        out.append(dict(t=t, minority=mn, dens=round(len(S) / len(vals), 3), mingap=min(gaps) if gaps else None, maxgap=max(gaps) if gaps else None))
    row['blocks'] = out
elif mode == 'orbit':
    res = {}
    for Fmax in (12, 64, 256):
        for T in 'AB':
            F = [v for v in range(1, Fmax + 1) if col[v] == T]
            lo = 4 * max(F); t0 = lo.bit_length()
            reached = bytearray(hor + 1)
            for v in range(2 ** t0 + 1, 2 ** (t0 + 1) + 1):
                if col[v] == T: reached[v] = 1
            for w in range(2 ** (t0 + 1) + 1, hor + 1):
                if col[w] != T: continue
                for f in F:
                    if (w + f) % 2 == 0 and reached[(w + f) // 2] and (w + f) // 2 < w: reached[w] = 1; break
            per = []
            for t in range(t0, hor.bit_length() - 1):
                vs = [v for v in range(2 ** t + 1, 2 ** (t + 1) + 1) if col[v] == T]
                per.append(round(sum(reached[v] for v in vs) / len(vs), 3) if vs else None)
            res[f'{T}_F{Fmax}'] = dict(seed_block=t0, reached_frac_by_block=per)
    row['orbit'] = res
elif mode == 'demand':
    M0, secs = int(sys.argv[3]), float(sys.argv[4])
    inst = Instance(col, M0, 4)
    D = {}; st = {}
    for j in (0, 1):
        lb, inc, s = demand(inst, j, secs, hint=True); D[j] = lb; st[j] = s
        print('[stage]', j, lb, inc, s, file=sys.stderr, flush=True)
    W = [len(inst.B[j]) + len(inst.B[j + 1]) for j in (0, 1)]
    sup = [set(u for T in 'AB' for (u, w) in inst.anchor_pairs(T, j)) for j in (0, 1)]
    row.update(M0=M0, D=D, status=st, delta=[D[0] / W[0], D[1] / W[1]],
               hall=min(len(sup[0]) / D[0], len(sup[1]) / D[1], len(sup[0] | sup[1]) / (D[0] + D[1])),
               pres={T: [sum(1 for v in b if col[v] == T) for b in inst.B] for T in 'AB'})
print(json.dumps(row))
os.makedirs('data', exist_ok=True); open('data/e15_witness.jsonl', 'a').write(json.dumps(row) + '\n')
