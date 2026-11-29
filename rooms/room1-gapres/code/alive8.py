import sys, json
from fan import sat_fan
M=int(sys.argv[1]); N=2*M+15; A=M+15; alive=[]
for q in range(0,A+1):
    for g in range(8,A+1-q,8):
        if sat_fan(N,q,q+g): alive.append((q,g))
v2=lambda x:(x&-x).bit_length()-1
print(json.dumps({'M':M,'N':N,'alive':alive}))
