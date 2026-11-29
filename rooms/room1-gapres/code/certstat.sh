python3 -c "
import json,collections,glob
c=collections.Counter()
for f in glob.glob('certall_[01].jsonl'):
  for l in open(f): c[json.loads(l)['status']]+=1
print(dict(c), sum(c.values()),'/ 25352')"
