import os as _os
_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_DATA = (_os.path.normpath(_os.path.join(_ROOT, '..', 'data'))
         if _os.path.isdir(_os.path.join(_ROOT, '..', 'data', 'witness')) else _ROOT)
import subprocess, sys
K2=["asplit mod3 B1","asplit mod4 B1","asplit mod8 B2","asplit mod8 B3","diffuse B0","diffuse B3","su B B1","su B B2","su B B3"]
idx=[int(x) for x in sys.argv[1].split(',')]
for i in idx:
    keep=";".join(g for j,g in enumerate(K2) if j!=i)
    tag="K2minus_"+K2[i].replace(" ","_")
    with open(f"{_DATA}/logs/k2_{i}.log","w") as f:
        subprocess.run(["timeout","3000","python3",_ROOT + "/mus3.py","8","5","3,4,8",keep,"keep",tag],stdout=f,stderr=subprocess.STDOUT)
