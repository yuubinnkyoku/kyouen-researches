#!/bin/bash
# driver16513b.sh <deadline-epoch> [maxcap]
# Independent second-host measurement of class-16513 segment rows 651..703.
# Same protocol as driver14103.sh/driver16513.sh (127th-130th hosts): 15M cap,
# 30M escalation on INDET, pair runs node-identical excl wallS, deadline checked
# before every node run. Raws written to the knowledge-mounted kit dir so progress
# survives environment resets. Queue derived independently from the published
# 100th-host input manifest (QUEUE_MATCH_EXACT 53/53 vs the live lane's queue).
DL="$1"; MAXCAP="${2:-30000000}"; cd /home/user/knowledge/kyouen-research/_n11-16513-secondhost-kit
Q="scen/queue16513.csv"
RATE=325000; [ -s out/rate.txt ] && RATE=$(cat out/rate.txt)
est() { echo $(( $1 / RATE + 5 )); }
while IFS=, read -r row lo hi legal; do
  [ -z "$row" ] && continue
  [ -s "out/${row}.B" ] && continue
  for cap in 15000000 30000000; do
    [ "$cap" -gt "$MAXCAP" ] && break
    if [ ! -s "out/${row}.A.$cap" ]; then
      NOW=$(date +%s); E=$(est $cap)
      if [ $(( NOW + E )) -ge "$DL" ]; then echo "STOP_TIME row=$row cap=$cap" >> batch.log; exit 0; fi
      T0=$(date +%s)
      node /home/user/lane16513v/work/third_impl.js --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "out/${row}.A.$cap"
      T1=$(date +%s)
      EXP=$(cut -d, -f8 "out/${row}.A.$cap" 2>/dev/null)
      if [ -n "$EXP" ] && [ "$EXP" -gt 100000 ] && [ $(( T1 - T0 )) -gt 0 ]; then
        IR=$(( EXP / (T1 - T0) ))
        [ "$IR" -lt "$RATE" ] && { echo "$IR" > out/rate.txt; RATE=$IR; }
      fi
    fi
    res=$(cut -d, -f6 "out/${row}.A.$cap" 2>/dev/null)
    if [ "$res" = "1" ] || [ "$res" = "2" ]; then
      NOW=$(date +%s); E=$(est $cap)
      if [ $(( NOW + E )) -ge "$DL" ]; then echo "STOP_TIME_B row=$row" >> batch.log; exit 0; fi
      node /home/user/lane16513v/work/third_impl.js --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "out/${row}.B"
      if [ "$(cut -d, -f1-8,10- out/${row}.A.$cap)" = "$(cut -d, -f1-8,10- out/${row}.B)" ]; then
        echo "$row PAIR_MATCH cap=$cap result=$res exp=$EXP" >> batch.log
      else
        echo "$row PAIR_MISMATCH cap=$cap" >> batch.log
      fi
      break
    fi
    [ ! -s "out/${row}.A.$cap" ] && rm -f "out/${row}.A.$cap"
    [ "$cap" -eq "$MAXCAP" ] && [ "$res" = "0" ] && echo "$row INDET_at_$cap" >> batch.log
  done
done < "$Q"
echo "QUEUE_DONE" >> batch.log
