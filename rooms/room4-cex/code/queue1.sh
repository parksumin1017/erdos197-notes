cd /root/gapafford_cex
timeout 1800 python3 payment.py 16 3 1 1 ABA 0 > logs/q1_pay16_3.log 2>&1
timeout 3600 python3 payment.py 24 3 1 1 ABA 0 > logs/q1_pay24_3.log 2>&1
timeout 5400 python3 payment.py 32 3 1 1 ABA 0 > logs/q1_pay32_3.log 2>&1
