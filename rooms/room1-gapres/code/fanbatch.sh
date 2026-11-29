for g in $1; do for c in "0.27 0.35" "0.34 0.43" "0.42 0.51"; do python3 fansweep.py $g $c; done; done
