"""chart_wh_table.py -- print the chart_wh landscape: per R, e, hole type, the 16 hole positions phi = k/16 (U/S)."""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from theoremC_gen import LOGS
N = int(sys.argv[1]) if len(sys.argv) > 1 else 128
rows = [json.loads(l) for l in open(os.path.join(LOGS, 'chart_wh.jsonl'))]
rows = [r for r in rows if r['N'] == N and r['tag'] != 'check']
for e in sorted({r['e'] for r in rows}):
    print('=== N =', N, 'e =', e, '(phi = 0/16 ... 15/16)')
    for Rn in sorted({str(r['R']) for r in rows}):
        out = []
        for tag in ['none', 'one w=0.0625', 'one w=0.125', 'one w=0.25', 'two w=1/8 apart 1/2']:
            rs = sorted([r for r in rows if str(r['R']) == Rn and r['e'] == e and r['tag'] == tag], key=lambda r: r['holes'][0][0] if r['holes'] else 0)
            if not rs: continue
            out.append(('none' if tag == 'none' else tag.replace('one ', '').replace('two w=1/8 apart 1/2', '2x1/8')) + ':' + ''.join(r['result'][0] for r in rs))
        print(Rn, '  '.join(out))
