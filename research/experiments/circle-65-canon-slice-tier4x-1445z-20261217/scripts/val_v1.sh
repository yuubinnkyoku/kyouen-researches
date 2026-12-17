#!/bin/bash
# V1: slice 7 strata reps, compare aggregate vs band3-records ground truth
mkdir -p output
rm -f slice-v1.jsonl
: > output/slice-val-7rep.json
echo "["  > output/slice-val-7rep.json
first=1
for rep in 97554 271597 271598 271602 271624 488 490; do
  out=$(node canon65.js canon-slice65 --plan plan65.jsonl --rep $rep --out slice-v1.jsonl --thresh 200000000 --budget-ms 240000 2>/dev/null)
  node -e '
    const fs=require("fs");
    const out=JSON.parse(process.argv[1]);
    const rep=out.rep;
    const gt=fs.readFileSync("band3-records.jsonl","utf8").trim().split("\n").map(JSON.parse).find(r=>r.rep===rep);
    const cmp={rep, k:gt.k, h:gt.h, e:gt.e, slicesDone:out.slicesDone, splits:out.splits,
      leaves:out.leaves, closed:out.closed, closedMultSum:out.closedMultSum, cyclic:out.cyclic,
      gtLeaves:gt.leaves, gtClosed:gt.closed, gtMult:gt.closedMultSum, gtCyclic:gt.cyclic,
      leavesMatch: out.leaves===gt.leaves, closedMatch: out.closed===gt.closed,
      multMatch: out.closedMultSum===gt.closedMultSum, cyclicMatch: out.cyclic===gt.cyclic,
      complete: out.complete};
    cmp.allMatch = cmp.leavesMatch&&cmp.closedMatch&&cmp.multMatch&&cmp.cyclicMatch&&cmp.complete;
    console.log(JSON.stringify(cmp));
  ' "$out" >> output/slice-val-7rep.json.tmp
  echo "," >> /dev/null
done
# assemble JSON array
node -e '
const fs=require("fs");
const lines=fs.readFileSync("output/slice-val-7rep.json.tmp","utf8").trim().split("\n");
const arr=lines.map(l=>JSON.parse(l));
const all=arr.every(a=>a.allMatch);
fs.writeFileSync("output/slice-val-7rep.json",JSON.stringify({mode:"canon-slice65 V1 strata battery",cases:arr,casesPassed:arr.filter(a=>a.allMatch).length,allMatch:all},null,1));
console.log("V1 allMatch:",all,"passed:",arr.filter(a=>a.allMatch).length+"/7");
'
