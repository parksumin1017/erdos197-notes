#!/bin/bash
cd "$(dirname "$0")"
for M in 8 16 32; do for p in 0.0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9; do
  timeout 3600 python3 theoremC_gen.py $M 4 $p > /dev/null 2>&1 || echo "fail $M $p" >> logs/theoremC_fail.txt
done; done
for M in 8 16 32; do for p in 0.0 0.5; do
  timeout 3600 python3 theoremC_gen.py $M 4 $p --room3 > /dev/null 2>&1 || echo "fail room3 $M $p" >> logs/theoremC_fail.txt
done; done
echo done > logs/theoremC_done.txt
