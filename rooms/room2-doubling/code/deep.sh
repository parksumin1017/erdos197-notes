for a in "16 4 0.30 8" "16 4 0.25 8" "16 5 0.30 8" "16 5 0.25 8" "16 6 0.25 8"; do set -- $a; timeout 3500 python3 chain.py $1 $2 $3 $4; done
