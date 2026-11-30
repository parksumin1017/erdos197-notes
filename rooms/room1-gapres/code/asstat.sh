for f in asym_fanstate_0.jsonl asym_fanstate_even_0.jsonl; do python3 -c "
import json
L=[json.loads(l) for l in open('$f')]
F=[d for d in L if 'FAIL' in d]
print('$f','tiles',sum(1 for d in L if 'tile_done' in d),'/31 proofs',sum(len(d['proved']) for d in L if 'proved' in d),'fails',sum(len(d['res']) for d in F),'cs',[d['status'] for d in L if 'certsample' in d])"; done
