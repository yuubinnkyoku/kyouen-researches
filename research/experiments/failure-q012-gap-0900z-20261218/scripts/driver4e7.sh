#!/bin/bash
cd /home/user/work/q012
mkdir -p out4e7
for i in $(seq 2 39); do
  lo=$((i*1000000)); hi=$((lo+1000000))
  f=out4e7/outputs-q012-${lo}-${hi}.json
  if [ -f "$f" ]; then echo "skip $lo"; continue; fi
  MMIN=$lo MMAX=$hi OUTDIR=out4e7 node q012_hunt.js >> driver4e7.log 2>&1
done
echo DONE >> driver4e7.log
