#!/bin/bash
# alternating censor at horizon 8192 (room for 4-step chains from seeds > 256). rows -> data/e16_s5alt.jsonl
cd ~/gapafford_lp
timeout 3600 python3 e16_s5alt.py alt 8192 3 64 256 3300 4 > logs/e16_alt8192_D3.log 2>&1
timeout 3600 python3 e16_s5alt.py alt 8192 4 64 256 3300 4 > logs/e16_alt8192_D4.log 2>&1
echo DONE > logs/e16b.done
