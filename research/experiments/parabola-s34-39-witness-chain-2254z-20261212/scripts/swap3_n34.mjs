// swap3_n34.mjs — exhaustive 3-swap enumeration from the n=33 10-point witness,
// targeting a 10-point zero-sum-free set saturated on the n=34 board.
// A candidate replaces 3 elements of t0 with 3 values from the n=34 board.
// Filter: (1) full coverage of required values (uncovered@34 == 0), then
// (2) zero-sum-free (safety). Output: all witnesses found.
import { writeFileSync, readFileSync, existsSync } from 'fs';

const t0 = [-17, -12, -8, -6, -4, 0, 1, 6, 30, 32];
const N = 34;
const board = [];
for (let p = -N; p <= N; p++) board.push(p);

// required values: {-p : p in board, p not in t'}  — depends on candidate, but
// the base required set is all {-p : p in board}; candidate membership removes
// those where -p in t'. We handle it per-candidate.
const reqBase = [];
for (let p = -N; p <= N; p++) reqBase.push(-p); // 69 values

const OFF = 120; // value offset for stamp arrays (sums range about -102..102)
const W = 260;
const stamp = new Int32Array(W);
let epoch = 0;

function tripleSumsCover(t) {
  // mark triple sums with current epoch; return true if all required covered
  epoch++;
  const L = t.length;
  for (let a = 0; a < L - 2; a++) {
    const sa = t[a];
    for (let b = a + 1; b < L - 1; b++) {
      const sab = sa + t[b];
      for (let c = b + 1; c < L; c++) {
        stamp[sab + t[c] + OFF] = epoch;
      }
    }
  }
  // required: -p for p in board, p not in t
  for (let i = 0; i < board.length; i++) {
    const p = board[i];
    // is p in t? t is sorted; do a quick membership check
    let inT = false;
    for (let j = 0; j < L; j++) { if (t[j] === p) { inT = true; break; } }
    if (!inT) {
      if (stamp[-p + OFF] !== epoch) return false;
    }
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
        for (let d = c + 1; d < L; d++) {
          if (sabc + t[d] === 0) return false;
        }
      }
    }
  }
  return true;
}

// sanity: t0 must be safe, cover n=33, and not cover n=34
function coverN(t, n) {
  const saveN = N;
  // temporary board switch
  const base = board; // board is const; use local logic instead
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
    if (t.includes(p)) continue;
    if (stamp[-p + OFF] !== epoch) return false;
  }
  return true;
}
if (!safe(t0)) throw new Error('t0 not safe');
if (!coverN(t0, 33)) throw new Error('t0 should cover n=33');
if (coverN(t0, 34)) throw new Error('t0 unexpectedly covers n=34');

const found = [];
let scanned = 0;
const t = new Int32Array(10);
const combos = [];
for (let i = 0; i < 10; i++) for (let j = i + 1; j < 10; j++) for (let k = j + 1; k < 10; k++) combos.push([i, j, k]);

for (const [i, j, k] of combos) {
  const rest = [];
  for (let x = 0; x < 10; x++) if (x !== i && x !== j && x !== k) rest.push(t0[x]);
  // candidate additions from board excluding rest values
  const pool = board.filter(p => !rest.includes(p));
  const P = pool.length;
  for (let a = 0; a < P - 2; a++) {
    for (let b = a + 1; b < P - 1; b++) {
      const y = pool[a], z = pool[b];
      for (let c = b + 1; c < P; c++) {
        const w = pool[c];
        // build candidate sorted
        const cand = [...rest, y, z, w].sort((p, q) => p - q);
        scanned++;
        if (tripleSumsCover(cand)) {
          if (safe(cand)) {
            found.push(cand.slice());
            console.log('WITNESS', JSON.stringify(cand));
          }
        }
      }
    }
  }
}
console.log('scanned', scanned, 'found', found.length);
writeFileSync('swap3_n34_found.json', JSON.stringify({ scanned, found }, null, 1));
