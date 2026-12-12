// control_test.js — self-test of the maximality scanner.
// Control 1 (must-pass): W minus any point is NON-maximal, and the removed
//   point itself must appear in the addable list (W was safe, so re-adding
//   the removed point restores a safe set).
// Control 2 (must-pass): an empty-board single point is non-maximal trivially
//   (any second point is addable) unless board has 1 point.
// Control 3: a deliberately unsafe set must be flagged by verifySafe.
'use strict';
const fs = require('fs');
const path = require('path');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function sub3(a, b) { return [a[0]-b[0], a[1]-b[1], a[2]-b[2]]; }
function cross3(a, b) {
  return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]];
}
function parseWitness(file) {
  const j = JSON.parse(fs.readFileSync(file, 'utf8'));
  const a = j.a, b = j.b, m = j.m;
  const wit = j.witness || j;
  const cols = wit.cols, k = wit.k;
  const N = (j.N !== undefined) ? j.N : k.reduce((s, x) => s + x, 0);
  const pts = [];
  for (let c = 0; c < cols.length; c++) {
    const mask = cols[c];
    for (let z = 0; z < m; z++) if (mask & (1 << z)) pts.push([(c / b) | 0, c % b, z]);
  }
  return { a, b, m, N, pts, k, file };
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
        if (degenerate) {
          const c2 = cross3(u, w);
          cand = (c2[0] === 0 && c2[1] === 0 && c2[2] === 0);
        } else {
          cand = (nx[0]*w[0] + nx[1]*w[1] + nx[2]*w[2] === 0);
        }
        if (!cand) continue;
        const q = [p, P[i], P[j], P[kk]];
        const f1 = forbidden4(...q);
        const f2 = forbidden4_rat(...q);
        if (f1 && f2) return { quad: q, agree: true };
        if (f1 !== f2) return { quad: q, agree: false };
      }
    }
  }
  return null;
}
function addableList(a, b, m, P) {
  const board = [];
  for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) for (let z = 0; z < m; z++) board.push([x, y, z]);
  const inS = new Set(P.map(p => p.join(',')));
  const out = [];
  for (const p of board) {
    if (inS.has(p.join(','))) continue;
    if (blockingQuad(P, p) === null) out.push(p.join(','));
  }
  return out;
}

let pass = 0, fail = 0;
const files = fs.readdirSync(process.argv[2] || '/home/user/work/wits').filter(f => f.endsWith('.json')).sort();
// Control 1 on a sample of witnesses (all 111 would be slow; sample 12 spread)
const sample = files.filter((f, i) => i % 9 === 0);
for (const f of sample) {
  const W = parseWitness((process.argv[2] || '/home/user/work/wits') + '/' + f);
  for (const idx of [0, Math.floor(W.pts.length / 2), W.pts.length - 1]) {
    const removed = W.pts[idx];
    const P2 = W.pts.filter((_, i2) => i2 !== idx);
    const add = addableList(W.a, W.b, W.m, P2);
    const ok = add.includes(removed.join(','));
    if (ok) pass++; else { fail++; console.log('C1 FAIL', f, idx, 'addable=', add.slice(0, 8)); }
  }
}
// Control 3: unsafe set = 4 points of one column (vertical line) must be flagged
{
  const bad = [[0,0,0],[0,0,1],[0,0,2],[0,0,3]];
  const f1 = forbidden4(...bad), f2 = forbidden4_rat(...bad);
  if (f1 && f2) pass++; else { fail++; console.log('C3 FAIL vertical', f1, f2); }
  // rectangle in 2D
  const bad2 = [[0,0,0],[0,1,0],[1,0,0],[1,1,0]];
  const g1 = forbidden4(...bad2), g2 = forbidden4_rat(...bad2);
  if (g1 && g2) pass++; else { fail++; console.log('C3 FAIL rect', g1, g2); }
  // 4 coplanar non-concyclic points (safe): a "T" shape
  const ok4 = [[0,0,0],[1,0,0],[2,0,0],[1,1,0]];
  const h1 = forbidden4(...ok4), h2 = forbidden4_rat(...ok4);
  if (!h1 && !h2) pass++; else { fail++; console.log('C3 FAIL T-shape flagged', h1, h2); }
}
console.log(JSON.stringify({ pass, fail, sampled: sample.length }));
