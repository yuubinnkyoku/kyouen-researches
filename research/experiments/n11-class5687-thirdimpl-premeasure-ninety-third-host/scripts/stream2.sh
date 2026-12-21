#!/bin/bash
# stream2.sh <queue-file> <deadline-epoch> <maxcap>
# Single-core sequential. Deadline-checked before every node run with a
# conservative rate estimate (rate file out/rate.txt = min observed exp/s).
Q="$1"; DL="$2"; MAXCAP="${3:-30000000}"; cd /home/user/lane92
mkdir -p out
RATE=200000; [ -s out/rate.txt ] && RATE=$(cat out/rate.txt)
est() { echo $(( $1 / RATE + 5 )); }
while IFS=, read -r row lo hi legal; do
  [ -z "$row" ] && continue
  [ -s "out/${row}.B" ] && continue
  for cap in 15000000 30000000 60000000; do
    [ "$cap" -gt "$MAXCAP" ] && break
    if [ ! -s "out/${row}.A.$cap" ]; then
      NOW=$(date +%s); E=$(est $cap)
      if [ $(( NOW + E )) -ge "$DL" ]; then echo "STOP_TIME row=$row cap=$cap" >> batch.log; exit 0; fi
      T0=$(date +%s)
      node third_impl.js --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "out/${row}.A.$cap"
      T1=$(date +%s)
      EXP=$(cut -d, -f7 "out/${row}.A.$cap" 2>/dev/null)
      if [ -n "$EXP" ] && [ "$EXP" -gt 100000 ] && [ $(( T1 - T0 )) -gt 0 ]; then
        IR=$(( EXP / (T1 - T0) ))
        [ "$IR" -lt "$RATE" ] && { echo "$IR" > out/rate.txt; RATE=$IR; }
      fi
    fi
    res=$(cut -d, -f6 "out/${row}.A.$cap" 2>/dev/null)
    if [ "$res" = "1" ] || [ "$res" = "2" ]; then
      NOW=$(date +%s); E=$(est $cap)
      if [ $(( NOW + E )) -ge "$DL" ]; then echo "STOP_TIME_B row=$row" >> batch.log; exit 0; fi
      node third_impl.js --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "out/${row}.B"
      if [ "$(cut -d, -f1-8,10- out/${row}.A.$cap)" = "$(cut -d, -f1-8,10- out/${row}.B)" ]; then
        echo "$row PAIR_MATCH cap=$cap result=$res exp=$EXP" >> batch.log
      else
        echo "$row PAIR_MISMATCH cap=$cap" >> batch.log
      fi
      cp out/${row}.A.$cap /home/user/artifacts/lane92bak/ 2>/dev/null
      cp out/${row}.B /home/user/artifacts/lane92bak/${row}.B 2>/dev/null
      break
    fi
    [ ! -s "out/${row}.A.$cap" ] && rm -f "out/${row}.A.$cap"
    [ "$cap" -eq "$MAXCAP" ] && [ "$res" = "0" ] && echo "$row INDET_at_$cap" >> batch.log
  done
done < "$Q"
