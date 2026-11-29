#!/bin/sh
cd /home/claude/gapafford/exp
P="8 5 0.25 4 1800"
python3 jchain.py $P tag=A_noF_YX diag=2 > ../data/j14_A.log 2>&1 &
python3 jchain.py $P d=2 tag=B_F_YX diag=2 > ../data/j14_B.log 2>&1 &
wait
python3 jchain.py $P teams=Y tag=C_noF_Y diag=2 > ../data/j14_C.log 2>&1 &
python3 jchain.py $P d=2 teams=Y tag=D_F_Y diag=2 > ../data/j14_D.log 2>&1 &
wait
echo done > ../data/j14_a.done
