O=../data/anch_oddpairs.jsonl
M=$1; G=$2
for g in $(seq 2 $G); do for f in $(seq 1 $((g-1))); do
 if [ $(( (g-f)%2 )) -eq 1 ]; then timeout 1800 python3 anch.py --M $M --PB $f,$g --vB 0 --majB --out $O; fi
done; done
