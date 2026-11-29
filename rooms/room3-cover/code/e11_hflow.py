"""e11: H-role flow / duality LP (order-free, so x == 1/2 plays no role).

Every mono H-triple t = (u, y, z), u in B_j, y in B_{j+1}, z = 2y-u in B_{j+2}, same team, must be broken by
one of its two window edges (edge injectivity, notes/47 §3):
    role LOW  : y precedes u  -> u is displaced (low member of inverted (u,y), seam s_j); y 'advanced'
    role HIGH : z precedes y  -> y is displaced (low member of inverted (y,z), seam s_{j+1}); z 'advanced'
So, at the value level, every triple needs  u in X_j  or  y in X_j  (X_j = values displaced for anchor j):
a VERTEX COVER of the bipartite H-graph G_j (u-side T∩B_j, y-side T∩B_{j+1}, one edge per triple).
LPs computed:
  cover(j)   : min sum d  s.t. d_u + d_y >= 1 per triple of anchor j (both teams)   [bipartite => integral;
               dual = max matching = D-FLOOR of notes/80-pincer]
  flow(K)    : strict single use across anchors: d[v,j] >= 0, sum_j d[v,j] <= 1, and for every triple of
               anchor j: d[u,j] + d[y,j] >= lam ; maximize lam  (lam < 1  <=>  role assignment impossible
               with one use per value)
  advance    : same, plus 'advance' accounting: a value advanced (z in HIGH role, y in LOW role) may not also be
               displaced for the SAME anchor (a value cannot be both late and early w.r.t. the same seam pair
               family) -- variables a[v,j], d[v,j] + a[v,j] <= 1 per anchor, roles r_low/r_high per triple:
               r_low <= d[u,j], r_low <= a[y,j]; r_high <= d[y,j], r_high <= a[z,j]; r_low + r_high >= lam.
Also reports IP demand D_j where available (data/e5,e8,e10) for comparison: how much of D_j the H-roles explain.
usage: python3 e11_hflow.py M0 K shape rho seed
"""
import sys, json, os, collections
from lpcore import *

def htriples(inst, j):
    out = []
    for T in 'AB':
        for (a, b, c) in inst.teams[T]['aps']:
            if inst.blk[a] == j and inst.blk[b] == j + 1 and inst.blk[c] == j + 2: out.append((T, a, b, c))
    return out

def lp_new():
    h = highspy.Highs(); h.setOptionValue('output_flag', False); return h

def add_var(h, lo, hi, cost=0.0):
    h.addVar(lo, hi); i = h.getNumCol() - 1
    if cost: h.changeColCost(i, cost)
    return i

def add_row(h, terms, lo, hi):
    h.addRow(lo, hi, len(terms), np.array([t[0] for t in terms], dtype=np.int32), np.array([t[1] for t in terms], dtype=np.float64))

def cover(inst, j):
    h = lp_new(); var = {}
    tr = htriples(inst, j)
    for (T, u, y, z) in tr:
        for v in (u, y):
            if v not in var: var[v] = add_var(h, 0, 1, 1.0)
        add_row(h, [(var[u], 1.0), (var[y], 1.0)], 1, highspy.kHighsInf)
    if not tr: return 0.0, 0, True
    h.run(); sol = np.array(h.getSolution().col_value)
    integral = bool(np.all(np.minimum(np.abs(sol), np.abs(1 - sol)) < 1e-7))
    return h.getInfo().objective_function_value, len(tr), integral

def flow(inst, anchors, advance=False):
    h = lp_new(); lam = add_var(h, 0, highspy.kHighsInf, -1.0)
    d, a = {}, {}
    def D(v, j):
        if (v, j) not in d: d[(v, j)] = add_var(h, 0, 1)
        return d[(v, j)]
    def A(v, j):
        if (v, j) not in a: a[(v, j)] = add_var(h, 0, 1)
        return a[(v, j)]
    for j in anchors:
        for (T, u, y, z) in htriples(inst, j):
            if not advance:
                add_row(h, [(D(u, j), 1.0), (D(y, j), 1.0), (lam, -1.0)], 0, highspy.kHighsInf)
            else:
                rl = add_var(h, 0, 1); rh = add_var(h, 0, 1)
                add_row(h, [(rl, 1.0), (D(u, j), -1.0)], -highspy.kHighsInf, 0)
                add_row(h, [(rl, 1.0), (A(y, j), -1.0)], -highspy.kHighsInf, 0)
                add_row(h, [(rh, 1.0), (D(y, j), -1.0)], -highspy.kHighsInf, 0)
                add_row(h, [(rh, 1.0), (A(z, j), -1.0)], -highspy.kHighsInf, 0)
                add_row(h, [(rl, 1.0), (rh, 1.0), (lam, -1.0)], 0, highspy.kHighsInf)
    vals = {k[0] for k in d}
    for v in vals:
        add_row(h, [(d[(v, j)], 1.0) for j in anchors if (v, j) in d], -highspy.kHighsInf, 1.0)
    if advance:
        for (v, j) in set(d) & set(a):
            add_row(h, [(d[(v, j)], 1.0), (a[(v, j)], 1.0)], -highspy.kHighsInf, 1.0)
    h.run()
    lamv = -h.getInfo().objective_function_value
    # dual: which single-use rows bind
    return lamv

if __name__ == '__main__':
    M0, K, shape, rho, seed = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), int(sys.argv[5])
    col = make_coloring(M0, K, rho, shape, seed, 1); inst = Instance(col, M0, K)
    anchors = list(range(K - 2))
    row = dict(exp='e11', M0=M0, K=K, shape=shape, rho=rho, seed=seed, cover={}, ntriples={}, integral={}, cover_frac={})
    for j in anchors:
        c, n, it = cover(inst, j); row['cover'][j] = c; row['ntriples'][j] = n; row['integral'][j] = it
        row['cover_frac'][j] = c / (len(inst.B[j]) + len(inst.B[j + 1]))
    row['lam_flow'] = flow(inst, anchors, False)
    row['lam_flow_advance'] = flow(inst, anchors, True)
    print(json.dumps(row), flush=True)
    os.makedirs('data', exist_ok=True); open('data/e11_hflow.jsonl', 'a').write(json.dumps(row) + '\n')
