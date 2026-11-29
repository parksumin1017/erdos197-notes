#!/bin/sh
cd /home/claude/gapafford/exp
W="win=0.55:0.5 ph0=0.05"
( while [ ! -f ../data/j14_a.done ]; do sleep 20; done
  python3 jchain.py 8 5 0.15 4 1800 $W tag=W8 diag=3 > ../data/j14_W8.log 2>&1
  python3 jchain.py 16 5 0.15 4 1800 $W tag=W16 diag=3 > ../data/j14_W16.log 2>&1 ) &
( while [ ! -s ../data/j14_D3.log ]; do sleep 20; done
  python3 jchain.py 32 5 0.15 4 2400 $W tag=W32 diag=3 > ../data/j14_W32.log 2>&1 ) &
wait
echo done > ../data/j14_w.done
