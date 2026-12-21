#!/usr/bin/env node
// verify_witness.js - independent verification of a kyouen board configuration
// from a SAT model (plain at-least-K sequential-counter encoding).
// Three independent checks:
//   V1: decode cell vars 1..n*n from the model (positive = occupied), count stones.
//   V2: direct 4x4 integer determinant over ALL C(s,4) stone subsets (no catalog).
//   V3: full CNF clause evaluation under the complete model (all aux vars).
//   V4 (cross): censusA forbidden-quad scan (difference-triangle catalog) - no
//       fully-occupied forbidden quad.
// Usage: node verify_witness.js <cnf> <modelfile> <expectedK>
// Model file: space-separated nonzero DIMACS literals (as written by fastsat --model).
'use strict';
const fs = require('fs');
const [cnfPath, modelPath, expK] = [process.argv[2], process.argv[3], parseInt(process.argv[4])];

// parse CNF
const raw = fs.readFileSync(cnfPath, 'utf8');
let nv = 0;
const clauses = [];
for (const line of raw.split('\n')) {
  const t = line.trim();
  if (!t.length) continue;
  const c0 = t.charCodeAt(0);
  if (c0 === 99 || c0 === 112) continue;
  let cur = [];
  for (const s of t.split(/\s+/)) {
    const n = parseInt(s, 10);
    if (Number.isNaN(n)) continue;
    if (n === 0) { if (cur.length) { clauses.push(cur); } cur = []; }
    else cur.push(n);
  }
  if (cur.length) clauses.push(cur);
}
for (const c of clauses) for (const l of c) { const v = l > 0 ? l : -l; if (v > nv) nv = v; }

// parse model
const model = new Int8Array(nv + 1); // 1 = true, -1 = false, 0 = unset
const mtext = fs.readFileSync(modelPath, 'utf8');
for (const s of mtext.split(/\s+/)) {
  const n = parseInt(s, 10);
  if (Number.isNaN(n) || n === 0) continue;
  const v = n > 0 ? n : -n;
  if (v > nv) { console.error('model var out of range: ' + n); process.exit(1); }
  model[v] = n > 0 ? 1 : -1;
}
let unset = 0;
for (let v = 1; v <= nv; v++) if (model[v] === 0) unset++;

// V1: decode cells (n inferred from header line "p cnf" not needed; n*n = board)
// board size: from CNF name convention or infer: cell vars are 1..N with N = n*n.
// We take N from the generator convention: cells 1..n*n, aux after. Infer n from
// the forbidden-quad clauses is overkill; require n via env or infer square.
// The plain encoding pins cells 1..n*n; find n by requiring the quad clauses use
// only cell vars <= n*n. Simplest: accept n as argv[5] optional, else infer from
// max cell var appearing in 4-literal all-negative clauses.
let maxCell = 0;
for (const c of clauses) {
  if (c.length === 4 && c[0] < 0 && c[1] < 0 && c[2] < 0 && c[3] < 0) {
    for (const l of c) { const v = -l; if (v > maxCell) maxCell = v; }
  }
}
let n = Math.sqrt(maxCell);
if (!Number.isInteger(n)) { console.error('cannot infer board size, maxCell=' + maxCell); process.exit(1); }
const N = n * n;
const stones = [];
for (let p = 1; p <= N; p++) if (model[p] === 1) stones.push(p - 1); // 0-indexed cells

// V2: direct determinant over all 4-subsets
function det3(m) { return m[0]*(m[4]*m[8]-m[5]*m[7]) - m[1]*(m[3]*m[8]-m[5]*m[6]) + m[2]*(m[3]*m[7]-m[4]*m[6]); }
const px = [], py = [], pw = [];
for (let p = 0; p < N; p++) { const x = p % n, y = (p / n) | 0; px.push(x); py.push(y); pw.push(x*x + y*y); }
let detChecked = 0, detZero = 0;
const s = stones.length;
for (let i = 0; i < s - 3; i++) for (let j = i+1; j < s - 2; j++) for (let k = j+1; k < s - 1; k++) for (let l = k+1; l < s; l++) {
  const a = stones[i];
  const d = det3([px[stones[j]]-px[a], py[stones[j]]-py[a], pw[stones[j]]-pw[a],
                  px[stones[k]]-px[a], py[stones[k]]-py[a], pw[stones[k]]-pw[a],
                  px[stones[l]]-px[a], py[stones[l]]-py[a], pw[stones[l]]-pw[a]]);
  detChecked++;
  if (d === 0) detZero++;
}

// V3: full CNF evaluation
let violated = 0;
for (const c of clauses) {
  let sat = false;
  for (const l of c) {
    const v = l > 0 ? l : -l;
    const a = model[v];
    if (a === 0) { console.error('unset var in clause eval: ' + v); process.exit(1); }
    if (l > 0 ? a === 1 : a === -1) { sat = true; break; }
  }
  if (!sat) violated++;
}

// V4: censusA forbidden-quad scan
const occ = new Uint8Array(N);
for (const p of stones) occ[p] = 1;
let occQuads = 0;
{
  const qa = [];
  for (let a = 0; a < N-3; a++) { const wa = pw[a], xa = px[a], ya = py[a];
    for (let b = a+1; b < N-2; b++) { const bw = pw[b]-wa, bx = px[b]-xa, by = py[b]-ya;
      for (let c2 = b+1; c2 < N-1; c2++) { const cw = pw[c2]-wa, cx = px[c2]-xa, cy = py[c2]-ya;
        const c1 = bx*cy - by*cx, c3 = bw*cx - bx*cw;
        const c2c = by*cw - bw*cy;
        for (let d = c2+1; d < N; d++) {
          if (c1*(pw[d]-wa) + c2c*(px[d]-xa) + c3*(py[d]-ya) === 0) qa.push([a,b,c2,d]);
        }
      }
    }
  }
  for (const [a,b,c2,d] of qa) if (occ[a] && occ[b] && occ[c2] && occ[d]) occQuads++;
}

const ok = stones.length === expK && detZero === 0 && violated === 0 && occQuads === 0 && unset === 0;
console.log(JSON.stringify({
  verdict: ok ? 'WITNESS-VERIFIED' : 'WITNESS-REJECTED',
  n, stones: stones.length, expectedK: expK, cells0indexed: stones,
  det4x4Checked: detChecked, det4x4Zero: detZero,
  cnfClauses: clauses.length, cnfViolated: violated,
  censusForbiddenQuadsOccupied: occQuads,
  modelUnsetVars: unset
}, null, 2));
process.exit(ok ? 0 : 2);
