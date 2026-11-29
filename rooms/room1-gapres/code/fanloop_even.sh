k=$1
while python3 -c "import json,sys; s=json.load(open('fanstate_even.$k')); sys.exit(0 if s['pending'] else 1)"; do
  if ! pgrep -f "fanjobs.py run fanstate_even.$k" >/dev/null; then python3 fanjobs.py run fanstate_even.$k 1700 3 >> fje$k.log 2>&1; fi
  sleep 5
done
echo "worker $k finished" >> fje$k.log
