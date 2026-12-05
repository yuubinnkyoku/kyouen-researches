#!/bin/bash
# driver-hardrows.sh <row> <lo> <hi> <legal> [cap-ladder...]
# Higher-cap third-impl escalation for the class-16513 hard rows (660, 695), both
# INDET at 30M on the 131st host. Protocol identical to driver16513b.sh (131st host):
# escalation ladder on INDET, every resolved row run twice at the resolving cap,
# pair compare on fields 1-8,10- (wallS excluded), raws under out/ on the knowledge
# mount so progress survives environment resets. Single process per row.
ROW="$1"; LO="$2"; HI="$3"; LEGAL="$4"; shift 4
LADDER=("$@")
[ ${#LADDER[@]} -eq 0 ] && LADDER=(60000000 100000000 150000000 250000000 400000000 600000000)
cd /home/user/knowledge/kyouen-research/_n11-16513-hardrows-kit
for cap in "${LADDER[@]}"; do
  if [ ! -s "out/${ROW}.A.$cap" ]; then
    T0=$(date +%s)
    node third_impl.js --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=$ROW --cap=$cap 2>/dev/null > "out/${ROW}.A.$cap"
    T1=$(date +%s)
    echo "$ROW A cap=$cap wall=$((T1-T0))s $(date -u +%H:%M:%SZ)" >> batch.log
  fi
  res=$(cut -d, -f6 "out/${ROW}.A.$cap" 2>/dev/null)
  if [ "$res" = "1" ] || [ "$res" = "2" ]; then
    if [ ! -s "out/${ROW}.B.$cap" ]; then
      T0=$(date +%s)
      node third_impl.js --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=$ROW --cap=$cap 2>/dev/null > "out/${ROW}.B.$cap"
      T1=$(date +%s)
      echo "$ROW B cap=$cap wall=$((T1-T0))s $(date -u +%H:%M:%SZ)" >> batch.log
    fi
    if [ "$(cut -d, -f1-8,10- out/${ROW}.A.$cap)" = "$(cut -d, -f1-8,10- out/${ROW}.B.$cap)" ]; then
      echo "$ROW PAIR_MATCH cap=$cap result=$res exp=$(cut -d, -f7 out/${ROW}.A.$cap)" >> batch.log
    else
      echo "$ROW PAIR_MISMATCH cap=$cap" >> batch.log
    fi
    echo "$ROW RESOLVED result=$res cap=$cap" >> batch.log
    exit 0
  fi
  [ -s "out/${ROW}.A.$cap" ] || rm -f "out/${ROW}.A.$cap"
  echo "$ROW INDET_at_$cap" >> batch.log
done
echo "$ROW LADDER_EXHAUSTED" >> batch.log
exit 0
