#!/bin/bash
# B(a,b) = min(3a,3b,a+2b-3,b+2a-3,floor((3a+2b-3)/2),floor((3b+2a-3)/2))
# T* = locus level: S=2b-3; S<=a -> a+S ; S>a -> (3a+S)/2 if even else NONE
# improvement: UNSAT at T* -> cap <= T*-1 < B ?
check() {
  a=$1; b=$2; S=$((2*b-3))
  t1=$((3*a)); t2=$((3*b)); t3=$((a+2*b-3)); t4=$((b+2*a-3))
  t5=$(( (3*a+2*b-3) / 2 )); t6=$(( (3*b+2*a-3) / 2 ))
  B=$t1; [ $t2 -lt $B ] && B=$t2; [ $t3 -lt $B ] && B=$t3; [ $t4 -lt $B ] && B=$t4; [ $t5 -lt $B ] && B=$t5; [ $t6 -lt $B ] && B=$t6
  if [ $S -le $a ]; then Ts=$((a+S)); br="A"; else
    tot=$((3*a+S)); if [ $((tot % 2)) -eq 0 ]; then Ts=$((tot/2)); br="B"; else Ts=NONE; br="-"; fi
  fi
  if [ "$Ts" = "NONE" ]; then imp="-"; else
    capU=$((Ts-1)); if [ $capU -lt $B ]; then imp="IMPROVE(cap<=$capU < B=$B)"; else imp="no(B=$B)"; fi
  fi
  printf "(%2d,%2d) S=%2d B=%2d T*=%s[%s] %s\n" $a $b $S $B $Ts $br "$imp"
}
for spec in "7 10" "7 11" "7 12" "7 13" "9 9" "9 10" "9 11" "9 12" "9 13" "9 14" "9 15" "11 10" "11 11" "11 12" "11 13" "13 10" "13 11" "13 12" "13 13" "15 10" "15 11" "15 12" "17 10" "19 10" "21 10" "23 10"; do set -- $spec; check $1 $2; done
