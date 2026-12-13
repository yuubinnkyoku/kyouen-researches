#!/bin/bash
# xcheck60m_6203.sh -- third-party re-run of the 6203 third-60M battery
# (r2263/r2267/r2268) from the published kit raws only. Independent session
# (1000z third-party xcheck). Compares protocol fields 1-8,10- (wall excluded)
# against the published battery outputs.
XK=/home/user/knowledge/kyouen-research/_n11-6203-third60m-thirdparty-xcheck-1000z
SRC=/home/user/knowledge/kyouen-research/_n11-6203-r2263-r2267-r2268-third60m-battery
WORK=/home/user/kwork/n6203xchk
mkdir -p "$WORK"
TJS=$WORK/third_impl.js
[ -s "$TJS" ] || { cp "$XK/third/third_impl.js" "$TJS"; }
LOG=$XK/output/xcheck60m.log
echo "$(date -u +%F' '%T) XCHECK60M_6203_START pid=$$ third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"
# k18cal third-prefix check
t1=$(cd "$WORK" && node "$TJS" --lo=1152921504606848033 --hi=268435456 --stones=5 --legal=88 --row=k18cal --cap=15000000 2>/dev/null)
echo "$t1" > "$XK/output/k18cal.third.txt"
texp="third,k18cal,5,88,88,2,3206199,1825665"
if [ "${t1:0:38}" = "$texp" ]; then
  echo "$(date -u +%T) k18cal third-prefix OK" >> "$LOG"
else
  echo "$(date -u +%T) k18cal third-prefix MISMATCH [$t1] -- ABORT" >> "$LOG"; exit 1
fi
run_row () {
  local row=$1 lo=$2 hi=$3 legal=$4
  for side in A B; do
    out=$XK/output/r${row}.third.${side}.60000000
    if [ -s "$out" ] && grep -q "^third," "$out"; then
      echo "$(date -u +%T) r$row $side SKIP (done)" >> "$LOG"; continue
    fi
    s=$(date +%s)
    (cd "$WORK" && node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=60000000 > "$out" 2> "$out.err")
    e=$(date +%s)
    echo "$(date -u +%T) r$row $side done wall=$((e-s))s" >> "$LOG"
  done
  # compare vs published (fields 1-8,10-)
  pa=$(grep "^third," "$SRC/output/r${row}.third.A.60000000" | cut -d, -f1-8,10-)
  pb=$(grep "^third," "$SRC/output/r${row}.third.B.60000000" | cut -d, -f1-8,10-)
  xa=$(grep "^third," "$XK/output/r${row}.third.A.60000000" | cut -d, -f1-8,10-)
  xb=$(grep "^third," "$XK/output/r${row}.third.B.60000000" | cut -d, -f1-8,10-)
  if [ "$pa" = "$xa" ] && [ "$pb" = "$xb" ] && [ "$xa" = "$xb" ]; then
    echo "$(date -u +%T) r$row XCHECK_MATCH (A/B/published identical on fields 1-8,10-)" >> "$LOG"
  else
    echo "$(date -u +%T) r$row XCHECK_MISMATCH pubA=[$pa] pubB=[$pb] xA=[$xa] xB=[$xb]" >> "$LOG"
  fi
}
run_row 2263 1152923737989844992 128 97
run_row 2267 1152923737989840900 128 94
run_row 2268 1152923738023395328 128 93
echo "$(date -u +%F' '%T) XCHECK60M_6203_DONE" >> "$LOG"
