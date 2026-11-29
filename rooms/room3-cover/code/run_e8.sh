#!/bin/bash
# queue for round 3: (1) K=5 chains, (2) lat3 at M0=24, (3) prefix (reversal-breaking) modes. rows -> data/e8_chain.jsonl
cd ~/gapafford_lp

run(){ echo "== $*" >> logs/e8.err; timeout 6000 python3 "$@" 2>>logs/e8.err | grep '^{' >> logs/e8.log; }
run e8_chain.py 8 5 rand 0.34 1 none 300 1 1
for p in min far next all; do run e8_chain.py 8 5 rand 0.34 1 $p 300 1 1; done
run e5_demand.py 24 4 lat3 0.3 1 1200 0
run e8_chain.py 8 5 lat3 0.3 1 none 300 0 0
run e8_chain.py 8 5 rand 0.25 1 none 300 0 0
echo DONE >> logs/e8.log
