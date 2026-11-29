C="$(cd "$(dirname "$0")" && pwd)"; if [ -d "$C/../data/witness" ]; then cd "$C/../data"; else cd "$C"; fi
while pgrep -f queue6.sh >/dev/null; do sleep 15; done
timeout 1200 python3 "$C"/chain.py 16 3 --su --diffuse --eager --asplit 4,8 --tag _h48 > logs/q7_a.log 2>&1
timeout 1200 python3 "$C"/chain.py 16 3 --payer --su --diffuse --eager --asplit 4,8 --asplit_min 8 --tag _h48m8 > logs/q7_b.log 2>&1
timeout 1800 python3 "$C"/chain.py 24 3 --payer --su --diffuse --eager --asplit 4,8 --tag _h48 > logs/q7_c.log 2>&1
timeout 1800 python3 "$C"/chain.py 24 3 --su --diffuse --eager --asplit 4,8 --tag _h48 > logs/q7_d.log 2>&1
