#!/bin/bash
# lat3 delta bounds at larger M0 (position model; time-limited => [bound, incumbent])
cd ~/gapafford_lp
timeout 4000 python3 e10_posdemand.py 40 3 lat3 0.3 1 3000 0 > logs/e10_lat3_40_k3.log 2>&1
timeout 4000 python3 e10_posdemand.py 40 4 lat3 0.3 1 3000 0 > logs/e10_lat3_40_k4.log 2>&1
timeout 4000 python3 e10_posdemand.py 48 4 lat3 0.3 1 3000 0 > logs/e10_lat3_48_k4.log 2>&1
echo DONE > logs/e12a.done
