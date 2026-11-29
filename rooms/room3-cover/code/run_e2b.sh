#!/bin/bash
# e2 ledger, rho = 1/3 trend in M0. stage logs in logs/e2b.err
cd ~/gapafford_lp
run(){ echo "== $*" >> logs/e2b.err; timeout 7000 python3 e2_ledger.py "$@" 2>>logs/e2b.err | grep '^{' >> logs/e2b.log; }
for s in 1 2 3; do run 12 4 rand 0.34 $s fund 300; done
for s in 1 2; do run 12 4 rand 0.25 $s fund 300; done
run 12 4 altw 0.3 1 fund 300
run 12 4 lat3 0.3 1 fund 300
for s in 1 2; do NO_IP_FUND=1 run 16 4 rand 0.34 $s fund 600; done
echo DONE >> logs/e2b.log
