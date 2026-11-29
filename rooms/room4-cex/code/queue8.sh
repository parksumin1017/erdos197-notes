cd /root/gapafford_cex
timeout 1500 python3 chain.py 16 4 --payer --su --diffuse --eager --asplit 4 --asplit_min 8 --tag _h4m8 > logs/q8_a.log 2>&1
timeout 1500 python3 chain.py 8 5 --payer --su --diffuse --eager --asplit 4 --asplit_min 8 --tag _h4m8 > logs/q8_b.log 2>&1
