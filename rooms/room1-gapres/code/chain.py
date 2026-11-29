import sys
from lazy import solve
def chainset(A, rho, d):
    P=set(); lo,hi=A,int(rho*A)
    for k in range(d):
        P.update(range(lo,hi+1)); lo,hi=2*lo-1,2*hi
    return sorted(P)
if __name__=="__main__":
  for rho in (1.05,1.1,1.2,1.3,1.4):
     row=[]
     for A in (20,40,80):
         res='>4'
         for d in (2,3,4):
             P=chainset(A,rho,d)
             if len(P)>420: res='cap'; break
             r,_=solve(P)
             if not r: res=str(d); break
         row.append(f'A={A}:{res}')
     print(f'rho={rho}', ' '.join(row), flush=True)
