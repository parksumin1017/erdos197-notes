#!/usr/bin/env python3
"""theoremC.py — standalone generator for the Theorem C sweeping-hole colourings (room3-cover, NOTES §13.2, §15–§16).

Dyadic blocks O_t = (2^t, 2^{t+1}].  For t >= 3 the block minority belongs to team A when t is odd and to team B when t
is even (alternating ownership).  The minority is a gap-3 set ("base") minus a "hole": every minority value x whose
log-position λ(x) = log2(x) mod 1 lies in the arc H_t = [φ_t, φ_t + ε_t).  Holes start at t = hole_from (default 6).
Within each owner's blocks the arc start φ advances by ε_t/2 per block (consecutive holes overlap by half), A starting
at φ = 0, B at φ = 1/2.  Values 1..8 are coloured by parity (odd → A).  Everything not in the minority of O_t belongs to
the majority team of O_t.

Bases
  det34   : minority of O_t = {x ∈ O_t : x mod 7 ∈ {t mod 7, (t+3) mod 7}}   (gaps 3,4,3,4,..., density 2/7)
  rand345 : random gap sequence, gaps i.i.d. uniform in {3,4,5}, first point at 2^t + 1 + U{0,1,2}; one RNG
            (random.Random(seed)) consumed block by block in increasing t — identical to room3 scripts e22/e25/e26.
ε rules (string)
  'kappa/t:K'  ε_t = min(0.9, K/t)     (room3 default: K = 6)
  'const:C'    ε_t = C
  'none'       no holes
  'fixed:W'    one hole arc of width W at fixed start 0.3 (control: orbits survive off the arc)
  bases: det34 (mod-7 residues), rand345, rand34 (i.i.d. {3,4} gaps), sturm34[:beta] (Sturmian {3,4}, golden default)
  'fixedat:S:W' one hole arc of width W at fixed start S in every block (non-rotating; R28 tests)

Output: dict value -> 'A' / 'B' for all 1 <= v <= 2^{t_hi+1}; blocks below t_lo are still generated (needed so the
RNG stream and the hole phases match), but you may write out only [2^{t_lo}+1, 2^{t_hi+1}].

CLI
  python3 theoremC.py --base det34 --eps kappa/t:6 --seed 1 --tlo 9 --thi 16 --out colouring.json [--stats stats.json]
  JSON format: {"params": {...}, "range": [lo, hi], "A": [sorted values in team A within range]}  (B = complement)
"""
import argparse, json, math, random, sys

def lam(x):
    return math.log2(x) % 1.0

def eps_of(rule, t):
    if rule == 'none':
        return 0.0
    kind, _, val = rule.partition(':')
    if kind == 'kappa/t':
        return min(0.9, float(val) / t)
    if kind == 'const':
        return float(val)
    if kind == 'fixed':
        return float(val)
    if kind == 'fixedat':                       # 'fixedat:START:WIDTH' — non-rotating hole at a given start
        return float(val.split(':')[1])
    raise ValueError(rule)

def fixed_start(rule):
    if rule.startswith('fixedat:'):
        return float(rule.split(':')[1])
    return 0.3

def colour(base='det34', eps='kappa/t:6', seed=1, t_hi=16, hole_from=6, phiA0=0.0, phiB0=0.5):
    """returns (col: dict v -> 'A'/'B' for 1 <= v <= 2^(t_hi+1), holes: dict t -> (owner, start, width, removed, kept))"""
    rng = random.Random(seed)
    col = {v: ('A' if v % 2 else 'B') for v in range(1, 9)}
    phi = {'A': phiA0, 'B': phiB0}   # initial phases (defaults = room-3 convention)
    holes = {}
    for t in range(3, t_hi + 1):
        owner = 'A' if t % 2 else 'B'
        other = 'B' if owner == 'A' else 'A'
        lo, hi = 2 ** t + 1, 2 ** (t + 1)
        if base == 'det34':
            S = {v for v in range(lo, hi + 1) if v % 7 in (t % 7, (t + 3) % 7)}
        elif base == 'rand345':
            S = set(); x = lo + rng.randrange(3)
            while x <= hi:
                S.add(x); x += rng.choice([3, 4, 5])
        elif base == 'rand34':                       # i.i.d. gaps uniform on {3,4}, restarted per block (seeded)
            S = set(); x = lo + rng.randrange(3)
            while x <= hi:
                S.add(x); x += rng.choice([3, 4])
        elif base.startswith('sturm34'):             # global Sturmian set p_n = floor(n*(3+beta) + rho): gaps in {3,4},
            beta = float(base.split(':')[1]) if ':' in base else (3 - 5 ** 0.5) / 2   # default beta = 2 - golden ratio
            al = 3 + beta; rho = 0.5                 # 4-gaps occur with frequency beta (mechanical word, slope beta)
            n0 = max(0, int((lo - rho) / al) - 1)
            S = set()
            n = n0
            while True:
                x = int(n * al + rho)
                if x > hi: break
                if x >= lo: S.add(x)
                n += 1
        else:
            raise ValueError(base)
        if eps != 'none' and t >= hole_from:
            e = eps_of(eps, t)
            a = fixed_start(eps) if eps.startswith('fixed') else phi[owner]
            before = len(S)
            S = {v for v in S if ((lam(v) - a) % 1.0) >= e}
            holes[t] = (owner, a, e, before - len(S), len(S))
            if not eps.startswith('fixed'):
                phi[owner] = (phi[owner] + e / 2) % 1.0
        for v in range(lo, hi + 1):
            col[v] = owner if v in S else other
    return col, holes

def team_of(v, base='det34', eps='kappa/t:6', hole_from=6, phiA0=0.0, phiB0=0.5, _cache={}):
    """team of an arbitrarily large value v for base det34 (rand345 needs the RNG stream: use colour()).
    Hole phases are computed by iterating the sweep recursion up to v's block (cached per eps rule)."""
    if base != 'det34':
        raise ValueError('team_of supports det34 only')
    if v <= 8:
        return 'A' if v % 2 else 'B'
    t = v.bit_length() - 1 if v & (v - 1) else v.bit_length() - 2
    owner = 'A' if t % 2 else 'B'; other = 'B' if owner == 'A' else 'A'
    if v % 7 not in (t % 7, (t + 3) % 7):
        return other
    if eps == 'none' or t < hole_from:
        return owner
    key = (eps, hole_from, phiA0, phiB0)
    if key not in _cache:
        _cache[key] = ({'A': phiA0, 'B': phiB0}, {}, hole_from)   # phi state, arcs per t, next t to compute
    phi, arcs, nxt = _cache[key]
    while nxt <= t:
        own = 'A' if nxt % 2 else 'B'; e = eps_of(eps, nxt)
        a = fixed_start(eps) if eps.startswith('fixed') else phi[own]
        arcs[nxt] = (a, e)
        if not eps.startswith('fixed'):
            phi[own] = (phi[own] + e / 2) % 1.0
        nxt += 1
    _cache[key] = (phi, arcs, nxt)
    a, e = arcs[t]
    # log-position computed exactly enough for huge v: log2(v) = (bits) + log2(mantissa)
    sh = max(0, v.bit_length() - 60)
    lamv = (math.log2(v >> sh) + sh) % 1.0
    return other if ((lamv - a) % 1.0) < e else owner

def stats(col, holes, t_lo, t_hi):
    """properties listed in export/README.md, per block t in [t_lo, t_hi]"""
    out = {}
    for t in range(max(3, t_lo), t_hi + 1):
        lo, hi = 2 ** t + 1, 2 ** (t + 1)
        vals = range(lo, hi + 1)
        nA = sum(1 for v in vals if col[v] == 'A')
        minority = 'A' if nA < 2 ** t - nA else 'B'
        M = [v for v in vals if col[v] == minority]
        gaps = [b - a for a, b in zip(M, M[1:])]
        # holes = maximal minority-free runs (interior gaps minus 1), boundary runs included
        runs = [M[0] - lo] + [g - 1 for g in gaps] + [hi - M[-1]] if M else [2 ** t]
        hist = {}
        for g in gaps:
            hist[g] = hist.get(g, 0) + 1
        big = sorted([r for r in runs if r >= 8], reverse=True)
        rec = dict(minority=minority, minority_density=round(len(M) / 2 ** t, 4),
                   min_gap=min(gaps) if gaps else None, max_gap=max(gaps) if gaps else None,
                   gap_hist={str(k): v for k, v in sorted(hist.items())},
                   holes_ge8=dict(count=len(big), longest=big[:3], total=sum(big)),
                   void_mass_rel_ge8=round(sum(big) / 2 ** t, 4),
                   hole_arc=None if t not in holes else dict(owner=holes[t][0], start=round(holes[t][1], 4), width=round(holes[t][2], 4)))
        for team in 'AB':
            T = [v for v in vals if col[v] == team]
            for q in (4, 7):
                cls = {}
                for r in range(q):
                    Tr = [v for v in T if v % q == r]
                    g = [b - a for a, b in zip(Tr, Tr[1:])]
                    cls[str(r)] = dict(density_in_class=round(len(Tr) / max(1, sum(1 for v in vals if v % q == r)), 4),
                                       min_gap=min(g) if g else None, max_gap=max(g) if g else None)
                rec[f'{team}_mod{q}'] = cls
        out[t] = rec
    return out

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--base', default='det34', choices=['det34', 'rand345'])
    ap.add_argument('--eps', default='kappa/t:6')
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--tlo', type=int, default=9)
    ap.add_argument('--thi', type=int, default=16)
    ap.add_argument('--hole-from', type=int, default=6)
    ap.add_argument('--out', default=None)
    ap.add_argument('--stats', default=None)
    a = ap.parse_args()
    col, holes = colour(a.base, a.eps, a.seed, a.thi, a.hole_from)
    lo, hi = 2 ** a.tlo + 1, 2 ** (a.thi + 1)
    params = dict(base=a.base, eps=a.eps, seed=a.seed, t_lo=a.tlo, t_hi=a.thi, hole_from=a.hole_from)
    if a.out:
        json.dump(dict(params=params, range=[lo, hi], A=[v for v in range(lo, hi + 1) if col[v] == 'A']), open(a.out, 'w'))
    if a.stats:
        json.dump(dict(params=params, blocks=stats(col, holes, a.tlo, a.thi)), open(a.stats, 'w'), indent=1)
    if not a.out and not a.stats:
        json.dump(dict(params=params, range=[lo, hi], A=[v for v in range(lo, hi + 1) if col[v] == 'A']), sys.stdout)

if __name__ == '__main__':
    main()
