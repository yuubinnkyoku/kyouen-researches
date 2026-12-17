#!/usr/bin/env node
// summarize_t4low.js: merge agg-w*.jsonl into tier4low-records.jsonl (e-ascending),
// verify each record against plan65 (k/h/e/extras), report totals.
const fs = require('fs');
const ROOT = '/home/user/work/tier4low-1545z';
const plan = new Map();
for (const line of fs.readFileSync(ROOT + '/plan65.jsonl', 'utf8').split('\n')) {
  const t = line.trim(); if (!t) continue;
  const r = JSON.parse(t); plan.set(r.rep, r);
}
const recs = new Map();
for (let w = 0; w < 8; w++) {
  const f = ROOT + '/agg-w' + w + '.jsonl';
  if (!fs.existsSync(f)) continue;
  for (const line of fs.readFileSync(f, 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    const r = JSON.parse(t);
    if (recs.has(r.rep)) throw new Error('duplicate rep ' + r.rep);
    recs.set(r.rep, r);
  }
}
// verify against plan
for (const [rep, r] of recs) {
  const p = plan.get(rep);
  if (!p) throw new Error('rep ' + rep + ' not in plan65');
  if (r.k !== p.k || r.h !== p.h || r.e !== p.e || JSON.stringify(r.extras) !== JSON.stringify(p.extras)) {
    throw new Error('plan mismatch for rep ' + rep);
  }
  if (r.complete !== true) throw new Error('incomplete record for rep ' + rep);
  if (r.cyclic !== 0) console.error('CYCLIC rep=' + rep + ' cyclic=' + r.cyclic);
}
const band = fs.readFileSync(ROOT + '/tier4low-plan.jsonl', 'utf8').split('\n')
  .filter(t => t.trim()).map(l => JSON.parse(l));
const bandReps = new Set(band.map(r => r.rep));
for (const rep of recs.keys()) if (!bandReps.has(rep)) throw new Error('rep ' + rep + ' not in band');
const out = band.filter(r => recs.has(r.rep)).map(r => recs.get(r.rep));
fs.writeFileSync(ROOT + '/tier4low-records.jsonl', out.map(r => JSON.stringify(r)).join('\n') + (out.length ? '\n' : ''));
let sL = 0n, sC = 0n, sM = 0n, sN = 0n, sE = 0n, cyc = 0;
for (const r of out) { sL += BigInt(r.leaves); sC += BigInt(r.closed); sM += BigInt(r.closedMultSum); sN += BigInt(r.nodes); sE += BigInt(r.e); cyc += r.cyclic; }
const bandE = band.reduce((a, r) => a + BigInt(r.e), 0n);
console.log(JSON.stringify({ mode: 'summarize-t4low', done: out.length, bandTotal: band.length,
  sumE: sE.toString(), bandSumE: bandE.toString(), eFrac: +(Number(sE * 1000000n / bandE) / 10000).toFixed(4),
  sumLeaves: sL.toString(), sumClosed: sC.toString(), sumClosedMultSum: sM.toString(),
  sumNodes: sN.toString(), cyclic: cyc }, null, 1));
