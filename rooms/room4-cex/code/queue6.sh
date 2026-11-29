C="$(cd "$(dirname "$0")" && pwd)"; if [ -d "$C/../data/witness" ]; then cd "$C/../data"; else cd "$C"; fi
timeout 1800 python3 "$C"/chain.py 16 3 --payer --su --diffuse --eager --asplit 4,8 --tag _h48 > logs/q6_a.log 2>&1
timeout 1800 python3 "$C"/chain.py 16 4 --payer --su --diffuse --eager --asplit 4 --tag _h4 > logs/q6_b.log 2>&1
timeout 1800 python3 "$C"/chain.py 16 4 --payer --su --diffuse --eager --asplit 8 --tag _h8 > logs/q6_c.log 2>&1
