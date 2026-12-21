#!/usr/bin/env bash
# Fixture builder for verify_closeout_1016.sh logic tests (sandbox only).
# Builds fixture-A: a faithful replica of the 1016 lane's mid-lane state at
# authoring time (r2166..r2174 CLOSED with the REAL node counts published in
# the 1445Z census raw-done-snapshot d2d2b3b0; r2175 gate-done, third
# pending; r2176..2220 untouched), plus the 12 pinned forward-dup partner
# rows and filler rows in a synthetic worklist with the real column layout.
set -u
export LC_ALL=C
F=/home/user/work/1016/fixture
rm -rf "$F"
L=$F/_n11-172nd-class1016-lane
mkdir -p "$L/bin" "$L/third" "$L/input" "$L/output"
mkdir -p "$F/_n11-216th-class5746-lane/output"

# engine pins (dummy bytes; the test copy of the verifier is re-pinned)
printf 'dummy-host-bin\n' > "$L/bin/host_bin"
printf 'dummy-third-impl\n' > "$L/third/third_impl.js"
printf 'dummy-k18-input\n' > "$L/input/k18.input.csv"

# predictions pin: byte-exact published copy
cp /home/user/work/1016/dup-partner-predictions-1016.txt "$L/output/dup-partner-predictions-1016.txt"

# calibration (15-field third-line form; verifier P7 compares cut -d, -f1-8)
printf 'ok\n' > "$L/output/k18cal.gate.ok"
KAL='third,k18cal,5,88,88,2,3206199,1825665,3.14,123456789012345678,88,clean,quads=95670,ttOverwrites=987654,memoPower=22'
printf '%s\n' "$KAL" > "$L/output/k18cal.third.txt"
printf '%s\n' "$KAL" > "$F/_n11-216th-class5746-lane/output/k18cal.third.txt"

# synthetic worklist: columns row,tag,lo,hi,legal,class (real layout:
# $1 row, $3+$4 key lo:hi, $5 legal, $6 serving class)
WL=$L/input/probe-worklist.csv
{
  echo "row,tag,lo,hi,legal,class"
  # 55 segment rows 2166..2220, class 1016
  for r in $(seq 2166 2220); do
    lo=$((9000000000 + r))
    echo "$r,seg,$lo,$r,99,1016"
  done
  # 12 pinned forward-dup partners (share the 1016 row's key)
  echo "24342,prt,9000002173,2173,99,919"
  echo "40913,prt,9000002175,2175,99,1018"
  echo "18695,prt,9000002183,2183,99,14767"
  echo "56685,prt,9000002186,2186,99,1026"
  echo "41116,prt,9000002188,2188,99,1030"
  echo "13027,prt,9000002191,2191,99,7486"
  echo "12655,prt,9000002197,2197,99,6503"
  echo "44971,prt,9000002198,2198,99,1054"
  echo "28821,prt,9000002199,2199,99,1044"
  echo "9555,prt,9000002201,2201,99,4364"
  echo "17434,prt,9000002207,2207,99,9463"
  echo "18064,prt,9000002209,2209,99,12225"
  # filler rows (unmeasured, unique keys)
  for r in $(seq 30001 30031); do
    lo=$((9000000000 + r))
    echo "$r,fil,$lo,$r,99,5555"
  done
} > "$WL"

O=$L/output
# gate replay files: 4 passes at 15M per measured row
mkreplay() { # row budget result nodes
  local row=$1 bud=$2 res=$3 nod=$4 i wall
  for i in 1 2 3 4; do
    wall=$((30 + i)).$((i * 7))
    echo "replay,0,5,99,0,$bud,$res,$nod,$wall,9000000$row,$row" > "$O/r$row.$bud.pp$i.out"
    : > "$O/r$row.$bud.pp$i.err"
  done
}
mkthird() { # row cap result nodes [B|A]
  local row=$1 cap=$2 res=$3 nod=$4 mode=$5 vis wall
  vis=$((nod / 2))
  if [ "$res" = "0" ]; then vis=$((nod - 1000000)); fi
  wall=42.17
  echo "third,$row,5,99,99,$res,$nod,$vis,$wall,9000000$row,$row,runlimit:cap,quads=95670,ttOverwrites=1234567,memoPower=22" > "$O/r$row.third.A.$cap"
  if [ "$mode" = "B" ]; then
    echo "third,$row,5,99,99,$res,$nod,$vis,44.29,9000000$row,$row,runlimit:cap,quads=95670,ttOverwrites=1234567,memoPower=22" > "$O/r$row.third.B.$cap"
  fi
}
# CLOSED rows r2166..r2174 with the real snapshot values
for pair in \
  "2166 3558606 4113771" "2167 5095594 5979825" "2168 3402962 3915618" \
  "2169 2544194 2904330" "2170 2660841 3039292" "2171 6554821 7874072" \
  "2172 3470378 3955296" "2173 2280500 2577372" "2174 2569231 2913128"; do
  set -- $pair
  row=$1; gn=$2; tn=$3
  echo "2 $gn 15000000" > "$O/r$row.done"
  mkreplay "$row" 15000000 2 "$gn"
  echo "2 $tn 15000000 pair-identical" > "$O/r$row.third.done"
  mkthird "$row" 15000000 2 "$tn" B
done
# r2175: gate done (pinned), third pending
echo "2 2578893 15000000" > "$O/r2175.done"
mkreplay 2175 15000000 2 2578893
echo "fixture-A built: $(ls "$O" | wc -l) output files, $(wc -l < "$WL") worklist lines"
