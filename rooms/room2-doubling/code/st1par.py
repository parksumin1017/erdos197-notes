import sys, alt2
alt2.build.parity = True
N=int(sys.argv[1]); Z=int(sys.argv[2]); pat=sys.argv[3]; f=sys.argv[4]
if f=='cap': km=[-(-(N*2**i)//3) for i in range(len(pat))]
else: km=[int(round(float(f)*N*2**i)) for i in range(len(pat))]
r=alt2.run(N,[],[],pat,km,out='../data/stage1_par.jsonl',Zfree=Z)
