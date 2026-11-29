"""hgraph.py witness.json ...
Lemma VC (elementary): for every mono H-triple (u, y, z=2y-u) of team T with
u in B_{i-1}, y in B_i, z in B_{i+1}, non-monotonicity forces u displaced at
seam i-1 or y displaced at seam i.  So D_T(i-1) ∪ D_T(i) is a vertex cover of
the bipartite graph G_T(i) = {(u,y)}; by König, |D_T(i-1)|+|D_T(i)| >= nu(G_T(i)).
Prints nu vs actual displaced counts for every (team, centre block)."""
import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import sys
sys.path.insert(0, _ROOT)
from cex import load_witness, audit


def max_matching(adj):
    match = {}
    def aug(u, seen):
        for y in adj[u]:
            if y in seen:
                continue
            seen.add(y)
            if y not in match or aug(match[y], seen):
                match[y] = u
                return True
        return False
    return sum(aug(u, set()) for u in adj)


def hgraph(col, blocks, T, i):
    adj = {}
    for u in blocks[i - 1]:
        if col[u] != T:
            continue
        adj[u] = [y for y in blocks[i] if col[y] == T and blocks[i + 1][0] <= 2 * y - u <= blocks[i + 1][-1]
                  and col[2 * y - u] == T]
    return adj


def report(path):
    w = load_witness(path)
    M, L, col = w["M"], w["L"], w["col"]
    blocks = [list(range(M * 2 ** i + 1, M * 2 ** (i + 1) + 1)) for i in range(L)]
    a = audit(w)
    out = []
    for i in range(1, L - 1):
        for T in "AB":
            adj = hgraph(col, blocks, T, i)
            nu = max_matching(adj)
            act = len(a["disp"][T][i - 1]) + len(a["disp"][T][i])
            ys = {y for v in adj.values() for y in v}
            out.append({"centre": i, "team": T, "minority_of_centre": w["desig"][i] == T,
                        "nu": nu, "covered_y": len(ys), "edges": sum(map(len, adj.values())),
                        "disp_lo+disp_c": act, "ok": act >= nu})
    return out


if __name__ == "__main__":
    for pth in sys.argv[1:]:
        print(pth)
        for r in report(pth):
            print("  ", r)
