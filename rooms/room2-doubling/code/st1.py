import sys
from alt2 import run
O='../data/stage1.jsonl'
N=int(sys.argv[1]); PY=[int(x) for x in sys.argv[2].split(',')]; PX=[int(x) for x in sys.argv[3].split(',')]
pat=sys.argv[4]
fr=[float(x) for x in sys.argv[5].split(',')]
for f in fr:
    km=[int(round(f*(N*2**i))) for i in range(len(pat))]
    r=run(N,PY,PX,pat,km,out=O)
