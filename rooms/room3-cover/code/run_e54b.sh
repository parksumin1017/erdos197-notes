# one instance per (family, team, h): the residue r mod q with the most reflectors; 900 s each
fam=$1; eps=$2
for X in A B; do for h in 9 10 11 12; do
  q=$((1 << (h - 8)))
  r=$(python3 -c "
import sys; sys.path.insert(0,'export')
from e54_exact_window import rot4_colour
from theoremC import colour
col = rot4_colour(14) if '$fam'=='rot4' else colour('$fam','$eps',1,14)[0]
print(max(range($q), key=lambda r: sum(1 for z in range(1,65) if col[z]=='$X' and z%$q==r)))")
  EAGER_MAX=240 timeout 1000 python3 e54_exact_window.py $fam $eps 1 $X $h $q $r 900
done; done
