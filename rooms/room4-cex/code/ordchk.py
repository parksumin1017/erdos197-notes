import sys, json, time; sys.path.insert(0,'/root/gapafford_cex')
from patlib import order_check
from cex import log
f=sys.argv[1]; w=json.load(open(f)); M,L=w["M"],w["L"]
V=list(range(M+1,M*2**L+1)); col={v:c for v,c in zip(V,w["col"])}
t0=time.time(); r=order_check(col,M,L)
row={"exp":"ordchk","witness":f.split('/')[-1],"M":M,"L":L,"verdict":"SAT (escape)" if r is None else "UNSAT","secs":round(time.time()-t0,1)}
if r: row["cert_size"]=len(r["mus"]); row["mixed"]=r["mixed"]; row["cert"]=r["mus"] if len(r["mus"])<=12 else None
log(row)
