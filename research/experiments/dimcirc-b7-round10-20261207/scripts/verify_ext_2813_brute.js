// verify_w34_brute.js — brute-force verification of the W-inertness enumeration.
//
// Independent of enumerate_warm34_2813.js: instead of deriving candidates from
// the free-sum filter, enumerate ALL C(176,1) and C(176,2) supersets of W and
// check (a) the two necessary conditions directly (row size <= 3; all within-row
// pair sums globally distinct) and (b) exact catalog violations via quadIdx.
// Must reproduce: k=2 -> exactly the 9 candidates with identical violation
// counts; k=1 -> all single additions passing necessary conditions with their
// violations (33-inertness check).
//
// Usage: node verify_w34_brute.js <catalog.json> <witness_2_8_12_32.json>
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const w = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const [a, b, m] = cat.box;
const N = cat.n_points;
const R = 2 * b;
const ids = w.witness;
if (ids.length !== 32) throw new Error('expected 32');
const inW = new Uint8Array(N);
for (const p of ids) inW[p] = 1;

// W itself must be safe in B(2,8,13)
{
  let v = 0;
  for (const q of cat.quads) { let c = 0; for (const p of q) c += inW[p]; if (c === 4) v++; }
  if (v !== 0) throw new Error('W not safe: ' + v);
  console.error('W safe in B(2,8,13): YES (0 violations)');
}

// rows of W
const rows = Array.from({ length: R }, () => []);
for (const p of ids) rows[(p % 2) * b + (Math.floor(p / 2) % b)].push(Math.floor(p / (2 * b)));
const usedSums = new Set();
for (const zs of rows) for (let i = 0; i < zs.length; i++) for (let j = i + 1; j < zs.length; j++) usedSums.add(zs[i] + zs[j]);

// quad index
const quadIdx = Array.from({ length: N }, () => []);
cat.quads.forEach((q, qi) => q.forEach(p => quadIdx[p].push(qi)));

// necessary conditions for W + additions
function necOK(adds) {
  const perRow = Array.from({ length: R }, () => []);
  for (const p of ids) perRow[(p % 2) * b + (Math.floor(p / 2) % b)].push(Math.floor(p / (2 * b)));
  for (const p of adds) {
    const r = (p % 2) * b + (Math.floor(p / 2) % b);
    perRow[r].push(Math.floor(p / (2 * b)));
  }
  const seen = new Set();
  for (const zs of perRow) {
    if (zs.length > 3) return false;
    for (let i = 0; i < zs.length; i++) for (let j = i + 1; j < zs.length; j++) {
      const s = zs[i] + zs[j];
      if (seen.has(s)) return false;
      seen.add(s);
    }
  }
  return true;
}
function violations(adds) {
  const s = new Uint8Array(N);
  for (const p of ids) s[p] = 1;
  for (const p of adds) s[p] = 1;
  let v = 0;
  for (const q of cat.quads) { let c = 0; for (const p of q) c += s[p]; if (c === 4) v++; }
  return v;
}

const others = [];
for (let p = 0; p < N; p++) if (!inW[p]) others.push(p);
console.error('non-W points: ' + others.length);

// k=1
const k1 = [];
for (const p of others) {
  if (!necOK([p])) continue;
  k1.push({ added: [p], viol: violations([p]) });
}
console.error('k=1 passing necessary conditions: ' + k1.length);
for (const c of k1) console.error('  +' + c.added[0] + ' viol=' + c.viol);
const k1safe = k1.filter(c => c.viol === 0);
console.error('k=1 SAFE: ' + k1safe.length + (k1safe.length ? '  <-- 33-witness!' : ''));

// k=2
const k2 = [];
for (let i = 0; i < others.length; i++) {
  for (let j = i + 1; j < others.length; j++) {
    const adds = [others[i], others[j]];
    if (!necOK(adds)) continue;
    k2.push({ added: adds, viol: violations(adds) });
  }
}
console.error('k=2 passing necessary conditions: ' + k2.length);
k2.sort((x, y) => x.viol - y.viol || x.added[0] - y.added[0]);
for (const c of k2) console.error('  +[' + c.added.join(',') + '] viol=' + c.viol);
const k2safe = k2.filter(c => c.viol === 0);
console.error('k=2 SAFE: ' + k2safe.length);
fs.writeFileSync('' + (process.argv[4] || 'verify_ext_brute_result.json') + '', JSON.stringify({ w_safe: true, k1: k1, k2: k2, k1_safe: k1safe.length, k2_safe: k2safe.length }, null, 1));
