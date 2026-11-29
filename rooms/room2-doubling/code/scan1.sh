O=../data/anch_attr.jsonl
r(){ timeout 1200 python3 anch.py "$@" --out $O; }
# attribution at M=16, majB, vB=0
r --M 16 --PA 1,2 --vB 0 --majB          # A anchors only
r --M 16 --PB 6,7 --vB 0 --majB          # B anchors only, odd gap
r --M 16 --PB 6,8 --vB 0 --majB          # B anchors only, even gap
r --M 16 --PB 7 --vB 0 --majB            # single B anchor
r --M 16 --PB 2,3 --vB 0 --majB
r --M 16 --PB 13,16 --vB 0 --majB
r --M 16 --PB 4,12 --vB 0 --majB
