// append a grind-format record for a completed rep from slice-band.jsonl done records
// usage: node collect_rep.js <rep>  (appends to tier4x-records.jsonl)
const fs = require('fs');
const rep = +process.argv[2];
const plan = fs.readFileSync('plan65.jsonl','utf8').trim().split('\n').map(JSON.parse);
const row = plan.find(r => r.rep === rep);
let leaves=0, closed=0, mult=0, cyc=0, nodes=0, slices=0;
for (const line of fs.readFileSync('slice-band.jsonl','utf8').split('\n')) {
  const t = line.trim(); if (!t) continue;
  let r; try { r = JSON.parse(t); } catch(e) { continue; }
  if (r.rep !== rep || r.type !== 'done' || !r.complete) continue;
  leaves += r.leaves; closed += r.closed; mult += r.closedMultSum; cyc += r.cyclic; nodes += r.nodes; slices++;
}
const rec = { rep: row.rep, k: row.k, extras: row.extras, h: row.h, e: row.e, prefix: '',
  leaves, closed, closedMultSum: mult, cyclic: cyc, nodes, slices, complete: true };
fs.appendFileSync('tier4x-records.jsonl', JSON.stringify(rec) + '\n');
console.log(JSON.stringify(rec));
