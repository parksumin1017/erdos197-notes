import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import subprocess, sys, json
cells=[(3,3,"3,4,8"),(3,3,"3,4"),(3,3,""),(3,6,"3,4,8"),(3,6,"3,4"),(4,4,"3,4"),(4,4,"3,4,8"),(4,8,"3,4,8"),(4,8,"3,4"),(5,5,"3,4"),(5,5,"3,4,8"),(5,5,""),(5,10,"3,4,8"),(5,10,"3,4"),(6,6,"3,4"),(6,6,"3,4,8"),(6,6,""),(6,12,"3,4,8"),(6,12,"3,4")]
part=int(sys.argv[1])
for j,(g,f,mods) in enumerate(cells):
    if j%2!=part: continue
    cmd=["timeout","600","python3",_ROOT + "/chain.py","8","5","--diffuse","--eager","--gap",str(g),"--minfrac",str(f),"--tag",f"_gridB_ctrl_nosu_g{g}_f{f}_m{mods.replace(',','')}"]
    if mods: cmd+=["--asplit",mods]
    subprocess.run(cmd,capture_output=True)
