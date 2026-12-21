#!/usr/bin/env node
// K1428: multiplicity check — number of nonsingular conics containing a given
// small cap, via direct linear algebra over GF(q) (q=5,7 prime; q=9 GF(9)).
// For 3-caps expect (q-1)^2, for 4-caps expect q-2, for 5-caps expect 1.
// Deterministic seeded sampling (mulberry32).
'use strict';
const fs = require('fs');
const { primeField, gf9, affineLines } = require('./gf.js');

function mulberry32(seed) { return function () { seed |= 0; seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// solve rows*v = 0 over GF(q); enumerate kernel up to scalar; count det != 0
function conicsThrough(F, ptsXY) {
  const q = F.q;
  const rows = ptsXY.map(([x, y]) => [F.mul(x, x), F.mul(y, y), F.one, F.mul(x, y), x, y]);
  const m = rows.map(r => r.slice());
  const piv = [];
  let row = 0;
  for (let col = 0; col < 6 && row < m.length; col++) {
    let sel = -1;
    for (let i = row; i < m.length; i++) if (!F.isZero(m[i][col])) { sel = i; break; }
    if (sel === -1) continue;
    [m[row], m[sel]] = [m[sel], m[row]];
    const iv = F.inv(m[row][col]);
    for (let j = 0; j < 6; j++) m[row][j] = F.mul(m[row][j], iv);
    for (let i = 0; i < m.length; i++) if (i !== row && !F.isZero(m[i][col])) {
      const f = m[i][col];
      for (let j = 0; j < 6; j++) m[i][j] = F.sub(m[i][j], F.mul(f, m[row][j]));
    }
    piv.push(col); row++;
  }
  const free = [0, 1, 2, 3, 4, 5].filter(c => !piv.includes(c));
  const dim = free.length;
  if (dim === 0) return { kernel_dim: 0, count: 0 };
  const TWO = F.add(F.one, F.one); const i2 = F.inv(TWO);
  const detNonzero = co => {
    const a = co[0], b = co[1], c = co[2], d = F.mul(co[3], i2), e = F.mul(co[4], i2), f = F.mul(co[5], i2);
    return !F.isZero(F.add(F.sub(F.mul(a, F.sub(F.mul(b, c), F.mul(f, f))), F.mul(d, F.sub(F.mul(d, c), F.mul(f, e)))), F.mul(e, F.sub(F.mul(d, f), F.mul(b, e)))));
  };
  // enumerate projective kernel: first free var normalized to 1; others free; plus cases where first free vars are 0
  let count = 0;
  const enums = [];
  if (dim === 1) enums.push([1]);
  else if (dim === 2) { for (const a of F.elems()) enums.push([a, 1]); enums.push([1, 0]); }
  else if (dim === 3) { for (const a of F.elems()) for (const b of F.elems()) enums.push([a, b, 1]); for (const a of F.elems()) enums.push([a, 1, 0]); enums.push([1, 0, 0]); }
  else throw new Error('dim ' + dim);
  for (const assign of enums) {
    const v = new Array(6).fill(0);
    for (let i = 0; i < dim; i++) v[free[i]] = assign[i];
    for (let r = piv.length - 1; r >= 0; r--) {
      let val = 0;
      for (const fc of free) val = F.add(val, F.mul(m[r][fc], v[fc]));
      v[piv[r]] = F.neg(val);
    }
    if (detNonzero(v)) count++;
  }
  return { kernel_dim: dim, count };
}

function randomCap(F, lines, size, rnd) {
  const n = F.q * F.q;
  for (let attempt = 0; attempt < 5000; attempt++) {
    const pts = [];
    const onLine = new Set();
    while (pts.length < size) {
      const cand = [];
      for (let p = 0; p < n; p++) if (!pts.includes(p) && !onLine.has(p)) cand.push(p);
      if (!cand.length) break;
      const p = cand[Math.floor(rnd() * cand.length)];
      for (const s of pts) {
        const L = lines.find(L => L.includes(p) && L.includes(s));
        for (const m2 of L) if (m2 !== p && m2 !== s) onLine.add(m2);
      }
      pts.push(p);
    }
    if (pts.length === size) return pts;
  }
  throw new Error('failed to build cap');
}

function main() {
  const out = { generated_by: 'mult_check.js', kind: 'multiplicity of nonsingular conics through small caps (direct GF(q) linear algebra, deterministic seeds)', results: {} };
  for (const F of [primeField(5), primeField(7), gf9()]) {
    const q = F.q;
    const { lines } = affineLines(F);
    const rnd = mulberry32(1234 + q);
    const stats = { 3: [], 4: [], 5: [] };
    for (let i = 0; i < 20; i++) {
      const toXY = pts => pts.map(id => [id % q, (id / q) | 0]);
      stats[3].push(conicsThrough(F, toXY(randomCap(F, lines, 3, rnd))).count);
      stats[4].push(conicsThrough(F, toXY(randomCap(F, lines, 4, rnd))).count);
      stats[5].push(conicsThrough(F, toXY(randomCap(F, lines, 5, rnd))).count);
    }
    const res = {
      q,
      m3_values: [...new Set(stats[3])], m3_expected: (q - 1) * (q - 1), m3_ok: new Set(stats[3]).size === 1 && stats[3][0] === (q - 1) * (q - 1),
      m4_values: [...new Set(stats[4])], m4_expected: q - 2, m4_ok: new Set(stats[4]).size === 1 && stats[4][0] === q - 2,
      m5_values: [...new Set(stats[5])], m5_expected: 1, m5_ok: new Set(stats[5]).size === 1 && stats[5][0] === 1,
      samples_per_size: 20,
    };
    out.results['q' + q] = res;
    console.error(JSON.stringify(res));
  }
  fs.writeFileSync(__dirname + '/out/mult_check.json', JSON.stringify(out, null, 2) + '\n');
  console.error('WROTE out/mult_check.json');
}
main();
