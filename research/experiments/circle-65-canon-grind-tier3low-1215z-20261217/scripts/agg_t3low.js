// agg_t3low.js — tier-3 low (1e9 < e <= 2e9) band aggregates from run65-out.jsonl
'use strict';
const fs = require('fs');
const recs = [];
for (const l of fs.readFileSync('run65-out.jsonl', 'utf8').split('\n')) {
  const t = l.trim(); if (!t) continue;
  const r = JSON.parse(t); if (r.complete && r.prefix === '') recs.push(r);
}
const isT3L = (e) => BigInt(e) > 1000000000n && BigInt(e) <= 2000000000n;
const a = { orbits: 0, byK: {}, byH: {}, sumClosed: 0, sumClosedMultSum: 0, sumCyclic: 0, sumLeaves: 0, sumNodes: 0, nonzeroClosedOrbits: 0, zeroClosedOrbits: 0 };
const rows = [];
for (const r of recs) {
  if (!isT3L(r.e)) continue;
  a.orbits++; a.byK[r.k] = (a.byK[r.k] || 0) + 1; a.byH[r.h] = (a.byH[r.h] || 0) + 1;
  a.sumClosed += r.closed; a.sumClosedMultSum += r.closedMultSum; a.sumCyclic += r.cyclic;
  a.sumLeaves += r.leaves; a.sumNodes += r.nodes;
  if (r.closed > 0) a.nonzeroClosedOrbits++; else a.zeroClosedOrbits++;
  rows.push({ rep: r.rep, k: r.k, h: r.h, e: r.e, closed: r.closed, closedMultSum: r.closedMultSum, cyclic: r.cyclic, leaves: r.leaves, nodes: r.nodes });
}
rows.sort((x, y) => (BigInt(x.e) < BigInt(y.e) ? -1 : BigInt(x.e) > BigInt(y.e) ? 1 : x.rep - y.rep));
console.log(JSON.stringify({ agg: a, min: rows[0], max: rows[rows.length - 1], totalDone: recs.length }, null, 1));
fs.writeFileSync('t3low-rows.json', JSON.stringify(rows) + '\n');
