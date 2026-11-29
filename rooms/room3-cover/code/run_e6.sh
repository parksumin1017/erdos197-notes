#!/bin/bash
cd ~/gapafford_lp
for L in none quad quad+quint; do timeout 5000 python3 e6_lift.py 12 3 rand 0.34 1 price $L 0 2>/dev/null | grep '^{' >> logs/e6.log; done
timeout 1500 python3 e1_price.py 12 rand 0.34 1 600 1 2>/dev/null | grep '^{' >> logs/e6.log
echo DONE >> logs/e6.log
