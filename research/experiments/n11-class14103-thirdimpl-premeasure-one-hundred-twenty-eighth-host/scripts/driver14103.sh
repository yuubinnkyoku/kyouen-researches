#!/bin/bash
# driver13758.sh <deadline-epoch> [maxcap]
# Adapted from the 93rd-host stream2.sh (same protocol: 15M cap, 30M escalation,
# pair runs node-identical excl wallS, deadline checked before every node run).
DL="$1"; MAXCAP="${2:-30000000}"; cd /home/user/lane60/work
Q="scen/queue14103.csv"
RATE=325000; [ -s out14103/rate.txt ] && RATE=$(cat out14103/rate.txt)
est() { echo $(( $1 / RATE + 5 )); }
while IFS=, read -r row lo hi legal; do
  [ -z "$row" ] && continue
  [ -s "out14103/${row}.B" ] && continue
  for cap in 15000000 30000000; do
    [ "$cap" -gt "$MAXCAP" ] && break
    if [ ! -s "out14103/${row}.A.$cap" ]; then
      NOW=$(date +%s); E=$(est $cap)
      if [ $(( NOW + E )) -ge "$DL" ]; then echo "STOP_TIME row=$row cap=$cap" >> batch14103.log; exit 0; fi
      T0=$(date +%s)
      node third_impl.js --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "out14103/${row}.A.$cap"
      T1=$(date +%s)
      EXP=$(cut -d, -f7 "out14103/${row}.A.$cap" 2>/dev/null)
      if [ -n "$EXP" ] && [ "$EXP" -gt 100000 ] && [ $(( T1 - T0 )) -gt 0 ]; then
        IR=$(( EXP / (T1 - T0) ))
        [ "$IR" -lt "$RATE" ] && { echo "$IR" > out14103/rate.txt; RATE=$IR; }
      fi
    fi
    res=$(cut -d, -f6 "out14103/${row}.A.$cap" 2>/dev/null)
    if [ "$res" = "1" ] || [ "$res" = "2" ]; then
      NOW=$(date +%s); E=$(est $cap)
      if [ $(( NOW + E )) -ge "$DL" ]; then echo "STOP_TIME_B row=$row" >> batch14103.log; exit 0; fi
      node third_impl.js --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "out14103/${row}.B"
      if [ "$(cut -d, -f1-8,10- out14103/${row}.A.$cap)" = "$(cut -d, -f1-8,10- out14103/${row}.B)" ]; then
        echo "$row PAIR_MATCH cap=$cap result=$res exp=$EXP" >> batch14103.log
      else
        echo "$row PAIR_MISMATCH cap=$cap" >> batch14103.log
      fi
      break
    fi
    [ ! -s "out14103/${row}.A.$cap" ] && rm -f "out14103/${row}.A.$cap"
    [ "$cap" -eq "$MAXCAP" ] && [ "$res" = "0" ] && echo "$row INDET_at_$cap" >> batch14103.log
  done
done < "$Q"
echo "QUEUE_DONE" >> batch14103.log
