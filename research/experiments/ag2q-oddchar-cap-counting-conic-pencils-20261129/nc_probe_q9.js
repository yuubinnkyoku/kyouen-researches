#!/usr/bin/env node
// K1428 [HEURISTIC]: NC probe at q=9 (GF(9) = GF(3)[t]/(t^2+1)).
// Sample random caps of size t=6,7,8 (seeded, deterministic), test conic
// containment (a t-cap is conic-contained iff the unique conic through its
// first 5 points contains all remaining points). For the first NC cap of each
// size: verify cap property, completeness (all outside points on a secant),
// and u (undetermined directions). Save witnesses.
'use strict';
const fs = require('fs');
const { gf9, affineLines } = require('./gf.js');

const F = gf9(), q = 9, n = q * q;
function mulberry32(seed) { return function () { seed |= 0; seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

const { lines } = affineLines(F);

function randomCap(size, rnd) {
  for (let attempt = 0; attempt < 20000; attempt++) {
    const pts = [];
    const onLine = new Set();
    while (pts.length < size) {
      const cand = [];
      for (let p = 0; p < n; p++) if (!pts.includes(p) && !onLine.has(p)) cand.push(p);
      if (!cand.length) break;
      const p = cand[Math.floor(rnd() * cand.length)];
      for (const s of pts) {
        const L = lines.find(L => L.includes(p) && L.includes(s));
        for (const m of L) if (m !== p && m !== s) onLine.add(m);
      }
      pts.push(p);
    }
    if (pts.length === size) return pts;
  }
  throw new Error('failed');
}

// unique conic through a 5-cap: kernel of the 5x6 system (z=1)
function conicThrough5(pts5) {
  const rows = pts5.map(id => {
    const x = id % q, y = (id / q) | 0;
    return [F.mul(x, x), F.mul(y, y), F.one, F.mul(x, y), x, y];
  });
  const m = rows.map(r => r.slice());
  const piv = [];
  let row = 0;
  for (let col = 0; col < 6 && row < 5; col++) {
    let sel = -1;
    for (let i = row; i < 5; i++) if (!F.isZero(m[i][col])) { sel = i; break; }
    if (sel === -1) continue;
    [m[row], m[sel]] = [m[sel], m[row]];
    const iv = F.inv(m[row][col]);
    for (let j = 0; j < 6; j++) m[row][j] = F.mul(m[row][j], iv);
    for (let i = 0; i < 5; i++) if (i !== row && !F.isZero(m[i][col])) {
      const f = m[i][col];
      for (let j = 0; j < 6; j++) m[i][j] = F.sub(m[i][j], F.mul(f, m[row][j]));
    }
    piv.push(col); row++;
  }
  if (piv.length !== 5) return null; // would contradict L3 for a 5-cap
  const free = [0, 1, 2, 3, 4, 5].filter(c => !piv.includes(c));
  const v = new Array(6).fill(0);
  v[free[0]] = F.one;
  for (let r = 4; r >= 0; r--) {
    let val = 0;
    for (const fc of free) val = F.add(val, F.mul(m[r][fc], v[fc]));
    v[piv[r]] = F.neg(val);
  }
  // nonsingular check (must hold by L3)
  const TWO = F.add(F.one, F.one); const i2 = F.inv(TWO);
  const a = v[0], b = v[1], c = v[2], d = F.mul(v[3], i2), e = F.mul(v[4], i2), f = F.mul(v[5], i2);
  const det = F.add(F.sub(F.mul(a, F.sub(F.mul(b, c), F.mul(f, f))), F.mul(d, F.sub(F.mul(d, c), F.mul(f, e)))), F.mul(e, F.sub(F.mul(d, f), F.mul(b, e))));
  if (F.isZero(det)) return null;
  return v;
}
function evalF(co, id) {
  const x = id % q, y = (id / q) | 0;
  return F.add(F.add(F.add(F.mul(co[0], F.mul(x, x)), F.mul(co[1], F.mul(y, y))), F.add(co[2], F.mul(co[3], F.mul(x, y)))), F.add(F.mul(co[4], x), F.mul(co[5], y)));
}
function isConicContained(cap) {
  const co = conicThrough5(cap.slice(0, 5));
  if (!co) return false;
  for (let i = 5; i < cap.length; i++) if (!F.isZero(evalF(co, cap[i]))) return false;
  return true;
}
function checkCap(pts) {
  for (const L of lines) { let c = 0; for (const p of pts) if (L.includes(p)) c++; if (c > 2) return false; }
  return true;
}
function checkComplete(pts) {
  const marked = new Set(pts);
  for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
    const L = lines.find(L => L.includes(pts[i]) && L.includes(pts[j]));
    for (const m of L) marked.add(m);
  }
  for (let p = 0; p < n; p++) if (!marked.has(p)) return { complete: false, uncovered: p };
  return { complete: true };
}
function computeU(pts) {
  const dirs = new Set();
  for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
    const x1 = pts[i] % q, y1 = (pts[i] / q) | 0, x2 = pts[j] % q, y2 = (pts[j] / q) | 0;
    const dx = F.sub(x2, x1), dy = F.sub(y2, y1);
    if (!F.isZero(dx)) { const iv = F.inv(dx); dirs.add('m' + F.mul(iv, dy)); }
    else dirs.add('V');
  }
  return (q + 1) - dirs.size;
}

function main() {
  const out = { generated_by: 'nc_probe_q9.js', kind: '[HEURISTIC] random cap sampling at q=9 (GF(9), seeded, deterministic)', q: 9, field: 'GF(9)=GF(3)[t]/(t^2+1)', point_id: 'y*9+x with GF(9) elements encoded 3*e0+e1', results: {} };
  for (const [size, samples, seed] of [[6, 20000, 42], [7, 20000, 43], [8, 20000, 44]]) {
    const rnd = mulberry32(seed);
    let nc = 0, conic = 0, capFail = 0, witness = null;
    const joint = {}; // (nc|conic) x (complete) x u histogram
    const key = (isnc, comp, u) => (isnc ? 'NC' : 'CONIC') + '_comp' + (comp ? '1' : '0') + '_u' + u;
    for (let i = 0; i < samples; i++) {
      const cap = randomCap(size, rnd);
      if (!checkCap(cap)) { capFail++; continue; }
      const isnc = !isConicContained(cap);
      const comp = checkComplete(cap).complete;
      const u = computeU(cap);
      joint[key(isnc, comp, u)] = (joint[key(isnc, comp, u)] || 0) + 1;
      if (isnc) { nc++; if (!witness) witness = cap.slice().sort((a, b) => a - b); } else conic++;
    }
    const rec = { size, samples, conic_contained: conic, nonconic: nc, cap_check_failures: capFail, nc_fraction: nc / samples, joint_nc_conic_complete_u: joint };
    if (witness) {
      rec.witness = witness;
      rec.witness_cap_ok = checkCap(witness);
      rec.witness_complete = checkComplete(witness);
      rec.witness_u = computeU(witness);
      rec.witness_conic_contained = isConicContained(witness);
    }
    out.results['t' + size] = rec;
    console.error(JSON.stringify({ size, conic, nc, witness: !!witness, wu: rec.witness_u, wc: rec.witness_complete, wcc: rec.witness_conic_contained }));
  }
  fs.writeFileSync(__dirname + '/out/nc_probe_q9.json', JSON.stringify(out, null, 2) + '\n');
  console.error('WROTE out/nc_probe_q9.json');
}
main();
