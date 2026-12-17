// collect_lane.js <lane> <rep> : aggregate done records for rep from slice-lane<lane>.jsonl, print grind-format record
// (verbatim from 1600z band4lo kit)
const fs = require('fs');
const lane = process.argv[2]; const rep = +process.argv[3];
const plan = fs.readFileSync('plan65.jsonl','utf8').trim().split('\n').map(JSON.parse);
const row = plan.find(r => r.rep === rep);
let leaves=0, closed=0, mult=0, cyc=0, nodes=0, slices=0;
for (const line of fs.readFileSync('slice-lane'+lane+'.jsonl','utf8').split('\n')) {
  const t = line.trim(); if (!t) continue;
  let r; try { r = JSON.parse(t); } catch(e) { continue; }
  if (r.rep !== rep || r.type !== 'done' || !r.complete) continue;
  leaves += r.leaves; closed += r.closed; mult += r.closedMultSum; cyc += r.cyclic; nodes += r.nodes; slices++;
}
const rec = { rep: row.rep, k: row.k, extras: row.extras, h: row.h, e: row.e, prefix: '',
  leaves, closed, closedMultSum: mult, cyclic: cyc, nodes, slices, complete: true };
console.log(JSON.stringify(rec));
