"""e39: test of the scaled 'Lemma W' (NOTES §16.6).  ℕ-window V = (N, 4N] minus {n ∈ (N, 2N] : λ(n) ∈ [α, α+w)},
reflectors Π' placed first.  A det34 team's residue class r ∈ {t, t+3} (mod 7), X-minority block O_t, is exactly
such a window after n = (x − r)/7 (the arc is shifted by log2 7, width unchanged up to O(2^-t)); Π' = (X∩[1,64]∩r − r)/7.
usage: python3 e39_lemmaW.py"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e28_core import fast_contra
out = []
for Pi in ([0, 1], [0, 2], [0, 3], [3, 4], [1, 2], [0, 4]):
    for h in range(6, int(os.environ.get("HMAX", "12"))):
        for u in (1.0, 1.17, 1.41, 1.71):
            N = int(round(2 ** h * u)); base = list(range(N + 1, 4 * N + 1))
            nf = 0; nohole = fast_contra(base, Pi, None, None)
            if nohole:
                for j in range(20):
                    al = j / 20
                    W = [n for n in base if not (n <= 2 * N and ((math.log2(n) % 1) - al) % 1 < 0.1)]
                    nf += not fast_contra(W, Pi, None, None)
            r = dict(exp='e39', Pi=Pi, h=h, u=u, N=N, nohole=nohole, hole_w=0.1, n_fail_of20=nf if nohole else None)
            out.append(r)
        print(json.dumps(dict(Pi=Pi, h=h, res=[(x['u'], x['nohole'], x['n_fail_of20']) for x in out[-4:]])), flush=True)
open('data/e39_lemmaW.jsonl', 'a').write(''.join(json.dumps(r) + '\n' for r in out))
