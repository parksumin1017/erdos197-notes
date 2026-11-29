#!/bin/bash
cd "$(dirname "$0")"
for obj in prefix pred; do for c in 0.0 0.5 rot4; do for T in B A; do
  timeout 7200 python3 tc_grow.py 8 $c $T 4 6 $obj >> logs/tc_grow.out 2>&1 || echo "stop $obj $c $T" >> logs/tc_grow.out
done; done; done
echo done >> logs/tc_grow.out
