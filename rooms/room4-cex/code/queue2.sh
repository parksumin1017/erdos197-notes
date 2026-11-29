cd /root/gapafford_cex
timeout 3600 python3 chain.py 16 4 --payer --su --diffuse --eager > logs/q2_c16_4p.log 2>&1
timeout 3600 python3 chain.py 16 4 --su --diffuse --eager > logs/q2_c16_4f.log 2>&1
