O=../data/anch_oddpairs.jsonl
for p in 1,2 3,8 7,8 2,5 5,12; do timeout 3000 python3 anch.py --M 24 --PB $p --vB 0 --majB --out $O; done
