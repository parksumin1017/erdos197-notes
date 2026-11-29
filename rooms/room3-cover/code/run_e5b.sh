#!/bin/bash
cd ~/gapafford_lp
# wait until M0=12 rows done (8 rows of M0=12), then replace the M0=16 tail with a reduced set
while [ $(grep -c '"M0": 12' logs/e5.log) -lt 8 ]; do sleep 30; done
pkill -f run_e5.sh; pkill -f e5_demand.py; sleep 2
run(){ echo "== $*" >> logs/e5.err; timeout 4000 python3 e5_demand.py "$@" 2>>logs/e5.err | grep '^{' >> logs/e5.log; }
run 16 4 rand 0.34 1 600 0
run 16 4 lat3 0.3 1 600 0
run 16 4 rand 0.25 1 600 0
run 16 4 rand 0.34 2 600 0
# then demand-side LP price scaling (single anchor, K=3), LP only
for M0 in 24 32; do timeout 4000 python3 e1_price.py $M0 rand 0.3 1 0 1 2>/dev/null | grep '^{' >> logs/e1.log; done
timeout 4000 python3 e1_price.py 24 rand 0.3 1 900 1 2>/dev/null | grep '^{' >> logs/e1.log
echo DONE >> logs/e5.log
