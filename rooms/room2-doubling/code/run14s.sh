#!/bin/sh
cd /home/claude/gapafford/exp
S="win=0.58:0.5 ph0=0.05"
( while [ ! -s ../data/j14_D3.log ]; do sleep 20; done
  python3 jchain.py 8 5 0.12 4 1800 $S tag=S8 diag=3 > ../data/j14_S8.log 2>&1
  python3 jchain.py 16 5 0.12 4 1800 $S tag=S16 diag=3 > ../data/j14_S16.log 2>&1 ) &
( while [ ! -s ../data/j14_W16.log ]; do sleep 20; done
  python3 jchain.py 32 5 0.12 4 2400 $S tag=S32 diag=3 > ../data/j14_S32.log 2>&1 ) &
wait
echo done > ../data/j14_s.done
