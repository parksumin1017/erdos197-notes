#!/bin/bash
# batch e1 (single anchor price, LP vs IP). resumable: rows append to data/e1_price.jsonl
cd ~/gapafford_lp
for M0 in 16 24 32; do
 for shape in rand altw lat3; do
  for rho in 0.2 0.3; do
   for seed in 1 2; do
    [ "$shape" = lat3 ] && [ "$rho" != 0.3 ] && continue
    for par in 1; do
     secs=120; [ $M0 = 24 ] && secs=400; [ $M0 = 32 ] && secs=0
     timeout 1500 python3 e1_price.py $M0 $shape $rho $seed $secs $par 2>/dev/null | grep '^{' >> logs/e1.log
    done
   done
  done
 done
done
echo DONE >> logs/e1.log
