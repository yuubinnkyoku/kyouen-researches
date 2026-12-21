'use strict';
const fs = require('fs');
const plan = fs.readFileSync('plan65.jsonl','utf8').split('\n').filter(t=>t.trim()).map(l=>JSON.parse(l));
const recs = [];
for (const l of fs.readFileSync('run65-out.jsonl','utf8').split('\n')) { const t=l.trim(); if(!t) continue; const r=JSON.parse(t); if(r.complete && r.prefix==='') recs.push(r.rep); }
const N = 70787;
const planReps = plan.slice(0, N).map(r=>r.rep);
recs.sort((a,b)=>a-b); planReps.sort((a,b)=>a-b);
let eq = recs.length===N;
if (eq) for (let i=0;i<N;i++) if (recs[i]!==planReps[i]) { eq=false; console.log('first mismatch at', i, recs[i], planReps[i]); break; }
fs.writeFileSync('prefix-check-t3.json', JSON.stringify({ records: recs.length, planPrefix: N, exactMatch: eq })+'\n');
console.log(JSON.stringify({ records: recs.length, planPrefix: N, exactMatch: eq }));
