C="$(cd "$(dirname "$0")" && pwd)"; if [ -d "$C/../data/witness" ]; then cd "$C/../data"; else cd "$C"; fi
timeout 3600 python3 "$C"/chain.py 16 4 --payer --su --diffuse --eager > logs/q2_c16_4p.log 2>&1
timeout 3600 python3 "$C"/chain.py 16 4 --su --diffuse --eager > logs/q2_c16_4f.log 2>&1
