#!/bin/bash
# merge_records.sh : produce output/band3-records.jsonl (1230z published 67 + new) and
# output/tier4x-records.jsonl (1445z published 12 + new), dedup by rep.
# inputs: band3-records-published.jsonl, tier4x-records-published.jsonl, records-lane{A,B}.jsonl
mkdir -p output
cat band3-records-published.jsonl records-laneA.jsonl records-laneB.jsonl 2>/dev/null \
  | node -e 'const rs=[];require("readline").createInterface({input:process.stdin}).on("line",l=>{const t=l.trim();if(!t)return;try{rs.push(JSON.parse(t))}catch(e){}}).on("close",()=>{const seen=new Set();for(const r of rs.sort((a,b)=>a.rep-b.rep)){if(seen.has(r.rep))continue;seen.add(r.rep);const e=BigInt(r.e);if(e>5000000000n&&e<=10000000000n)console.log(JSON.stringify(r));}})' > output/band3-records.jsonl
cat tier4x-records-published.jsonl records-laneA.jsonl records-laneB.jsonl 2>/dev/null \
  | node -e 'const rs=[];require("readline").createInterface({input:process.stdin}).on("line",l=>{const t=l.trim();if(!t)return;try{rs.push(JSON.parse(t))}catch(e){}}).on("close",()=>{const seen=new Set();for(const r of rs.sort((a,b)=>a.rep-b.rep)){if(seen.has(r.rep))continue;seen.add(r.rep);const e=BigInt(r.e);if(e>40000000000n&&e<=100000000000n)console.log(JSON.stringify(r));}})' > output/tier4x-records.jsonl
wc -l output/band3-records.jsonl output/tier4x-records.jsonl
