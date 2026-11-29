for base in det34 rand345; do for P in 64 16; do for team in A B; do
 for w in "9 12" "9 11" "10 12" "11 13" "12 14" "12 15" "13 15"; do python3 e36_eps01.py $base 1 $w $team $P; done
 timeout 3000 python3 e36_eps01.py $base 1 14 16 $team $P
done; done; done
