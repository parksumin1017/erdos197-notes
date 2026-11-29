import sys
from alt2 import run
N=int(sys.argv[1]); Z=int(sys.argv[2]); pat=sys.argv[3]; f=sys.argv[4]
if f=='cap': km=[-(-(N*2**i)//3) for i in range(len(pat))]
else: km=[int(round(float(f)*N*2**i)) for i in range(len(pat))]
run(N,[],[],pat,km,out='../data/stage1.jsonl',Zfree=Z)
