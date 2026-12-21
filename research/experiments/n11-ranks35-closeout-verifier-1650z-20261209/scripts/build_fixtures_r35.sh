#!/usr/bin/env bash
# Fixture builder for the ranks 3-5 closeout-verifier logic tests (sandbox
# only; the mount was unreachable in the authoring session -- same situation
# as the 1016 closeout-edition kit 8b63bc15, whose fixtures E/G/H set the
# pattern).
#
# Builds three fixtures under $F:
#   fixtureE35 : class 9001 DONE-state replica. 59 rows r7666..r7724, all
#     CLOSED with 4/4 gate replays + pair-identical thirds at 15M. The 4
#     pinned rows (r7666/r7667/r7673/r7693) carry the REAL pinned node
#     counts (kit a61123b2...); the rest carry deterministic synthetic
#     counts. k18cal.third.txt present on both the 9001 lane and the 5746
#     lane with DIFFERENT wall fields (23.71 vs 36.52) and identical
#     deterministic fields. Lane log with 59 START lines + LANE9001_DONE.
#     A per-lane predictions pin file is present (tests the P11 PASS path).
#   fixtureG35 : class 11426 branch coverage. 59 rows r7783..r7841. r7783
#     carries the REAL pinned 30M values (15M INDET rung + decisive 30M
#     gate + pair-identical third @30M -- the escalation flag), r7785/
#     r7786/r7819 the REAL pinned 15M values; r7840 TWO-IMPL-OPEN and
#     r7841 GATE-OPEN exercise the open-row branches. No predictions file
#     (tests the P11 STATE path).
#   fixtureH35 : class 11779 corruption, derived from a clean 11779 base
#     (59 rows r7901..r7959, 4 pinned rows real). Corruptions: (1) partner
#     row r6416 deleted from the worklist (a backward pair destroyed);
#     (2) k18cal.third.txt field 7 nodes 3206199 -> 3206200; (3) r7903
#     third.done verdict flipped 2 -> 1 vs its A/B raws and gate; (4) r7959
#     artifacts deleted while the log still claims LANE11779_DONE.
# Every fixture carries a byte-exact copy of the pinned kit pin file
# (a61123b2...) at the repo path the script reads.
set -u
export LC_ALL=C
W=$(cd "$(dirname "$0")/.." && pwd)
F=$W/fixtures
PINKIT_SRC=$W/input/ranks3-5-backward-dup-pins.txt
[ -s "$PINKIT_SRC" ] || { echo "missing pinned input $PINKIT_SRC" >&2; exit 1; }
sha256sum "$PINKIT_SRC" | grep -q "^a61123b2b3a8c57ccb0b3e1e04a1a170ec30c4230acc95e12c20225248ae7b99" \
  || { echo "pin file sha mismatch" >&2; exit 1; }
rm -rf "$F"
mkdir -p "$F"

# real pinned rows: class row key partner partnercls gnodes gbud v tnodes tbud
PINS="
9001 7666 1153484729438175232:544 1748 6040 5235335 15000000 1 6066105 15000000
9001 7667 1152921779484753920:672 1709 5535 9724252 15000000 1 11514405 15000000
9001 7673 1152921779484753952:544 1896 14338 3262828 15000000 2 3772538 15000000
9001 7693 6052838036624900096:131072 6407 8583 4816207 15000000 2 5598757 15000000
11426 7783 1155876991862374400:0 1682 5535 15410484 30000000 2 17725822 30000000
11426 7785 1155314041908953088:128 1779 6040 5507293 15000000 2 6252973 15000000
11426 7786 1155314316786860032:0 6389 8583 4003276 15000000 2 4657487 15000000
11426 7819 1224979236083728384:131074 1901 14338 4103300 15000000 1 4729846 15000000
11779 7901 1153484454560333824:544 1738 6040 6015947 15000000 2 7117839 15000000
11779 7903 1152921504606912512:672 1697 5535 3089328 15000000 2 3550888 15000000
11779 7906 1441152018197512192:131073 6416 8583 4004771 15000000 2 4650316 15000000
11779 7911 1152921504606912544:544 1899 14338 2922363 15000000 2 3323757 15000000
"
# cross-rank-3-5 pairs (addendum; both sides unmeasured at pin time):
# row_a row_b key class_a class_b -- measurement order 9001 -> 11426 -> 11779,
# so a/b as listed = first-measured / obligation-bearing side
XPAIRS="
7679 7904 1152921779484819456:544 9001 11779
7721 7788 5836665254511116288:131072 9001 11426
7822 7931 1224979236083728384:131073 11426 11779
"

build_base() { # $1 = fixture root, $2 = class, $3 = first row, $4 = predictions-file(1|0)
  local R=$1 CLS=$2 R0=$3 WITHPRED=$4
  local L=$R/_n11-217th-class$CLS-lane
  mkdir -p "$L/bin" "$L/third" "$L/input" "$L/output"
  mkdir -p "$R/_n11-216th-class5746-lane/output"
  mkdir -p "$R/research/experiments/n11-next-lanes-preanalysis-1600z-20261209/output"
  printf 'dummy-host-bin\n' > "$L/bin/host_bin"
  printf 'dummy-third-impl\n' > "$L/third/third_impl.js"
  printf 'dummy-k18-input\n' > "$L/input/k18.input.csv"
  printf 'ok\n' > "$L/output/k18cal.gate.ok"
  # k18cal: deterministic fields identical across the fleet, wall differs
  printf 'third,k18cal,5,88,88,2,3206199,1825665,23.71,1152921504606848033,268435456,clean,quads=95670,ttOverwrites=66792,memoPower=22\n' \
    > "$L/output/k18cal.third.txt"
  printf 'third,k18cal,5,88,88,2,3206199,1825665,36.52,1152921504606848033,268435456,clean,quads=95670,ttOverwrites=66792,memoPower=22\n' \
    > "$R/_n11-216th-class5746-lane/output/k18cal.third.txt"
  cp "$PINKIT_SRC" "$R/research/experiments/n11-next-lanes-preanalysis-1600z-20261209/output/ranks3-5-backward-dup-pins.txt"
  # worklist: row,tag,lo,hi,legal,class (real column layout)
  local WL=$L/input/probe-worklist.csv
  local r last; last=$((R0 + 58))
  {
    echo "row,tag,lo,hi,legal,class"
    for r in $(seq "$R0" "$last"); do
      local key lo hi
      key=$(printf '%s\n' "$PINS" | awk -v c="$CLS" -v r="$r" '$1==c&&$2==r{print $3}')
      xkey=$(printf '%s\n' "$XPAIRS" | awk -v r="$r" '($1==r||$2==r){print $3; exit}')
      if [ -n "$key" ]; then
        lo=${key%%:*}; hi=${key##*:}
      elif [ -n "$xkey" ]; then
        lo=${xkey%%:*}; hi=${xkey##*:}
      else
        lo=$((7000000000 + r)); hi=$r
      fi
      echo "$r,seg,$lo,$hi,99,$CLS"
    done
    # partner rows (same key as the pinned row, partner class)
    printf '%s\n' "$PINS" | awk -v c="$CLS" '$1==c{split($3,k,":"); print $4",prt,"k[1]","k[2]",99,"$5}' | sort -n
    # cross-pair other-side rows (same key, other class)
    printf '%s\n' "$XPAIRS" | awk -v c="$CLS" '{
      o=""; if ($4==c) o=$2" "$5; else if ($5==c) o=$1" "$4; if (o=="") next
      split(o,q," "); split($3,k,":"); print q[1]",prt,"k[1]","k[2]",99,"q[2]
    }' | sort -n
    # filler
    for r in $(seq 30001 30031); do
      echo "$r,fil,$((9000000000 + r)),$r,99,5555"
    done
  } > "$WL"
  # queue.txt: the 59 class rows
  for r in $(seq "$R0" "$last"); do echo "$r"; done > "$L/queue.txt"
  # per-lane predictions pin file (preanalysis checklist step 3 artifact)
  if [ "$WITHPRED" = "1" ]; then
    printf '%s\n' "$PINS" | awk -v c="$CLS" '$1==c{print "r"$2": gate "$8" "$6" "$7" + third "$8" "$9" "$10" pair-identical (partner r"$4", class "$5", key "$3")"}' \
      > "$L/output/dup-partner-predictions-$CLS.txt"
  fi
}

mkreplay() { # $1 dir $2 row $3 budget $4 result $5 nodes
  local O=$1 row=$2 bud=$3 res=$4 nod=$5 i wall lo hi
  lo=$((7000000000 + row)); hi=$row
  for i in 1 2 3 4; do
    wall=$((30 + i)).$((i * 7))
    echo "replay,0,5,99,0,$bud,$res,$nod,$wall,$lo,$hi" > "$O/r$row.$bud.pp$i.out"
    : > "$O/r$row.$bud.pp$i.err"
  done
}
mkthird() { # $1 dir $2 row $3 cap $4 result $5 nodes $6 mode(A|AB)
  local O=$1 row=$2 cap=$3 res=$4 nod=$5 mode=$6 vis wall lo hi
  vis=$((nod / 2)); wall=42.17; lo=$((7000000000 + row)); hi=$row
  echo "third,$row,5,99,99,$res,$nod,$vis,$wall,$lo,$hi,clean,quads=95670,ttOverwrites=1234567,memoPower=22" > "$O/r$row.third.A.$cap"
  if [ "$mode" = "AB" ]; then
    echo "third,$row,5,99,99,$res,$nod,$vis,44.29,$lo,$hi,clean,quads=95670,ttOverwrites=1234567,memoPower=22" > "$O/r$row.third.B.$cap"
  fi
}
mkindefthird() { # $1 dir $2 row $3 cap  (A-side runlimit only)
  local O=$1 row=$2 cap=$3 lo hi
  lo=$((7000000000 + row)); hi=$row
  echo "third,$row,5,99,99,0,$((cap + 1)),$((cap / 2)),42.17,$lo,$hi,runlimit:cap,quads=95670,ttOverwrites=1234567,memoPower=22" > "$O/r$row.third.A.$cap"
}

close_row() { # $1 dir $2 row $3 gate-nodes $4 gate-budget $5 third-nodes $6 third-budget $7 verdict
  local O=$1 row=$2 gn=$3 gb=$4 tn=$5 tb=$6 v=$7
  echo "$v $gn $gb" > "$O/r$row.done"
  if [ "$gb" = "15000000" ]; then
    mkreplay "$O" "$row" 15000000 "$v" "$gn"
  else
    mkreplay "$O" "$row" 15000000 0 15000000
    mkreplay "$O" "$row" "$gb" "$v" "$gn"
  fi
  echo "$v $tn $tb pair-identical" > "$O/r$row.third.done"
  mkthird "$O" "$row" "$tb" "$v" "$tn" AB
}

close_pinned() { # $1 dir $2 class  (real pinned values for all 4 rows)
  local O=$1 CLS=$2 line row key part partcls gn gb v tn tb
  printf '%s\n' "$PINS" | awk -v c="$CLS" '$1==c' | while read -r cls row key part partcls gn gb v tn tb; do
    close_row "$O" "$row" "$gn" "$gb" "$tn" "$tb" "$v"
  done
}

mklog() { # $1 dir $2 class $3 first row
  local O=$1 CLS=$2 R0=$3 r last; last=$((R0 + 58))
  {
    echo "17:00:00 LANE${CLS}_START deadline=1798357842 gen=fixture"
    for r in $(seq "$R0" "$last"); do
      printf '17:%02d:%02d START r%d key=%d:%d legal=99\n' \
        $(( (r - R0) / 60 )) $(( (r - R0) % 60 )) "$r" $((7000000000 + r)) "$r"
    done
    echo "17:42:28 LANE${CLS}_DONE"
  } > "$O/lane$CLS.log"
}

# ---------------- fixtureE35 (class 9001, DONE-state replica) ----------------
E=$F/fixtureE35
build_base "$E" 9001 7666 1
O=$E/_n11-217th-class9001-lane/output
close_pinned "$O" 9001
# r7668..r7724 except pinned: deterministic synthetic counts, verdicts by row%9
for r in $(seq 7666 7724); do
  if printf '%s\n' "$PINS" | awk -v r="$r" '$2==r{found=1} END{exit !found}'; then continue; fi
  gn=$((1500000 + (r - 7666) * 82000 + (r % 7) * 1500))
  tn=$((gn * 119 / 100))
  if [ $((r % 9)) -eq 3 ]; then v=1; else v=2; fi
  close_row "$O" "$r" "$gn" 15000000 "$tn" 15000000 "$v"
done
mklog "$O" 9001 7666
# cross-pair other lanes: r7679(9001)=r7904(11779) both measured identical
# (S7 PASS path); r7721(9001)=r7788(11426) partner lane absent (S7 STATE path)
O117=$E/_n11-217th-class11779-lane/output
mkdir -p "$O117"
cp "$O/r7679.done" "$O117/r7904.done"
cp "$O/r7679.third.done" "$O117/r7904.third.done"

# ---------------- fixtureG35 (class 11426, branch coverage) ----------------
G=$F/fixtureG35
build_base "$G" 11426 7783 0
O=$G/_n11-217th-class11426-lane/output
close_pinned "$O" 11426
for r in $(seq 7783 7841); do
  if printf '%s\n' "$PINS" | awk -v r="$r" '$2==r{found=1} END{exit !found}'; then continue; fi
  [ "$r" -ge 7840 ] && continue  # open-row branches below
  gn=$((1500000 + (r - 7783) * 82000 + (r % 7) * 1500))
  tn=$((gn * 119 / 100))
  if [ $((r % 9)) -eq 3 ]; then v=1; else v=2; fi
  close_row "$O" "$r" "$gn" 15000000 "$tn" 15000000 "$v"
done
# r7840 TWO-IMPL-OPEN: gate LOSS(2) decisive @30M (15M escalation),
# third A-side runlimit at 15M and 30M
echo "2 4100399 30000000" > "$O/r7840.done"
mkreplay "$O" 7840 15000000 0 15000000
mkreplay "$O" 7840 30000000 2 4100399
echo "0 30000001 30000000 indef" > "$O/r7840.third.done"
mkindefthird "$O" 7840 15000000
mkindefthird "$O" 7840 30000000
# r7841 GATE-OPEN: gate full-INDET @30M (4/4 runlimit at 15M and 30M),
# third A-side runlimit at 15M and 30M
echo "0 30000000 30000000 indef" > "$O/r7841.done"
mkreplay "$O" 7841 15000000 0 15000000
mkreplay "$O" 7841 30000000 0 30000000
echo "0 30000001 30000000 indef" > "$O/r7841.third.done"
mkindefthird "$O" 7841 15000000
mkindefthird "$O" 7841 30000000
mklog "$O" 11426 7783
# cross-pair other lanes: r7721(9001)=r7788(11426) both measured identical
# (S7 PASS path); r7822(11426)=r7931(11779) partner lane absent (S7 STATE path)
O900=$G/_n11-217th-class9001-lane/output
mkdir -p "$O900"
cp "$O/r7788.done" "$O900/r7721.done"
cp "$O/r7788.third.done" "$O900/r7721.third.done"

# ---------------- fixtureH35 (class 11779, corruption) ----------------
H=$F/fixtureH35
build_base "$H" 11779 7901 0
O=$H/_n11-217th-class11779-lane/output
close_pinned "$O" 11779
for r in $(seq 7901 7959); do
  if printf '%s\n' "$PINS" | awk -v r="$r" '$2==r{found=1} END{exit !found}'; then continue; fi
  gn=$((1500000 + (r - 7901) * 82000 + (r % 7) * 1500))
  tn=$((gn * 119 / 100))
  if [ $((r % 9)) -eq 3 ]; then v=1; else v=2; fi
  close_row "$O" "$r" "$gn" 15000000 "$tn" 15000000 "$v"
done
mklog "$O" 11779 7901
# cross-pair other lanes: r7679(9001)=r7904(11779) both measured identical
# (S7 PASS path); r7822(11426)=r7931(11779) both measured but the 11426 side
# carries a node-count corruption (5th corruption, S7 FAIL path)
O900=$H/_n11-217th-class9001-lane/output
mkdir -p "$O900"
cp "$O/r7904.done" "$O900/r7679.done"
cp "$O/r7904.third.done" "$O900/r7679.third.done"
O114=$H/_n11-217th-class11426-lane/output
mkdir -p "$O114"
cp "$O/r7931.done" "$O114/r7822.done"
cp "$O/r7931.third.done" "$O114/r7822.third.done"
awk '{$2=$2+1; print}' "$O114/r7822.done" > "$O114/r7822.done.tmp"
mv "$O114/r7822.done.tmp" "$O114/r7822.done"
# (1) destroy a backward pair: delete the partner row r6416
L=$H/_n11-217th-class11779-lane
grep -v '^6416,' "$L/input/probe-worklist.csv" > "$L/input/probe-worklist.csv.tmp"
mv "$L/input/probe-worklist.csv.tmp" "$L/input/probe-worklist.csv"
# (2) k18cal deterministic-field corruption (field 7 nodes +1)
sed -i 's/,3206199,1825665,23.71,/,3206200,1825665,23.71,/' "$O/k18cal.third.txt"
# (3) r7903 third.done verdict flipped vs its raws and gate
echo "1 3550888 15000000 pair-identical" > "$O/r7903.third.done"
# (4) r7959 artifacts deleted while the log still claims DONE
rm -f "$O"/r7959.* "$O"/r7959.third.*

echo "fixtures built:"
for fx in E35 G35 H35; do
  echo "  fixture$fx: $(find "$F/fixture$fx" -type f | wc -l) files"
done
