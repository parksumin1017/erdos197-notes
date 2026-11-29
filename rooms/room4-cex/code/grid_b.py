import subprocess, sys, itertools
jobs = []
for g in (3, 4, 5, 6):
    for f in (g, 2 * g):
        for mods in ("3,4,8", "3,4", ""):
            jobs.append((g, f, mods))
part = int(sys.argv[1]); nparts = int(sys.argv[2])
for j, (g, f, mods) in enumerate(jobs):
    if j % nparts != part: continue
    cmd = ["timeout", "1200", "python3", "/root/gapafford_cex/chain.py", "8", "5", "--su", "--diffuse", "--eager",
           "--gap", str(g), "--minfrac", str(f), "--tag", f"_gridB_g{g}_f{f}_m{mods.replace(',','')}"]
    if mods: cmd += ["--asplit", mods]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 and "verdict" not in r.stdout:
        subprocess.run(["python3", "-c", f"import sys; sys.path.insert(0,'/root/gapafford_cex'); from cex import log; log({{'exp':'gridB','M':8,'L':5,'gap':{g},'minfrac':{f},'asplit':'{mods}','verdict':'TIMEOUT/KILLED'}})"])
