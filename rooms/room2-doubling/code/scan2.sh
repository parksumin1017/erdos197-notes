O=../data/anch_Z.jsonl
r(){ timeout 1800 python3 anch.py "$@" --out $O; }
r --M 16 --Z 8                       # no budgets at all, const bounds
r --M 16 --Z 8 --vB 0 --majB         # majb
r --M 16 --Z 8 --vB 0                # asym
r --M 16 --Z 8 --bal                 # no budgets, balanced
r --M 16 --Z 16 --bal
r --M 24 --Z 8 --vB 0 --majB
r --M 24 --Z 8 --bal
