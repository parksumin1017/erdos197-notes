import gzip, json, copy, random
from certcheck import check
cert=json.load(gzip.open('certs/t1.json.gz','rt'))
tests={}
c=copy.deepcopy(cert); 
for j in c['just']:
    if j[0]=='anchor': j[2]=[5,0,0,0]; break
tests['fake anchor']=c
c=copy.deepcopy(cert); pts=[tuple(p) for p in c['pts']]
# F with reflection outside: pick c = lowest point, w = highest point (2c-w far below window)
c['just'].append(['F', list(pts[0]), list(pts[-1])]); tests['flood reflection outside W']=c
c=copy.deepcopy(cert)
for j in c['just']:
    if j[0]=='ap': j[2]=[j[2][0]+2]+j[2][1:]; break
tests['ap with unnamed/invalid midpoint']=c
c=copy.deepcopy(cert); c['proof']=c['proof'][len(c['proof'])//2:]; tests['truncated proof (first half removed)']=c
c=copy.deepcopy(cert); c['just']=[j for j in c['just'] if j[0]!='anchor']; tests['anchor justifications removed']=c
for name,cc in tests.items():
    ok,errs,S=check(cc); print(f'{name:40s} -> {"OK (BAD!)" if ok else "FAIL (good)"} {errs[:1]}')
