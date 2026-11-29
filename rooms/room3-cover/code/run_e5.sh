#!/bin/bash
# e5: forced value-demand + Hall ratio.  rows -> data/e5_demand.jsonl, logs/e5.log
cd ~/gapafford_lp
run(){ echo "== $*" >> logs/e5.err; timeout 4000 python3 e5_demand.py "$@" 2>>logs/e5.err | grep '^{' >> logs/e5.log; }
for rho in 0.2 0.25 0.34; do for s in 1 2; do run 8 4 rand $rho $s 60 1; done; done
for rho in 0.2 0.25 0.34; do for s in 1 2; do run 12 4 rand $rho $s 300 1; done; done
run 12 4 altw 0.3 1 300 1; run 12 4 lat3 0.3 1 300 1
for rho in 0.34 0.25; do for s in 1 2; do run 16 4 rand $rho $s 900 0; done; done
run 16 4 altw 0.3 1 900 0; run 16 4 lat3 0.3 1 900 0
echo DONE >> logs/e5.log
