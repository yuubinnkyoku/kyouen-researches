// pack_enum.js — EXHAUSTIVE column-major enumeration of 15-point safe-set
// candidates in the 5 x 11 plane under the necessary constraints:
//   C1: 15 column pair-sums (y1+y2) cross-column distinct (else concyclic 2+2).
//   C2: row pair-sums (x1+x2) cross-row distinct, values in [1,7] (else concyclic 2+2).
//   caps: exactly 3 points per column (15 pts, cap 3), rows <= 3 (4-in-row = line).
// Every 15-point witness satisfies these, so the enumeration is COMPLETE:
//   - a score-0 leaf IS a witness (K_2D(5,11) = 15, m_stab(5) = 11);
//   - if every leaf has score >= 1 (or no leaf), NO 15-point safe set exists,
//     K_2D(5,11) <= 14; with published K_2D(5,10)=14 + monotonicity: = 14 exactly,
//     m_stab(5) >= 12 (saturation-rule refutation at a=5).
// y-reflection symmetry (y -> 10-y, an isometry) halves the search: column 0's
// triple is kept only if <= its reflection.
// Usage: node pack_enum.js <a> <m> <quads.json>
'use strict';
const fs = require('fs');
const a = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const quads = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
const N = a * m;
const TARGET = 3 * a;
const qf = new Int16Array(quads.length * 4);
for (let i = 0; i < quads.length; i++) for (let j = 0; j < 4; j++) qf[i * 4 + j] = quads[i][j];

// all triples y1<y2<y3 with their pair sums
const triples = [];
for (let y1 = 0; y1 < m; y1++) for (let y2 = y1 + 1; y2 < m; y2++) for (let y3 = y2 + 1; y3 < m; y3++) {
  triples.push({ ys: [y1, y2, y3], sums: [y1 + y2, y1 + y3, y2 + y3] });
}
const refl = (t) => [m - 1 - t.ys[2], m - 1 - t.ys[1], m - 1 - t.ys[0]];

// state
const colRows = Array.from({ length: a }, () => []); // y's per column
const rowSet = Array.from({ length: m }, () => []);  // x's per row
const rowCnt = new Int8Array(m);
const sumOwner = new Int8Array(2 * m).fill(-1);      // C1: y-pair-sum -> column
const rowSumOwner = new Int8Array(2 * a + 1).fill(-1); // C2: x-pair-sum -> row
const inW = new Uint8Array(N);
let nodes = 0, leaves = 0, scored = 0, minScore = 99, witness = null;
let t0 = Date.now();
const ABORT_MS = parseInt(process.env.ABORT_MS || '0', 10);

function scoreCheck() {
  // returns true if a forbidden quad is fully contained (score >= 1)
  for (let i = 0; i < quads.length; i++) {
    const b = i * 4;
    if (inW[qf[b]] && inW[qf[b + 1]] && inW[qf[b + 2]] && inW[qf[b + 3]]) return true;
  }
  return false;
}

function dfs(x) {
  nodes++;
  if ((nodes & 0xFFFFFFF) === 0) {
    const dt = Date.now() - t0;
    console.error(`nodes=${nodes} leaves=${leaves} minScore=${minScore} dt=${dt}ms`);
    if (ABORT_MS && dt > ABORT_MS) { console.error('ABORT'); process.exit(3); }
  }
  if (x === a) {
    leaves++;
    const bad = scoreCheck();
    if (!bad) {
      witness = colRows.map(c => [...c]);
      return;
    }
    scored++;
    return;
  }
  for (const t of triples) {
    if (x === 0 && !process.env.NOREFL) {
      // y-reflection canonical filter
      const r = refl(t);
      if (t.ys[0] > r[0] || (t.ys[0] === r[0] && (t.ys[1] > r[1] || (t.ys[1] === r[1] && t.ys[2] > r[2])))) continue;
    }
    // C1: sums disjoint from other columns
    let c1ok = true;
    for (const s of t.sums) { const own = sumOwner[s]; if (own !== -1 && own !== x) { c1ok = false; break; } }
    if (!c1ok) continue;
    // row caps
    let capok = true;
    for (const y of t.ys) if (rowCnt[y] >= 3) { capok = false; break; }
    if (!capok) continue;
    // C2: new row pairs (x, x') for existing x' in each row
    const newPairs = []; // [sum, row] to set
    let c2ok = true;
    for (const y of t.ys) {
      for (const x2 of rowSet[y]) {
        const s = x + x2;
        const own = rowSumOwner[s];
        if (own !== -1 && own !== y) { c2ok = false; break; }
        newPairs.push(s, y);
      }
      if (!c2ok) break;
    }
    if (!c2ok) continue;
    // C2 within this commit: same sum in two different rows of the new pairs
    for (let i = 0; i < newPairs.length; i += 2) {
      for (let j = i + 2; j < newPairs.length; j += 2) {
        if (newPairs[i] === newPairs[j] && newPairs[i + 1] !== newPairs[j + 1]) { c2ok = false; break; }
      }
      if (!c2ok) break;
    }
    if (!c2ok) continue;
    // commit
    for (const s of t.sums) sumOwner[s] = x;
    for (let i = 0; i < newPairs.length; i += 2) rowSumOwner[newPairs[i]] = newPairs[i + 1];
    for (const y of t.ys) { colRows[x].push(y); rowSet[y].push(x); rowCnt[y]++; inW[x + a * y] = 1; }
    dfs(x + 1);
    // backtrack
    for (const y of t.ys) { colRows[x].pop(); rowSet[y].pop(); rowCnt[y]--; inW[x + a * y] = 0; }
    for (const s of t.sums) sumOwner[s] = -1;
    for (let i = 0; i < newPairs.length; i += 2) rowSumOwner[newPairs[i]] = -1;
    if (witness) return;
  }
}
dfs(0);
const dt = Date.now() - t0;
if (witness) {
  const pts = [];
  for (let x = 0; x < a; x++) for (const y of witness[x]) pts.push(x + a * y);
  pts.sort((u, v) => u - v);
  console.log(JSON.stringify({ a, m, found: true, witness: pts, nodes, leaves, wall_ms: dt }));
} else {
  console.log(JSON.stringify({ a, m, found: false, nodes, leaves, scored, wall_ms: dt }));
}
