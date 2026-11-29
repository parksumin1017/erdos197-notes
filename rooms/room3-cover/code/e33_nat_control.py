"""e33: control — the whole of ℕ as one team (ℕ IS permutable: Davis–Entringer–Graham–Simmons 1977).
Bridge+AP+TR propagation with Π = [1, L] in windows (2^h, 2^(h+2)].  A contradiction for ℕ at every large h with fixed L
is impossible, so whatever this prints bounds what the propagation can prove by itself."""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e28_core import fast_contra
for L in (8, 16, 64):
    for h in range(5, 12):
        t0 = time.time(); W = list(range(2 ** h + 1, 2 ** (h + 2) + 1)); Pi = list(range(1, L + 1))
        if 2 ** h < L: continue
        c = fast_contra(W, Pi, None, None)
        r = dict(exp='e33', L=L, h=h, contradiction=c, secs=round(time.time() - t0, 1)); print(json.dumps(r), flush=True)
        open('data/e33_nat_control.jsonl', 'a').write(json.dumps(r) + '\n')
