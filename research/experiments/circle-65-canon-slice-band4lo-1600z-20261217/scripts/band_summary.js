// band_summary.js : aggregate completed band records (published + lanes + 1545z contribution) + invariants
const fs = require('fs');
let recs = [];
for (const f of ['records-published.jsonl','records-laneA.jsonl','records-laneB.jsonl','tier4low-1545z-records.jsonl']) {
  if (!fs.existsSync(f)) continue;
  for (const line of fs.readFileSync(f,'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    try { recs.push(JSON.parse(t)); } catch(e) {}
  }
}
const seen = new Set(); const uniq = [];
for (const r of recs) { if (!seen.has(r.rep)) { seen.add(r.rep); uniq.push(r); } }
uniq.sort((a,b)=>a.rep-b.rep);
let leaves=0, closed=0, mult=0, cyc=0, nodes=0;
const byH={}, byK={};
for (const r of uniq) { leaves+=r.leaves; closed+=r.closed; mult+=r.closedMultSum; cyc+=r.cyclic; nodes+=r.nodes;
  byH[r.h]=(byH[r.h]||0)+1; byK[r.k]=(byK[r.k]||0)+1; }
console.log(JSON.stringify({completed: uniq.length, ofTotal: 208, sumLeaves: leaves, sumClosed: closed, sumClosedMultSum: mult, sumCyclic: cyc, sumNodes: nodes, byH, byK}));
