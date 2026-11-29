"""e13: lem:orbit (paper/main.tex, Orbit obstruction) applied to block-alternating mod-3 colorings.

lem:orbit: if S is permutable (omega-orderable without monotone 3-AP) and F ⊆ S is finite, there is NO infinite
sequence u_0 < u_1 < ... in S with u_{k+1} = 2u_k - f_k, f_k ∈ F.

Colorings (blocks O_t = (2^t, 2^{t+1}], t >= 0):
  alt3z  : minority of O_t = multiples of 3 (residue 0 in every block); minority owner = A for odd t, B for even t
           ("block-alternating variant" of notes/83 §2b, stated there to be killed only by Q-ODD)
  lat3s  : minority of O_t = residue (t mod 3); owner A for odd t  (this room's lat3: class shifts per block)
Search: DFS for orbits of depth D (big integers, exact membership), reflectors F = small elements of the team with all
three residues mod 3.  A depth-D orbit for D in the hundreds plus the periodic transfer argument (membership depends
only on (u mod 3, t mod 6), and with residues of F complete the next residue can always be chosen) gives an infinite
orbit, hence the team is NOT permutable.
usage: python3 e13_orbit.py coloring team depth"""
import sys, json, os

def block(x): return x.bit_length() - 1 if x & (x - 1) else x.bit_length() - 2   # O_t = (2^t, 2^{t+1}]

def color(x, kind):
    t = block(x)
    minority_res = 0 if kind == 'alt3z' else t % 3
    owner_minor = 'A' if t % 2 == 1 else 'B'
    owner_major = 'B' if owner_minor == 'A' else 'A'
    return owner_minor if x % 3 == minority_res else owner_major

def find_orbit(kind, team, depth, F, u0_lo):
    # deterministic greedy with backtracking; returns orbit list
    def dfs(u, path):
        if len(path) >= depth: return path
        for f in F:
            w = 2 * u - f
            if w > u and color(w, kind) == team:
                r = dfs(w, path + [(f, w)])
                if r: return r
        return None
    for u in range(u0_lo, u0_lo + 200):
        if color(u, kind) == team:
            r = dfs(u, [(None, u)])
            if r: return r
    return None

if __name__ == '__main__':
    kind, team, depth = sys.argv[1], sys.argv[2], int(sys.argv[3])
    sys.setrecursionlimit(10000)
    # reflectors: smallest elements of the team, collected until all residues mod 3 appear (and at least 6 elements)
    F = []; x = 1
    while len({f % 3 for f in F}) < 3 or len(F) < 6:
        x += 1
        if color(x, kind) == team: F.append(x)
    u0 = 4 * max(F)
    orbit = find_orbit(kind, team, depth, F, u0)
    ok = orbit is not None
    if ok:   # independent re-verification of every step
        for (f, w), (_, u) in zip(orbit[1:], orbit[:-1]):
            assert f in F and w == 2 * u - f and w > u and color(w, kind) == team and color(f, kind) == team
    # residue/phase transfer table: from state (u mod 3, t mod 6), which next residues are in-team at t+1
    trans = {}
    for r in range(3):
        for tm in range(6):
            nxt = sorted({(2 * r - f) % 3 for f in F})
            good = [s for s in nxt if (('A' if (tm + 1) % 2 == 1 else 'B') == team) == (s == (0 if kind == 'alt3z' else (tm + 1) % 3))]
            trans[f'{r},{tm}'] = good
    row = dict(exp='e13', coloring=kind, team=team, F=F, depth_requested=depth, orbit_found=ok,
               orbit_len=len(orbit) if ok else 0, top_bits=orbit[-1][1].bit_length() if ok else None,
               first_steps=[(f, w) for f, w in orbit[:8]] if ok else None,
               transfer_all_states_have_successor=all(len(v) > 0 for v in trans.values()))
    print(json.dumps(row))
    os.makedirs('data', exist_ok=True); open('data/e13_orbit.jsonl', 'a').write(json.dumps(row) + '\n')
