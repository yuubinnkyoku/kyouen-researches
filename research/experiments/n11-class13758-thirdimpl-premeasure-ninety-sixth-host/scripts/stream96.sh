#!/bin/bash
# stream96.sh <queue-file> <deadline-epoch> <maxcap> <tag>
# 93rd-host protocol: per row cap ladder 15M/30M/60M, pass A + pass B, pair node-identity
Q="$1"; DL="$2"; MAXCAP="${3:-60000000}"; TAG="${4:-w}"
mkdir -p out
RATE=250000; [ -s out/rate.$TAG.txt ] && RATE=$(cat out/rate.$TAG.txt)
est() { echo $(( $1 / RATE + 5 )); }
while IFS=, read -r row lo hi legal; do
  [ -z "$row" ] && continue
  [ -s "out/${row}.B" ] && continue
  for cap in 15000000 30000000 60000000; do
    [ "$cap" -gt "$MAXCAP" ] && break
    if [ ! -s "out/${row}.A.$cap" ]; then
      NOW=$(date +%s); E=$(est $cap)
      if [ $(( NOW + E )) -ge "$DL" ]; then echo "$(date -u +%H:%M:%S) STOP_TIME row=$row cap=$cap" >> batch.$TAG.log; exit 0; fi
      T0=$(date +%s)
      node third_impl.js --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "out/${row}.A.$cap"
      T1=$(date +%s)
      EXP=$(cut -d, -f7 "out/${row}.A.$cap" 2>/dev/null)
      if [ -n "$EXP" ] && [ "$EXP" -gt 100000 ] && [ $(( T1 - T0 )) -gt 0 ]; then
        IR=$(( EXP / (T1 - T0) ))
        [ "$IR" -lt "$RATE" ] && { echo "$IR" > out/rate.$TAG.txt; RATE=$IR; }
      fi
    fi
    res=$(cut -d, -f6 "out/${row}.A.$cap" 2>/dev/null)
    if [ "$res" = "1" ] || [ "$res" = "2" ]; then
      NOW=$(date +%s); E=$(est $cap)
      if [ $(( NOW + E )) -ge "$DL" ]; then echo "$(date -u +%H:%M:%S) STOP_TIME_B row=$row" >> batch.$TAG.log; exit 0; fi
      node third_impl.js --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "out/${row}.B"
      if [ "$(cut -d, -f1-8,10- out/${row}.A.$cap)" = "$(cut -d, -f1-8,10- out/${row}.B)" ]; then
        echo "$(date -u +%H:%M:%S) $row PAIR_MATCH cap=$cap result=$res exp=$EXP" >> batch.$TAG.log
      else
        echo "$(date -u +%H:%M:%S) $row PAIR_MISMATCH cap=$cap" >> batch.$TAG.log
      fi
      break
    fi
    [ ! -s "out/${row}.A.$cap" ] && rm -f "out/${row}.A.$cap"
    [ "$cap" -eq "$MAXCAP" ] && [ "$res" = "0" ] && echo "$(date -u +%H:%M:%S) $row INDET_at_$cap" >> batch.$TAG.log
  done
done < "$Q"
echo "$(date -u +%H:%M:%S) QUEUE_DONE $Q" >> batch.$TAG.log
