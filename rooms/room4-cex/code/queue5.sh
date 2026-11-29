C="$(cd "$(dirname "$0")" && pwd)"; if [ -d "$C/../data/witness" ]; then cd "$C/../data"; else cd "$C"; fi
while pgrep -f queue4.sh >/dev/null; do sleep 20; done
timeout 2000 python3 "$C"/chain.py 16 4 --payer --su --diffuse --eager --fix witness/chain_M16_L3_ABA_p1_as_su1_d1_eager.json --tag _ext_from_L3 > logs/q5_a.log 2>&1
timeout 2000 python3 "$C"/chain.py 16 4 --payer --su --diffuse --eager --fix witness/chain_M16_L3_ABA_p1_as4_su1_d1_h4.json --asplit 4 --tag _ext_from_L3h4 > logs/q5_b.log 2>&1
