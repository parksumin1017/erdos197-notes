from lazy import solve
def tower(A,l,d):
    P=set()
    for k in range(d): P.update(range(2**k*(A-1)+1, 2**k*(A+l)+1))
    return sorted(P)
def minl(A,d,cap=460):
    lo,hi=0,A  # find minimal l with unsat
    if len(tower(A,hi,d))>cap:
        hi=cap//(2**d)
    if solve(tower(A,hi,d))[0]: return None
    while hi-lo>1:
        m=(lo+hi)//2
        if len(tower(A,m,d))>cap: return 'cap'
        if solve(tower(A,m,d))[0]: lo=m
        else: hi=m
    return hi
if __name__=="__main__":
  for d in (2,3,4,5,6,7):
      out=[]
      for A in (16,24,32,48,64,96,128):
          if A*(2**d)//8 > 2000: continue
          l=minl(A,d)
          out.append(f'A={A}:l={l}' + (f',k={2**(d-1)*l/A:.2f}' if isinstance(l,int) else ''))
      print('d=',d,' '.join(out),flush=True)
