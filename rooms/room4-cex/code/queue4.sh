cd /root/gapafford_cex
timeout 1500 python3 chain.py 8 5 --payer --su --diffuse --eager --tag _ext5 > logs/q4_a.log 2>&1
timeout 1500 python3 chain.py 24 3 --payer --su --diffuse --eager > logs/q4_b.log 2>&1
timeout 2400 python3 chain.py 32 3 --payer --su --diffuse --eager > logs/q4_c.log 2>&1
timeout 2400 python3 chain.py 32 3 --payer --su --diffuse --eager --asplit 4,8 --tag _h48 > logs/q4_d.log 2>&1
