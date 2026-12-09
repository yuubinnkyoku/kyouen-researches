#!/usr/bin/env bash
# Fixture builder for the 1016 closeout-edition logic tests (sandbox only;
# the mount was unreachable in the authoring session -- same situation as
# the mid-lane edition's kit 40de04d3, whose fixtures A-D set the pattern).
#
# Builds three fixtures under $F:
#   fixtureE : DONE-state replica. All 55 rows r2166..r2220 CLOSED with
#     4/4 gate replays + pair-identical thirds at 15M. r2166..r2175 carry
#     the REAL node counts (1445Z census snapshot + reclaim claim
#     b22b3613: r2175 third LOSS(2) @2,936,119 @15M); r2176..r2220 carry
#     deterministic synthetic counts. k18cal.third.txt present on both
#     lanes with DIFFERENT wall fields (23.71 vs 36.52, the real mid-lane
#     observation) and identical deterministic fields. Lane log with 55
#     START lines + LANE1016_DONE. Worklist: 99 rows / 86 unique keys
#     (55 segment + 13 forward partners incl. the addendum's r32524 +
#     31 filler).
#   fixtureG : branch coverage, derived from E. r2219 TWO-IMPL-OPEN
#     (gate LOSS(2) decisive @30M with a 15M escalation; third A-side
#     runlimit at 15M and 30M, third.done indef) and r2220 GATE-OPEN
#     (gate full-INDET @30M: 4/4 runlimit at 15M and 30M, marker indef;
#     third A-side runlimit at 15M and 30M).
#   fixtureH : corruption, derived from E. (1) worklist line r32524
#     deleted (the 13th pair destroyed); (2) k18cal.third.txt field 7
#     nodes 3206199 -> 3206200 (deterministic-field corruption);
#     (3) r2210.third.done verdict flipped 2 -> 1 vs its A/B raws and
#     gate; (4) r2220 gate+third artifacts deleted (PENDING row while
#     the log still claims LANE1016_DONE).
# Every fixture also carries byte-exact copies of the pinned predictions
# file (315ff084...) and the pinned addendum (0f95aadb...) at the paths
# the scripts read.
set -u
export LC_ALL=C
W=/home/user/work/1016v2
F=$W/fixtures
rm -rf "$F"
mkdir -p "$F"

# byte-exact pinned inputs (transcribed from main and sha-verified by the
# runner; the builder refuses to run without them)
PRED_SRC=$W/dup-partner-predictions-1016.txt
ADD_SRC=$W/n11-1016-dup-predictions-addendum-1605z-20261209.md
for f in "$PRED_SRC" "$ADD_SRC"; do
  [ -s "$f" ] || { echo "missing pinned input $f" >&2; exit 1; }
done

build_base() { # $1 = fixture root
  local R=$1
  local L=$R/_n11-172nd-class1016-lane
  mkdir -p "$L/bin" "$L/third" "$L/input" "$L/output"
  mkdir -p "$R/_n11-216th-class5746-lane/output"
  mkdir -p "$R/research/experiments"
  printf 'dummy-host-bin\n' > "$L/bin/host_bin"
  printf 'dummy-third-impl\n' > "$L/third/third_impl.js"
  printf 'dummy-k18-input\n' > "$L/input/k18.input.csv"
  cp "$PRED_SRC" "$L/output/dup-partner-predictions-1016.txt"
  cp "$ADD_SRC" "$R/research/experiments/n11-1016-dup-predictions-addendum-1605z-20261209.md"
  printf 'ok\n' > "$L/output/k18cal.gate.ok"
  # k18cal: deterministic fields identical across the fleet, wall differs
  # (the real mid-lane observation: 23.71 vs 36.52, addendum FINDING 2)
  printf 'third,k18cal,5,88,88,2,3206199,1825665,23.71,1152921504606848033,268435456,clean,quads=95670,ttOverwrites=66792,memoPower=22\n' \
    > "$L/output/k18cal.third.txt"
  printf 'third,k18cal,5,88,88,2,3206199,1825665,36.52,1152921504606848033,268435456,clean,quads=95670,ttOverwrites=66792,memoPower=22\n' \
    > "$R/_n11-216th-class5746-lane/output/k18cal.third.txt"
  # worklist: row,tag,lo,hi,legal,class (real column layout)
  local WL=$L/input/probe-worklist.csv
  {
    echo "row,tag,lo,hi,legal,class"
    for r in $(seq 2166 2220); do
      echo "$r,seg,$((9000000000 + r)),$r,99,1016"
    done
    echo "24342,prt,9000002173,2173,99,919"
    echo "40913,prt,9000002175,2175,99,1018"
    echo "18695,prt,9000002183,2183,99,14767"
    echo "56685,prt,9000002186,2186,99,1026"
    echo "41116,prt,9000002188,2188,99,1030"
    echo "13027,prt,9000002191,2191,99,7486"
    echo "12655,prt,9000002197,2197,99,6503"
    echo "44971,prt,9000002198,2198,99,1054"
    echo "32524,prt,9000002198,2198,99,1088"
    echo "28821,prt,9000002199,2199,99,1044"
    echo "9555,prt,9000002201,2201,99,4364"
    echo "17434,prt,9000002207,2207,99,9463"
    echo "18064,prt,9000002209,2209,99,12225"
    for r in $(seq 30001 30031); do
      echo "$r,fil,$((9000000000 + r)),$r,99,5555"
    done
  } > "$WL"
  # queue.txt: the 55 class rows
  for r in $(seq 2166 2220); do echo "$r"; done > "$L/queue.txt"
}

mkreplay() { # $1 dir $2 row $3 budget $4 result $5 nodes
  local O=$1 row=$2 bud=$3 res=$4 nod=$5 i wall lo hi
  lo=$((9000000000 + row)); hi=$row
  for i in 1 2 3 4; do
    wall=$((30 + i)).$((i * 7))
    echo "replay,0,5,99,0,$bud,$res,$nod,$wall,$lo,$hi" > "$O/r$row.$bud.pp$i.out"
    : > "$O/r$row.$bud.pp$i.err"
  done
}
mkthird() { # $1 dir $2 row $3 cap $4 result $5 nodes $6 mode(A|AB)
  local O=$1 row=$2 cap=$3 res=$4 nod=$5 mode=$6 vis wall lo hi
  vis=$((nod / 2)); wall=42.17; lo=$((9000000000 + row)); hi=$row
  echo "third,$row,5,99,99,$res,$nod,$vis,$wall,$lo,$hi,clean,quads=95670,ttOverwrites=1234567,memoPower=22" > "$O/r$row.third.A.$cap"
  if [ "$mode" = "AB" ]; then
    echo "third,$row,5,99,99,$res,$nod,$vis,44.29,$lo,$hi,clean,quads=95670,ttOverwrites=1234567,memoPower=22" > "$O/r$row.third.B.$cap"
  fi
}
mkindefthird() { # $1 dir $2 row $3 cap  (A-side runlimit only)
  local O=$1 row=$2 cap=$3 lo hi
  lo=$((9000000000 + row)); hi=$row
  echo "third,$row,5,99,99,0,$((cap + 1)),$((cap / 2)),42.17,$lo,$hi,runlimit:cap,quads=95670,ttOverwrites=1234567,memoPower=22" > "$O/r$row.third.A.$cap"
}

close_row() { # $1 dir $2 row $3 gate-nodes $4 third-nodes $5 verdict
  local O=$1 row=$2 gn=$3 tn=$4 v=$5
  echo "$v $gn 15000000" > "$O/r$row.done"
  mkreplay "$O" "$row" 15000000 "$v" "$gn"
  echo "$v $tn 15000000 pair-identical" > "$O/r$row.third.done"
  mkthird "$O" "$row" 15000000 "$v" "$tn" AB
}

# ---------------- fixtureE ----------------
E=$F/fixtureE
build_base "$E"
O=$E/_n11-172nd-class1016-lane/output
# r2166..r2175: real node counts (1445Z snapshot + reclaim claim b22b3613)
close_row "$O" 2166 3558606 4113771 2
close_row "$O" 2167 5095594 5979825 2
close_row "$O" 2168 3402962 3915618 2
close_row "$O" 2169 2544194 2904330 2
close_row "$O" 2170 2660841 3039292 2
close_row "$O" 2171 6554821 7874072 2
close_row "$O" 2172 3470378 3955296 2
close_row "$O" 2173 2280500 2577372 2   # pinned primary (byte-exact)
close_row "$O" 2174 2569231 2913128 2
close_row "$O" 2175 2578893 2936119 2   # pinned primary (byte-exact)
# r2176..r2220: deterministic synthetic counts, verdicts by row%9
for r in $(seq 2176 2220); do
  gn=$((1500000 + (r - 2166) * 82000 + (r % 7) * 1500))
  tn=$((gn * 119 / 100))
  if [ $((r % 9)) -eq 3 ]; then v=1; else v=2; fi
  close_row "$O" "$r" "$gn" "$tn" "$v"
done
# lane log: START lines + DONE
{
  echo "16:00:00 LANE1016_START deadline=1798357842 gen=fixture"
  for r in $(seq 2166 2220); do
    printf '16:%02d:%02d START r%d key=%d:%d legal=99\n' \
      $(( (r - 2166) / 60 )) $(( (r - 2166) % 60 )) "$r" $((9000000000 + r)) "$r"
  done
  echo "16:42:28 LANE1016_DONE"
} > "$O/lane1016.log"

# ---------------- fixtureG (branch coverage) ----------------
G=$F/fixtureG
cp -r "$E" "$G"
O=$G/_n11-172nd-class1016-lane/output
# r2219 TWO-IMPL-OPEN: gate LOSS(2) decisive @30M (15M escalation),
# third A-side runlimit at 15M and 30M
rm -f "$O"/r2219.* "$O"/r2219.third.*
echo "2 4100399 30000000" > "$O/r2219.done"
mkreplay "$O" 2219 15000000 0 15000000
mkreplay "$O" 2219 30000000 2 4100399
echo "0 30000001 30000000 indef" > "$O/r2219.third.done"
mkindefthird "$O" 2219 15000000
mkindefthird "$O" 2219 30000000
# r2220 GATE-OPEN: gate full-INDET @30M (4/4 runlimit at 15M and 30M),
# third A-side runlimit at 15M and 30M
rm -f "$O"/r2220.* "$O"/r2220.third.*
echo "0 30000000 30000000 indef" > "$O/r2220.done"
mkreplay "$O" 2220 15000000 0 15000000
mkreplay "$O" 2220 30000000 0 30000000
echo "0 30000001 30000000 indef" > "$O/r2220.third.done"
mkindefthird "$O" 2220 15000000
mkindefthird "$O" 2220 30000000

# ---------------- fixtureH (corruption) ----------------
H=$F/fixtureH
cp -r "$E" "$H"
L=$H/_n11-172nd-class1016-lane
O=$L/output
# (1) destroy the 13th pair: delete the r32524 worklist line
grep -v '^32524,' "$L/input/probe-worklist.csv" > "$L/input/probe-worklist.csv.tmp"
mv "$L/input/probe-worklist.csv.tmp" "$L/input/probe-worklist.csv"
# (2) k18cal deterministic-field corruption (field 7 nodes +1)
sed -i 's/,3206199,1825665,23.71,/,3206200,1825665,23.71,/' "$O/k18cal.third.txt"
# (3) r2210 third.done verdict flipped vs its raws and gate
echo "1 $(( (1500000 + (2210 - 2166) * 82000 + (2210 % 7) * 1500) * 119 / 100 )) 15000000 pair-identical" > "$O/r2210.third.done"
# (4) r2220 artifacts deleted while the log still claims DONE
rm -f "$O"/r2220.* "$O"/r2220.third.*

echo "fixtures built:"
for fx in E G H; do
  echo "  fixture$fx: $(ls "$F/fixture$fx/_n11-172nd-class1016-lane/output" | wc -l) output files"
done
