C="$(cd "$(dirname "$0")" && pwd)"; if [ -d "$C/../data/witness" ]; then cd "$C/../data"; else cd "$C"; fi
while pgrep -f queue7.sh >/dev/null; do sleep 15; done
timeout 2400 python3 "$C"/chain.py 16 4 --su --diffuse --eager --asplit 4 --asplit_min 8 --tag _h4m8 > logs/q9_a.log 2>&1
