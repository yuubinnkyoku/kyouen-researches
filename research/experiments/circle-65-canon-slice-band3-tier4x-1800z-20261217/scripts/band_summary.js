// band_summary.js : per-band aggregate + invariants (band3: 125 orbits total, tier4x: 79)
// reads output/band3-records.jsonl and output/tier4x-records.jsonl
const fs = require('fs');
function agg(file, lo, hi, total, bandName) {
  const recs = [];
  for (const line of fs.readFileSync(file,'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    try { recs.push(JSON.parse(t)); } catch(e) {}
  }
  const seen = new Set(); let dup = 0, outOfBand = 0, incomplete = 0;
  let leaves=0, closed=0, mult=0, cyc=0, nodes=0; const byH={}, byK={};
  for (const r of recs) {
    if (seen.has(r.rep)) { dup++; continue; } seen.add(r.rep);
    const e = BigInt(r.e); if (!(e > lo && e <= hi)) { outOfBand++; continue; }
    if (!r.complete) { incomplete++; continue; }
    leaves+=r.leaves; closed+=r.closed; mult+=r.closedMultSum; cyc+=r.cyclic; nodes+=r.nodes;
    byH[r.h]=(byH[r.h]||0)+1; byK[r.k]=(byK[r.k]||0)+1;
  }
  console.log(JSON.stringify({ band: bandName, completed: seen.size, ofTotal: total,
    dup, outOfBand, incomplete, sumLeaves: leaves, sumClosed: closed, sumClosedMultSum: mult,
    sumCyclic: cyc, sumNodes: nodes, byH, byK }));
}
agg('output/band3-records.jsonl', 5000000000n, 10000000000n, 125, 'band3(5e9-1e10)');
agg('output/tier4x-records.jsonl', 40000000000n, 100000000000n, 79, 'tier4x(4e10-1e11)');
