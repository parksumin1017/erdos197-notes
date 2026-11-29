cd /root/gapafford_cex
timeout 1800 python3 chain.py 16 3 --payer --su --diffuse --eager --asplit 4 --tag _h4 > logs/q3_a.log 2>&1
timeout 1800 python3 chain.py 16 3 --su --diffuse --eager --asplit 4 --tag _h4 > logs/q3_b.log 2>&1
timeout 3600 python3 chain.py 16 4 --su --diffuse --eager --asplit 4,8 --tag _h48 > logs/q3_c.log 2>&1
timeout 3600 python3 chain.py 16 4 --payer --su --diffuse --eager --asplit 4,8 --tag _h48 > logs/q3_d.log 2>&1
