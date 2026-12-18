#!/usr/bin/env node
// partition65.js <merged.jsonl> <laneA.only> <laneB.only> : pending leaves (c>0) round-robin by cost desc
const fs = require('fs');
const [mergedP, aP, bP] = process.argv.slice(2);
const splits = new Map(), dones = new Set();
for (const t of fs.readFileSync(mergedP, 'utf8').split('\n')) {
  const s = t.trim(); if (!s) continue;
  let r; try { r = JSON.parse(s); } catch (e) { continue; }
  if (r.type === 'split') splits.set(r.slice, r);
  else if (r.type === 'done' && r.complete) dones.add(r.slice);
}
const pending = [];
for (const [S, r] of splits) {
  for (const [suffix, cStr] of [['0', r.c0], ['1', r.c1]]) {
    const child = S + suffix;
    if (dones.has(child) || splits.has(child)) continue;
    const c = BigInt(cStr);
    if (c > 0n) pending.push({ slice: child, c });
  }
}
pending.sort((a, b) => (a.c > b.c ? -1 : a.c < b.c ? 1 : (a.slice < b.slice ? -1 : 1)));
const A = [], B = [];
pending.forEach((p, i) => (i % 2 === 0 ? A : B).push(p.slice));
fs.writeFileSync(aP, A.join('\n') + '\n');
fs.writeFileSync(bP, B.join('\n') + '\n');
const sumC = pending.reduce((acc, p) => acc + p.c, 0n);
const sumA = pending.filter((_, i) => i % 2 === 0).reduce((acc, p) => acc + p.c, 0n);
const sumB = sumC - sumA;
console.log(JSON.stringify({ mode: 'partition65', pendingLeaves: pending.length, laneA: A.length, laneB: B.length, sumC: sumC.toString(), sumA: sumA.toString(), sumB: sumB.toString() }));
