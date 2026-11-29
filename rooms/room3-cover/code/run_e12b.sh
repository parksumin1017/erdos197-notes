#!/bin/bash
cd ~/gapafford_lp
timeout 3600 python3 e10_posdemand.py 48 3 lat3 0.3 1 2700 0 > logs/e10_lat3_48_k3.log 2>&1
HINT=1 timeout 3600 python3 e10_posdemand.py 48 4 lat3 0.3 1 2700 0 > logs/e10_lat3_48_k4_hint.log 2>&1
echo DONE > logs/e12b.done
