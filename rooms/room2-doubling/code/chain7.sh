until ! pgrep -f "scan6.sh|scan5.sh" >/dev/null; do sleep 5; done
bash scan7.sh > ../data/scan7.log 2>&1
