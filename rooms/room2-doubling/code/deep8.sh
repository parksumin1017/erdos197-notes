for a in "8 3 0.30 4" "8 4 0.30 4" "8 5 0.30 4" "8 4 0.25 4" "8 5 0.25 4" "8 6 0.25 4" "8 6 0.30 4"; do set -- $a; timeout 2400 python3 chain2.py $1 $2 $3 $4 2>/dev/null; done
