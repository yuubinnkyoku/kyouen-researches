#!/bin/bash
# audit_midflight_0735z.sh -- extension of the 0610z mid-flight audit to ALL completed
# rows (dynamic detection instead of the fixed 3284..3309 range). Gate/third checks are
# byte-identical in logic to audit_midflight.sh (0610z kit); additions:
#   - rows with .done but no .third.done are audited gate-only and reported IN-FLIGHT
#   - completed rows must form a contiguous prefix 3284..N
# Read-only with respect to the lane.
L=/home/user/knowledge/kyouen-research/_n11-185th-class14102-lane
O=$L/output
F=$L/input/rows3284-3339-facts.txt
PASS=0; BAD=0
ok(){ PASS=$((PASS+1)); }
bad(){ BAD=$((BAD+1)); echo "BAD: $1"; }
fact(){ awk -F, -v r=$1 '$1==r{print $2"\t"$3}' $F; }

echo "### A. queue/worklist/facts global"
# queue
q=$(cat $L/queue.txt | tr '\n' ' ')
exp=$(seq 3284 3339 | tr '\n' ' ')
[ "$q" = "$exp" ] && ok || bad "queue mismatch"
# facts: 56 rows, classes all 14102 via worklist col6
n=$(wc -l < $F); [ "$n" = "56" ] && ok || bad "facts rows=$n"
cls=$(awk -F, 'NR>1 && $1>=3284 && $1<=3339 {print $6}' $L/input/probe-worklist.csv | sort -u)
[ "$cls" = "14102" ] && ok || bad "worklist class set=$cls"
# boundary rows
b1=$(awk -F, 'NR>1 && $1==3283 {print $6}' $L/input/probe-worklist.csv); b2=$(awk -F, 'NR>1 && $1==3340 {print $6}' $L/input/probe-worklist.csv)
[ "$b1" = "26776" ] && ok || bad "row3283 class=$b1"
[ "$b2" = "1924" ] && ok || bad "row3340 class=$b2"

echo "### B. k18cal"
g=$(grep '^replay,' $O/k18cal.pp1.out | cut -d, -f4-8)
[ "$g" = "88,0,15000000,2,2794769" ] && ok || bad "k18cal gate=[$g]"
tp=$(head -1 $O/k18cal.third.txt | cut -d, -f1-8)
exp_tp="third,k18cal,5,88,88,2,3206199,1825665"
[ "$tp" = "$exp_tp" ] && ok || bad "k18cal third prefix=[$tp]"
[ -s $O/k18cal.gate.ok ] && ok || bad "k18cal.gate.ok missing"

echo "### C. per-row audit (all completed rows, dynamic; 0735z extension of 0610z)"
hi0=0; indefthird=0; win=0; loss=0; inflight=0
for r in $(seq 3284 3339); do
  [ -s $O/r${r}.done ] || continue
  gres=""; gnodes=""; gcap=""
  IFS=$'\t' read -r key legal <<< "$(fact $r)"
  lo=${key%%:*}; hi=${key#*:}
  [ "$hi" = "0" ] && hi0=$((hi0+1))
  # --- gate 15M 4 passes ---
  f_all=""
  for i in 1 2 3 4; do
    fo=$O/r${r}.15000000.pp${i}.out; fe=$O/r${r}.15000000.pp${i}.err
    [ -s "$fo" ] || { bad "r$r pp$i@15M out missing"; continue; }
    grep -q '# replay_done' "$fo" || bad "r$r pp$i@15M no replay_done"
    grep -q '^replay,' "$fo" || bad "r$r pp$i@15M no replay line"
    [ -s "$fe" ] && bad "r$r pp$i@15M err nonempty"
    f=$(grep '^replay,' "$fo" | cut -d, -f4-8)
    f_all="$f_all $f"
    # key/legal/stones consistency
    klo=$(grep '^replay,' "$fo" | cut -d, -f10); khi=$(grep '^replay,' "$fo" | cut -d, -f11)
    rl=$(grep '^replay,' "$fo" | cut -d, -f4); st=$(grep '^replay,' "$fo" | cut -d, -f3)
    [ "$klo" = "$lo" ] && [ "$khi" = "$hi" ] || bad "r$r pp$i@15M key $klo:$khi != $key"
    [ "$rl" = "$legal" ] || bad "r$r pp$i@15M legal=$rl != $legal"
    [ "$st" = "5" ] || bad "r$r pp$i@15M stones=$st"
  done
  set -- $f_all
  node_exact15="yes"
  [ "$1" = "$2" ] && [ "$1" = "$3" ] && [ "$1" = "$4" ] || { bad "r$r 15M NOT node-exact [$f_all]"; node_exact15=no; }
  res15=$(echo "$1" | cut -d, -f4)
  # --- escalation / done ---
  d=$(cat $O/r${r}.done)
  if [ "$res15" = "0" ]; then
    # 30M battery
    g_all=""
    for i in 1 2 3 4; do
      fo=$O/r${r}.30000000.pp${i}.out; fe=$O/r${r}.30000000.pp${i}.err
      [ -s "$fo" ] || { bad "r$r pp$i@30M out missing"; continue; }
      grep -q '# replay_done' "$fo" || bad "r$r pp$i@30M no replay_done"
      [ -s "$fe" ] && bad "r$r pp$i@30M err nonempty"
      gg=$(grep '^replay,' "$fo" | cut -d, -f4-8); g_all="$g_all $gg"
    done
    set -- $g_all
    [ "$1" = "$2" ] && [ "$1" = "$3" ] && [ "$1" = "$4" ] || bad "r$r 30M NOT node-exact [$g_all]"
    res30=$(echo "$1" | cut -d, -f4); nodes30=$(echo "$1" | cut -d, -f5)
    if [ "$res30" = "0" ]; then
      [ "$d" = "0 $nodes30 30000000 indef" ] && ok || bad "r$r done indef mismatch [$d] vs nodes=$nodes30"
      gres="0"
    else
      [ "$d" = "$res30 $nodes30 30000000" ] && ok || bad "r$r done 30M mismatch [$d] vs $res30 $nodes30"
      gres=$res30; gnodes=$nodes30
    fi
    gcap=30000000
  else
    nodes15=$(echo "$1" | cut -d, -f5)
    [ "$d" = "$res15 $nodes15 15000000" ] && ok || bad "r$r done 15M mismatch [$d] vs $res15 $nodes15"
    gres=$res15; gnodes=$nodes15; gcap=15000000
    # no 30M files expected
    ls $O/r${r}.30000000.* >/dev/null 2>&1 && bad "r$r unexpected 30M files"
  fi
  [ "$gres" = "1" ] && win=$((win+1))
  [ "$gres" = "2" ] && loss=$((loss+1))
  # --- third ---
  if [ ! -s $O/r${r}.third.done ]; then
    echo "OBS r$r gate done (result=$gres nodes=$gnodes cap=$gcap), third IN-FLIGHT (no third.done) -- gate checks above only"
    inflight=$((inflight+1))
    continue
  fi
  td=$(cat $O/r${r}.third.done)
  if echo "$td" | grep -q 'indef$'; then
    indefthird=$((indefthird+1))
    ta15=$O/r${r}.third.A.15000000; ta30=$O/r${r}.third.A.30000000
    [ -s "$ta15" ] && [ -s "$ta30" ] || bad "r$r indef third missing A files"
    r15=$(cut -d, -f6 $ta15); r30=$(cut -d, -f6 $ta30)
    [ "$r15" = "0" ] || bad "r$r third A@15M result=$r15 (expect 0)"
    [ "$r30" = "0" ] || bad "r$r third A@30M result=$r30 (expect 0)"
    n30=$(cut -d, -f7 $ta30)
    [ "$td" = "0 $n30 30000000 indef" ] && ok || bad "r$r third.done indef mismatch [$td] vs $n30"
    ls $O/r${r}.third.B.* >/dev/null 2>&1 && bad "r$r indef third has B files"
    tkey=$(cut -d, -f10,11 $ta30 | tr ',' ':'); tlegal=$(cut -d, -f4 $ta30)
    [ "$tkey" = "$key" ] || bad "r$r third key=$tkey != $key"
    [ "$tlegal" = "$legal" ] || bad "r$r third legal=$tlegal != $legal"
  else
    # pair-identical
    cap=$(echo "$td" | awk '{print $3}')
    tres=$(echo "$td" | awk '{print $1}'); tnodes=$(echo "$td" | awk '{print $2}')
    ta=$O/r${r}.third.A.${cap}; tb=$O/r${r}.third.B.${cap}
    [ -s "$ta" ] && [ -s "$tb" ] || { bad "r$r third pair files missing at cap=$cap"; continue; }
    A=$(cut -d, -f1-8,10- $ta); B=$(cut -d, -f1-8,10- $tb)
    [ "$A" = "$B" ] && ok || bad "r$r third PAIR_MISMATCH cap=$cap"
    f6=$(cut -d, -f6 $ta); f7=$(cut -d, -f7 $ta)
    [ "$f6" = "$tres" ] || bad "r$r third.done res=$tres != A field6=$f6"
    [ "$f7" = "$tnodes" ] || bad "r$r third.done nodes=$tnodes != A field7=$f7"
    [ "$tres" = "$gres" ] || bad "r$r CROSS-IMPL MISMATCH gate=$gres third=$tres"
    trow=$(cut -d, -f2 $ta); tkey=$(cut -d, -f10,11 $ta | tr ',' ':'); tlegal=$(cut -d, -f4 $ta); tst=$(cut -d, -f3 $ta)
    [ "$trow" = "$r" ] || bad "r$r third row field=$trow"
    [ "$tkey" = "$key" ] || bad "r$r third key=$tkey != $key"
    [ "$tlegal" = "$legal" ] || bad "r$r third legal=$tlegal != $legal"
    [ "$tst" = "5" ] || bad "r$r third stones=$tst"
    # ratio observation
    if [ -n "$gnodes" ]; then
      ratio=$(awk -v a=$tnodes -v b=$gnodes 'BEGIN{printf "%.3f", a/b}')
      echo "OBS r$r gate=$gres@$gnodes third=$tres@$tnodes ratio=$ratio cap=$cap"
    fi
    # lower-cap A file: if resolved at 30M, A@15M should exist and be INDET
    if [ "$cap" = "30000000" ]; then
      ta15=$O/r${r}.third.A.15000000
      [ -s "$ta15" ] || bad "r$r missing third.A@15M (resolved at 30M)"
      r15=$(cut -d, -f6 $ta15 2>/dev/null)
      [ "$r15" = "0" ] || bad "r$r third.A@15M result=$r15 (expect INDET)"
      ls $O/r${r}.third.B.15000000 >/dev/null 2>&1 && bad "r$r unexpected B@15M"
    fi
  fi
done
echo "### D. summary"
echo "hi0=$hi0 indefthird=$indefthird win=$win loss=$loss inflight=$inflight"
echo "PASS=$PASS BAD=$BAD"
# completed rows must form a contiguous prefix 3284..N (no gaps)
lastdone=$(ls $O/r*.done 2>/dev/null | grep -v third | sed 's/.*\/r//;s/\.done//' | sort -n | tail -1)
ndone=$(ls $O/r*.done 2>/dev/null | grep -v third | wc -l)
expn=$((lastdone-3284+1))
[ "$ndone" = "$expn" ] && echo "CONTIG done=$ndone (3284..$lastdone)" || echo "BAD: done rows not contiguous prefix: n=$ndone expected=$expn last=$lastdone"
