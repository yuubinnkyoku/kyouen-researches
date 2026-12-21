// twod_maximality.js — maximality check for the 2D capacity witnesses found
// by twod_capacity2.js (stored in twod_out/*.json). A witness is maximal iff
// every empty grid position is blocked by a forbidden quad with 3 witness
// points (dual-predicate: Ptolemy BigInt + rational circumcenter via ablib).
'use strict';
const fs = require('fs');
const path = require('path');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function sub3(a, b) { return [a[0]-b[0], a[1]-b[1], a[2]-b[2]]; }
function cross3(a, b) {
  return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]];
}
function blockingQuad(P, p) {
  const n = P.length;
  for (let i = 0; i < n; i++) {
    const u = sub3(P[i], p);
    for (let j = i+1; j < n; j++) {
      const v = sub3(P[j], p);
      const nx = cross3(u, v);
      const degenerate = (nx[0] === 0 && nx[1] === 0 && nx[2] === 0);
      for (let kk = 0; kk < n; kk++) {
        if (kk === i || kk === j) continue;
        const w = sub3(P[kk], p);
        let cand;
        if (degenerate) { const c2 = cross3(u, w); cand = (c2[0] === 0 && c2[1] === 0 && c2[2] === 0); }
        else cand = (nx[0]*w[0] + nx[1]*w[1] + nx[2]*w[2] === 0);
        if (!cand) continue;
        const q = [p, P[i], P[j], P[kk]];
        const f1 = forbidden4(...q), f2 = forbidden4_rat(...q);
        if (f1 && f2) return true;
        if (f1 !== f2) return 'DISAGREE';
      }
    }
  }
  return false;
}

const dir = process.argv[2] || '/home/user/work/twod_out';
const files = fs.readdirSync(dir).filter(f => f.endsWith('.json')).sort();
const rows = [];
for (const f of files) {
  const j = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'));
  if (j.capacity === undefined) { rows.push({ f, note: 'no capacity (timeout?)' }); continue; }
  const sat = j.levels.find(l => l.status === 'SAT');
  const idxs = j.reordered ? sat.witnessOrig : sat.witness;
  const P = idxs.map(i => [(i / j.b) | 0, i % j.b, 0]);
  const inW = new Set(P.map(p => p.join(',')));
  let blocked = 0, addable = 0, disagree = 0;
  for (let x = 0; x < j.a; x++) for (let y = 0; y < j.b; y++) {
    const p = [x, y, 0];
    if (inW.has(p.join(','))) continue;
    const bq = blockingQuad(P, p);
    if (bq === true) blocked++;
    else if (bq === 'DISAGREE') disagree++;
    else addable++;
  }
  rows.push({ f, a: j.a, b: j.b, cap: j.capacity, N: P.length, empty: j.a*j.b - P.length, blocked, addable, disagree, maximal: addable === 0 && disagree === 0 });
}
console.log(JSON.stringify(rows.filter(r => !r.note), null, 0));
fs.writeFileSync((process.argv[3] || '.') + '/twod_maximality.json', JSON.stringify(rows, null, 1));
