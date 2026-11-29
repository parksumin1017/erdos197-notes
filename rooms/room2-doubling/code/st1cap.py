import sys
from alt2 import run
O='../data/stage1.jsonl'
N=int(sys.argv[1]); PY=[int(x) for x in sys.argv[2].split(',')]; PX=[int(x) for x in sys.argv[3].split(',')]
pat=sys.argv[4]
km=[-(-(N*2**i)//3) for i in range(len(pat))]   # exact gap>=3 cap in every block
run(N,PY,PX,pat,km,out=O)
