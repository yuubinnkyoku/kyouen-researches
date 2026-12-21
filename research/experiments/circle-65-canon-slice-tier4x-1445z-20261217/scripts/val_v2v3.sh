#!/bin/bash
mkdir -p output
# V2: multi-window resume on rep 271598 (budget 4s windows)
rm -f slice-v2.jsonl
wins=0
while true; do
  out=$(node canon65.js canon-slice65 --plan plan65.jsonl --rep 271598 --out slice-v2.jsonl --thresh 200000000 --budget-ms 4000 2>/dev/null)
  wins=$((wins+1))
  if echo "$out" | grep -q '"complete": true'; then break; fi
  if [ $wins -gt 30 ]; then echo "V2 FAIL too many windows"; exit 1; fi
done
node -e '
const fs=require("fs");
const out=JSON.parse(process.argv[1]);
const gt=fs.readFileSync("band3-records.jsonl","utf8").trim().split("\n").map(JSON.parse).find(r=>r.rep===271598);
const res={mode:"canon-slice65 V2 multi-window resume",rep:271598,windowsUsed:+process.argv[2],
 slicesDone:out.slicesDone,leaves:out.leaves,closed:out.closed,closedMultSum:out.closedMultSum,cyclic:out.cyclic,
 gtLeaves:gt.leaves,gtClosed:gt.closed,gtMult:gt.closedMultSum,gtCyclic:gt.cyclic,
 allMatch: out.leaves===gt.leaves&&out.closed===gt.closed&&out.closedMultSum===gt.closedMultSum&&out.cyclic===gt.cyclic&&out.complete};
fs.writeFileSync("output/slice-resume.json",JSON.stringify(res,null,1));
console.log("V2 allMatch:",res.allMatch,"windows:",process.argv[2]);
' "$out" "$wins"
# V3: determinism 2x fresh on rep 271602 + cross-reset check vs pre-reset sha256
rm -f det-a.jsonl det-b.jsonl
node canon65.js canon-slice65 --plan plan65.jsonl --rep 271602 --out det-a.jsonl --thresh 200000000 --budget-ms 240000 2>/dev/null >/dev/null
node canon65.js canon-slice65 --plan plan65.jsonl --rep 271602 --out det-b.jsonl --thresh 200000000 --budget-ms 240000 2>/dev/null >/dev/null
sha=$(sha256sum det-a.jsonl det-b.jsonl | awk '{print $1}' | sort -u | wc -l)
shaA=$(sha256sum det-a.jsonl | awk '{print $1}')
node -e '
const fs=require("fs");
const res={mode:"canon-slice65 V3 determinism",rep:271602,
 shaA:process.argv[1], shaB:process.argv[2], byteIdentical: process.argv[1]===process.argv[2],
 preResetSha256:"c02cbf8fdc6f0b9c6720b0ef69cd111e92447ee8d6094bad1b0c54ddb3246dee",
 crossResetIdentical: process.argv[1]==="c02cbf8fdc6f0b9c6720b0ef69cd111e92447ee8d6094bad1b0c54ddb3246dee"};
fs.writeFileSync("output/slice-det.json",JSON.stringify(res,null,1));
console.log("V3 byteIdentical:",res.byteIdentical,"crossResetIdentical:",res.crossResetIdentical);
' "$shaA" "$(sha256sum det-b.jsonl | awk '{print $1}')"
