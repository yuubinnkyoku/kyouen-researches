// xcheck_1545z.js : compare my lane records vs 1545z contributed records on overlapping reps
const fs = require('fs');
const read = f => fs.readFileSync(f,'utf8').split('\n').filter(Boolean).map(l=>JSON.parse(l));
const mine = new Map();
for (const f of ['records-laneA.jsonl','records-laneB.jsonl']) {
  if (!fs.existsSync(f)) continue;
  for (const r of read(f)) mine.set(r.rep, r);
}
const theirs = read('tier4low-1545z-records.jsonl');
const fields = ['leaves','closed','closedMultSum','cyclic','nodes','slices','h','k'];
let overlap=0, agree=0; const diffs=[];
for (const t of theirs) {
  if (!mine.has(t.rep)) continue;
  overlap++;
  const m = mine.get(t.rep);
  let ok = true;
  for (const f of fields) if (String(m[f]) !== String(t[f])) { ok=false; diffs.push({rep:t.rep, field:f, mine:m[f], theirs:t[f]}); }
  if (ok) agree++;
}
console.log(JSON.stringify({overlap, agree, diffs: diffs.slice(0,10), mineDone: mine.size, theirs: theirs.length}));
