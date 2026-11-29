cd /root/gapafford_cex
while true; do
  for f in $(ls -tr witness/s4_M12_*.json); do
    n=$(basename $f)
    grep -qx "$n" logs/ext5_done.txt 2>/dev/null && continue
    grep -qx "$n" logs/ext5_timeout.txt 2>/dev/null && continue
    timeout 1200 python3 ext5.py $f >> logs/ext5.log 2>&1 || { echo $n >> logs/ext5_timeout.txt; python3 -c "
import sys; sys.path.insert(0,'.'); from cex import log; log({'exp':'ext5','witness':'$n','su_B':'TIMEOUT 1200 s (process)'})" ; }
  done
  sleep 60
done
