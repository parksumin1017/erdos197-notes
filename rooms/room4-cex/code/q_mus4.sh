C="$(cd "$(dirname "$0")" && pwd)"; if [ -d "$C/../data/witness" ]; then cd "$C/../data"; else cd "$C"; fi
while pgrep -f q_mus3.sh >/dev/null; do sleep 20; done
K1="asplit mod3 B1;asplit mod3 B3;asplit mod4 B1;asplit mod8 B2;asplit mod8 B3;diffuse B0;diffuse B3;su B B1;su B B2;su B B3"
timeout 2400 python3 "$C"/mus3.py 8 5 3,4,8 "$K1" keep >> logs/r6_mus4.log 2>&1
