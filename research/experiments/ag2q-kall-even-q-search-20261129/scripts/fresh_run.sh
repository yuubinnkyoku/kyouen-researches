#!/bin/bash
# G4 determinism check: rerun a pre-registered pipeline run and compare the
# output JSON byte-exactly, with the fields `wall_ms` (elapsed wall clock,
# cannot be identical across executions) and `tag` (differs by construction:
# fresh_<tag>) excluded. Both normalizations are disclosed in the README.
#
# Usage: fresh_run.sh <tag>
# The tag's parameters are the pre-registered ones from the declaration table:
# they are pinned here, not read from the old output.
set -e
cd "$(cd "$(dirname "$0")" && pwd)"
TAG="$1"
case "$TAG" in
  q16_s7)  E=4; P=0x13;  S=7; G=20000; I=150000; R=20; RG=60 ;;
  q64_s1)  E=6; P=0x43;  S=1; G=700;   I=400000; R=24; RG=60 ;;
  q64_s2)  E=6; P=0x43;  S=2; G=200;   I=500000; R=30; RG=60 ;;
  q64_s3)  E=6; P=0x43;  S=3; G=120;   I=400000; R=40; RG=80 ;;
  q128_s1) E=7; P=0x89;  S=1; G=120;   I=200000; R=12; RG=40 ;;
  q128_s2) E=7; P=0x89;  S=2; G=40;    I=250000; R=20; RG=40 ;;
  q256_s1) E=8; P=0x11d; S=1; G=30;    I=200000; R=10; RG=30 ;;
  *) echo "unknown tag $TAG"; exit 1 ;;
esac
mkdir -p out/fresh
node scripts/ksearch.js --e $E --poly $P --seed $S --greedy $G --saiters $I \
  --saruns $R --regrow $RG --time 244000 --tag fresh_$TAG
jq 'del(.wall_ms,.tag)' out/run_$TAG.json  > /tmp/g4_old.json
jq 'del(.wall_ms,.tag)' out/run_fresh_$TAG.json > /tmp/g4_new.json
if cmp -s /tmp/g4_old.json /tmp/g4_new.json; then
  echo "G4 $TAG: BYTE-EXACT (modulo wall_ms,tag) PASS"
else
  echo "G4 $TAG: MISMATCH"
  diff <(cat /tmp/g4_old.json) <(cat /tmp/g4_new.json) | head -40
  exit 1
fi
