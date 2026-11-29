O=../data/anch_pattern.jsonl
r(){ timeout 3000 python3 anch.py "$@" --out $O; }
for p in 1,2 6,7; do
 for pat in MmM mMm MMm mMM; do
  r --M 16 --PB $p --vB 0 --patB $pat
 done
done
r --M 16 --vB 0 --patB MmM          # unanchored control
r --M 16 --vB 0 --patB mMm
