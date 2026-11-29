#!/bin/bash
# finish the stopped horizon-8192 alternating censor runs (uncapped minority gaps). rows -> data/e16_s5alt.jsonl
cd ~/gapafford_lp
timeout 4200 python3 e16_s5alt.py alt 8192 3 64 256 3900 4 0 > logs/e16_alt8192_D3.log 2>&1
timeout 4200 python3 e16_s5alt.py alt 8192 4 64 256 3900 4 0 > logs/e16_alt8192_D4.log 2>&1
echo DONE > logs/e16c.done
