"""Drop-in replacement for rup_check.check using the C port (rupc). Same algorithm."""
import subprocess, tempfile, os
def check(cnf, proof_lines):
    nv = max([abs(l) for c in cnf for l in c] + [abs(int(x)) for ln in proof_lines for x in ln.split() if x not in ('d',)] + [1])
    fd, path = tempfile.mkstemp(suffix='.rup', dir='/tmp'); 
    with os.fdopen(fd, 'w') as f:
        f.write(f'p {nv}\n')
        for c in cnf: f.write(' '.join(map(str, c)) + ' 0\n')
        f.write('proof\n')
        for ln in proof_lines: f.write(ln.strip() + '\n')
    try:
        out = subprocess.run([os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rupc'), path], capture_output=True, text=True).stdout.strip()
    finally: os.unlink(path)
    return out == 'OK'
