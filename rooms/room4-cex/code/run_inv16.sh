#!/bin/bash
cd "$(dirname "$0")"
for p in 0.0 0.5; do for T in B A; do
  timeout 900 python3 tc_inv_rc2.py 16 $p $T 1 >> logs/tc_inv16.out 2>&1 || echo "timeout M16 $p $T anchor1" >> logs/tc_inv16.out
done; done
for p in 0.0 0.5; do for T in B A; do
  timeout 2400 python3 tc_inv_rc2.py 16 $p $T 12 >> logs/tc_inv16.out 2>&1 || echo "timeout(2400s) M16 $p $T anchors12" >> logs/tc_inv16.out
done; done
echo done >> logs/tc_inv16.out
