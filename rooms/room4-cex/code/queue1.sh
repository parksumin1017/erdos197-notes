C="$(cd "$(dirname "$0")" && pwd)"; if [ -d "$C/../data/witness" ]; then cd "$C/../data"; else cd "$C"; fi
timeout 1800 python3 "$C"/payment.py 16 3 1 1 ABA 0 > logs/q1_pay16_3.log 2>&1
timeout 3600 python3 "$C"/payment.py 24 3 1 1 ABA 0 > logs/q1_pay24_3.log 2>&1
timeout 5400 python3 "$C"/payment.py 32 3 1 1 ABA 0 > logs/q1_pay32_3.log 2>&1
