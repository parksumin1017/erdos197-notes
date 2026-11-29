C="$(cd "$(dirname "$0")" && pwd)"; if [ -d "$C/../data/witness" ]; then cd "$C/../data"; else cd "$C"; fi
P=$1; Q=$2
timeout 2600 python3 "$C"/cegar.py 12 --shrink --tl 2400 --fixB1 $P > logs/cg12_$P.log 2>&1
timeout 2600 python3 "$C"/cegar.py 12 --shrink --tl 2400 --fixB1 $Q > logs/cg12_$Q.log 2>&1
