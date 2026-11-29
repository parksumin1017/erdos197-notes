C="$(cd "$(dirname "$0")" && pwd)"; if [ -d "$C/../data/witness" ]; then cd "$C/../data"; else cd "$C"; fi
while pgrep -f "mus3.py" >/dev/null; do sleep 20; done
timeout 2000 python3 "$C"/mus3.py 8 5 3,4,8 "asplit mod3 B1;asplit mod4 B1;asplit mod8 B2;asplit mod8 B3;diffuse B0;diffuse B3;su B B1;su B B2;su B B3" keep >> logs/r9_K1_minus_m3B3.log 2>&1
timeout 2000 python3 "$C"/mus3.py 8 5 3,4,8 "asplit mod3 B3;asplit mod4 B1;asplit mod8 B2;asplit mod8 B3;diffuse B0;diffuse B3;su B B1;su B B2;su B B3" keep >> logs/r10_K1_minus_m3B1.log 2>&1
