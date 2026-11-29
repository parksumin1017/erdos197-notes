C="$(cd "$(dirname "$0")" && pwd)"; if [ -d "$C/../data/witness" ]; then cd "$C/../data"; else cd "$C"; fi
for d in "asplit mod3 B1" "asplit mod3 B2" "asplit mod3 B3"; do timeout 2400 python3 "$C"/mus3.py 8 5 3,4,8 "$d" >> logs/r3_mus3.log 2>&1; done
