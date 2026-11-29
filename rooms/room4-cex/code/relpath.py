"""relpath.py -- rewrite hardcoded /root/gapafford_cex paths in the given .py files into script-relative ones.
_ROOT = directory of the script (code/ in the repo); _DATA = ../data if that holds witness/ (repo layout),
else _ROOT (the original flat work directory).  usage: python3 relpath.py file.py ..."""
import re, sys
HDR = ("import os as _os\n"
       "_ROOT = _os.path.dirname(_os.path.abspath(__file__))\n"
       "_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))\n"
       "         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)\n")
P = '/root/gapafford_cex'
for fn in sys.argv[1:]:
    s = open(fn).read()
    if P not in s or '_ROOT = _os.path' in s: continue
    s = s.replace("sys.path.insert(0,'%s')" % P, "sys.path.insert(0,{_ROOT!r})", 1) if 'f"import sys; sys.path.insert' in s else s
    s = s.replace("'%s'" % P, '_ROOT')
    for scr in ('chain.py', 'mus3.py'):
        s = s.replace('"%s/%s"' % (P, scr), '_ROOT + "/%s"' % scr)
    s = re.sub(r'\bf(["\'])' + re.escape(P), lambda m: 'f' + m.group(1) + '{_DATA}', s)
    s = re.sub(r'(?<![\w{])(["\'])' + re.escape(P), lambda m: '_DATA + ' + m.group(1), s)
    assert P not in s, (fn, [l for l in s.splitlines() if P in l])
    lines = s.split('\n'); k = next(i for i, l in enumerate(lines) if l.startswith(('import ', 'from ')))
    lines.insert(k, HDR.rstrip('\n'))
    open(fn, 'w').write('\n'.join(lines))
    print('rewrote', fn)
