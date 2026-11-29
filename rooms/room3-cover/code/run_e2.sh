#!/bin/bash
# e2 fund (endogenous single-use ledger) queue; rows -> data/e2_ledger.jsonl, logs/e2.log
cd ~/gapafford_lp
# wait for e1 M0=16 part to finish (8 rows incl lat3)
while [ $(grep -c '"M0": 16' logs/e1.log) -lt 9 ]; do sleep 20; done
pkill -f run_e1.sh; pkill -f e1_price.py
for cfg in "16 4 rand 0.3 1" "16 4 rand 0.2 1" "16 4 altw 0.3 1" "16 4 lat3 0.3 1" "16 4 rand 0.3 2"; do
  timeout 3000 python3 e2_ledger.py $cfg fund 300 2>/dev/null | grep '^{' >> logs/e2.log
done
for cfg in "24 4 rand 0.3 1" "24 4 altw 0.3 1" "32 4 rand 0.3 1"; do
  timeout 5000 python3 e2_ledger.py $cfg fund 0 2>/dev/null | grep '^{' >> logs/e2.log
done
echo DONE >> logs/e2.log
