// indep_sw69_verify.js — independent witness verifier for the 1958z sw69 faces (adapted from 1830z indep_sw64_verify.js, same fresh predicate family).
// Fresh implementation (no code shared with extdiag_fast.js / ablib.js /
// verify_witness.py). Predicate: a 4-set is forbidden iff
// det[[x^2+y^2, x, y, 1]] (rows = the 4 points) vanishes <=> concyclic or
// collinear. Coordinates <= 69 => all integer intermediate values are
// < 2^53, so float64 arithmetic is exact (same argument as the 1805z
// xcheck kit, extended to coordinate bound 64: |x^2+y^2| <= 8192,
// 3x3 minors <= 2*9522*69*69 ≈ 9.1e7, |det| <= 4*9522*9.1e7 ≈ 3.5e12 < 2^53).
// Usage: node indep_sw64_verify.js <dir>   (verifies all fw_*.json in dir)
'use strict';
const fs = require('fs');
const path = require('path');

function det4rows(p, q, r, s) {
  // rows [x2y2, x, y, 1]
  const a = [p[0]*p[0]+p[1]*p[1], p[0], p[1], 1];
  const b = [q[0]*q[0]+q[1]*q[1], q[0], q[1], 1];
  const c = [r[0]*r[0]+r[1]*r[1], r[0], r[1], 1];
  const d = [s[0]*s[0]+s[1]*s[1], s[0], s[1], 1];
  // cofactor expansion along the last column (entries all 1)
  const m = (u, v, w) =>
    u[0]*(v[1]*w[2]-v[2]*w[1]) - u[1]*(v[0]*w[2]-v[2]*w[0]) + u[2]*(v[0]*w[1]-v[1]*w[0]);
  return m(b, c, d) - m(a, c, d) + m(a, b, d) - m(a, b, c);
}

function verifyFile(fp) {
  const doc = JSON.parse(fs.readFileSync(fp, 'utf8'));
  const w = doc.face[0], b = doc.face[1], T = doc.T;
  const idxs = doc.witness;
  if (idxs.length !== T) return { fp, error: 'length' };
  const pts = idxs.map(i => [Math.floor(i / b), i % b]);
  const seen = new Set();
  for (const [x, y] of pts) {
    if (x < 0 || x >= w || y < 0 || y >= b) return { fp, error: 'offboard' };
    const k = x + ',' + y;
    if (seen.has(k)) return { fp, error: 'dup' };
    seen.add(k);
  }
  let bad = 0, firstBad = null;
  const n = T;
  for (let i = 0; i < n && bad < 3; i++)
    for (let j = i + 1; j < n && bad < 3; j++)
      for (let k = j + 1; k < n && bad < 3; k++)
        for (let l = k + 1; l < n && bad < 3; l++)
          if (det4rows(pts[i], pts[j], pts[k], pts[l]) === 0) {
            bad++; if (!firstBad) firstBad = [i, j, k, l];
          }
  return { fp, w, b, T, bad, verdict: bad === 0 ? 'WITNESS-OK' : 'WITNESS-INVALID' };
}

const dir = process.argv[2];
const files = fs.readdirSync(dir).filter(f => f.startsWith('fw_') && f.endsWith('.json')).sort();
let ok = 0, bad = 0;
const out = [];
for (const f of files) {
  const r = verifyFile(path.join(dir, f));
  out.push(r);
  if (r.verdict === 'WITNESS-OK') ok++; else bad++;
  if (r.verdict !== 'WITNESS-OK') console.log(JSON.stringify(r));
}
fs.writeFileSync(path.join(path.dirname(dir), 'indep_sw69_verify.json'),
  JSON.stringify({ verified: files.length, ok, bad, results: out }, null, 1));
console.log(`indep_sw69_verify: ${files.length} files, OK=${ok}, BAD=${bad}`);
