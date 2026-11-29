O=../data/anch_nobudget.jsonl
r(){ timeout 3000 python3 anch.py "$@" --out $O; }
r --M 16 --PB 1,2 --majB            # B majority in all 3 blocks, NO budgets anywhere
r --M 16 --PB 3,8 --majB
r --M 16 --PB 6,7 --majB
r --M 16 --PB 2,4 --majB            # even-gap control
