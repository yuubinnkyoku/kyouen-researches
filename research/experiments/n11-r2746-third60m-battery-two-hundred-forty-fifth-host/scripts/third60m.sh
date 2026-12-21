#!/bin/bash
# r2746 third-60M battery (prereg 49ce0d8a, pushed BEFORE launch)
# Resume-safe: skips a side whose output already has a verdict line.
B=/home/user/knowledge/kyouen-research/_r2746-third60m-battery
cd "$B"
echo "$(date -u +%Y-%m-%d\ %H:%M:%S) THIRD60M_R2746_START pid=$$ third=$(sha256sum third_impl.js | cut -c1-16)" >> third60m.log
for side in A B; do
  f="r2746.third.$side.60000000"
  if [ -s "$f" ] && [ "$(cut -d, -f6 "$f" 2>/dev/null)" != "0" ]; then
    echo "$(date -u +%H:%M:%S) r2746 $side SKIP (done)" >> third60m.log
    continue
  fi
  ( node third_impl.js --lo=1152921504607109152 --hi=70368744177666 --stones=5 --legal=93 --row=2746 --cap=60000000 > "$f" 2> "$f.err" )
  echo "$(date -u +%H:%M:%S) r2746 $side done: $(cat "$f")" >> third60m.log
done
A=$(cut -d, -f1-8,10- r2746.third.A.60000000 2>/dev/null)
BB=$(cut -d, -f1-8,10- r2746.third.B.60000000 2>/dev/null)
if [ -n "$A" ] && [ "$A" = "$BB" ]; then
  echo "$(date -u +%H:%M:%S) r2746 third pair node-identical cap=60000000 result=$(cut -d, -f6 r2746.third.A.60000000) nodes=$(cut -d, -f7 r2746.third.A.60000000)" >> third60m.log
else
  echo "$(date -u +%H:%M:%S) r2746 third pair NOT identical or incomplete (A present: $([ -s r2746.third.A.60000000 ] && echo yes || echo no), B present: $([ -s r2746.third.B.60000000 ] && echo yes || echo no))" >> third60m.log
fi
echo "$(date -u +%Y-%m-%d\ %H:%M:%S) THIRD60M_R2746_DONE" >> third60m.log
