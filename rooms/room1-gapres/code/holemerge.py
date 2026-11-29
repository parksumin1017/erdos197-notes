import json, sys, glob
prefix=sys.argv[1]; st=json.load(open(f'/home/claude/ca/e197/{prefix}.0')); n=0
for f in glob.glob(f'/home/claude/ca/e197/holefill_{prefix}_*.jsonl'):
    for line in open(f):
        c,p,S=json.loads(line)
        if p and [c,p,S] not in st['done']: st['done'].append([c,p,S]); n+=1
json.dump(st,open(f'/home/claude/ca/e197/{prefix}.0','w')); print('merged',n)
