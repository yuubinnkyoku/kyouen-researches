// swap3_chain.mjs — generalized 3-swap enumeration for extending 10-point
// saturated witnesses on the parabola zero-sum board.
// Usage: node swap3_chain.mjs <witness.json> <targetN> <out.json>
// witness.json: {"t": [...10 ints...]}  (must be safe and saturated on its board)
// Scans all 3-swaps (remove any 3, add any 3 from board(targetN) \ rest),
// reports candidates that are safe and saturated on board(targetN).
import { writeFileSync, readFileSync } from 'fs';

const [,, witPath, targetNs, outPath] = process.argv;
const t0 = JSON.parse(readFileSync(witPath, 'utf8')).t;
const N = parseInt(targetNs, 10);
const board = [];
for (let p = -N; p <= N; p++) board.push(p);

const OFF = 130;
const W = 300;
const stamp = new Int32Array(W);
let epoch = 0;

function coversN(t, n) {
  epoch++;
  const L = t.length;
  for (let a = 0; a < L - 2; a++) {
    const sa = t[a];
    for (let b = a + 1; b < L - 1; b++) {
      const sab = sa + t[b];
      for (let c = b + 1; c < L; c++) stamp[sab + t[c] + OFF] = epoch;
    }
  }
  for (let p = -n; p <= n; p++) {
    let inT = false;
    for (let j = 0; j < L; j++) { if (t[j] === p) { inT = true; break; } }
    if (!inT && stamp[-p + OFF] !== epoch) return false;
  }
  return true;
}

function safe(t) {
  const L = t.length;
  for (let a = 0; a < L - 3; a++) {
    const sa = t[a];
    for (let b = a + 1; b < L - 2; b++) {
      const sab = sa + t[b];
      for (let c = b + 1; c < L - 1; c++) {
        const sabc = sab + t[c];
        for (let d = c + 1; d < L; d++) if (sabc + t[d] === 0) return false;
      }
    }
  }
  return true;
}

function maxSat(t) {
  let n = Math.max(...t.map(Math.abs));
  if (!coversN(t, n)) return null;
  while (coversN(t, n + 1)) n++;
  return n;
}

if (!safe(t0)) throw new Error('seed not safe');
const seedMax = maxSat(t0);
if (seedMax === null) throw new Error('seed not saturated on its own board');
console.log('seed', JSON.stringify(t0), 'maxSat', seedMax, 'target', N);
if (seedMax >= N) { console.log('seed already covers target'); writeFileSync(outPath, JSON.stringify({ seed: t0, seedMax, found: [t0] })); process.exit(0); }

const found = [];
let scanned = 0;
const t = [...t0];
const combos = [];
for (let i = 0; i < 10; i++) for (let j = i + 1; j < 10; j++) for (let k = j + 1; k < 10; k++) combos.push([i, j, k]);
const seen = new Set();

for (const [i, j, k] of combos) {
  const rest = [];
  for (let x = 0; x < 10; x++) if (x !== i && x !== j && x !== k) rest.push(t0[x]);
  const pool = board.filter(p => !rest.includes(p));
  const P = pool.length;
  for (let a = 0; a < P - 2; a++) {
    for (let b = a + 1; b < P - 1; b++) {
      const y = pool[a], z = pool[b];
      for (let c = b + 1; c < P; c++) {
        const w = pool[c];
        const cand = [...rest, y, z, w].sort((p, q) => p - q);
        scanned++;
        if (coversN(cand, N)) {
          if (safe(cand)) {
            const key = cand.join(',');
            if (!seen.has(key)) { seen.add(key); found.push(cand); }
          }
        }
      }
    }
  }
}
const withMax = found.map(f => ({ t: f, maxSat: maxSat(f) })).sort((a, b) => b.maxSat - a.maxSat);
console.log('scanned', scanned, 'found', found.length);
for (const f of withMax.slice(0, 10)) console.log('WITNESS maxSat', f.maxSat, JSON.stringify(f.t));
writeFileSync(outPath, JSON.stringify({ seed: t0, seedMax, target: N, scanned, found: withMax }, null, 1));
