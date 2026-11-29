for f in adapt_fanstate_0.jsonl adapt_fanstate_even_0.jsonl; do python3 -c "
import json,sys
td=0;pr=0;fails=[];cs={}
for l in open('$f'):
    d=json.loads(l)
    if 'tile_done' in d: td+=1
    if 'proved' in d: pr+=len(d['proved'])
    if 'FAIL' in d: fails.append((d['FAIL'],len(d['res'])))
    if 'certsample' in d: cs[d['status']]=cs.get(d['status'],0)+1
print('$f','tiles done',td,'/48','proofs',pr,'certsamples',cs,'FAIL',fails[:3])"; done
