// count_to_position.js — position-targeted node/dead counter for cross-implementation
// prefix agreement checks. Derived from pack_enum2.js (same candidate order, same
// counting semantics). The stop check sits at the EXACT program point where
// pack_enum2.js / pack_enum2_py.py save checkpoints: right after fetching the
// candidate (nodes already includes it, idxArr[x] already incremented, applyTriple
// NOT yet called). Hence at the stop point, (nodes, dead) are directly comparable
// with the target checkpoint's (nodes, dead) fields — no off-by-one.
// If the DFS exhausts the space without hitting the target, it reports reached:false
// (with the final counts) — this indicates an order disagreement between the
// implementation that produced T and this counter.
// NOTE: valid for negative searches and for positions before the first witness
// (pack_enum2 stops counting at the first witness; this counter would continue).
//
// Usage: node count_to_position.js <a> <m> <catalog.json> <target.json>
// Env: L0LO/L0HI must match the target's l0lo/l0hi.
// Output: {a,m,l0lo,l0hi,reached,nodes,dead,wall_ms,target:{level,nextIdx,stack}}
'use strict';
const fs = require('fs');
const a = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const quads = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
const T = JSON.parse(fs.readFileSync(process.argv[5], 'utf8'));
const N = a * m;
const t0 = Date.now();

// ---- pair -> complementary pairs (CSR) — identical to pack_enum2.js ----
const pairStart = new Int32Array(N * N + 1);
for (const q of quads) {
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    const idx = Math.min(q[i], q[j]) * N + Math.max(q[i], q[j]);
    pairStart[idx + 1] += 2;
  }
}
for (let i = 0; i < N * N; i++) pairStart[i + 1] += pairStart[i];
const pairData = new Int32Array(pairStart[N * N]);
{
  const pos = pairStart.slice(0, N * N);
  for (const q of quads) {
    for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
      const u = q[i], v = q[j];
      const idx = Math.min(u, v) * N + Math.max(u, v);
      let w = -1, z = -1;
      for (let k = 0; k < 4; k++) { if (k !== i && k !== j) { if (w < 0) w = q[k]; else z = q[k]; } }
      pairData[pos[idx]++] = w; pairData[pos[idx]++] = z;
    }
  }
}

// ---- triples ----
const triples = [];
for (let y1 = 0; y1 < m; y1++) for (let y2 = y1 + 1; y2 < m; y2++) for (let y3 = y2 + 1; y3 < m; y3++) {
  triples.push({ ys: [y1, y2, y3], sums: [y1 + y2, y1 + y3, y2 + y3] });
}
const reflOk = (t) => {
  const r = [m - 1 - t.ys[2], m - 1 - t.ys[1], m - 1 - t.ys[0]];
  return !(t.ys[0] > r[0] || (t.ys[0] === r[0] && (t.ys[1] > r[1] || (t.ys[1] === r[1] && t.ys[2] > r[2]))));
};
const l0full = triples.map((t, i) => i).filter(i => reflOk(triples[i]));
const L0LO = parseInt(process.env.L0LO || '0', 10);
const L0HI = parseInt(process.env.L0HI || String(l0full.length), 10);
// v2.1: slice the level-0 list (same fix as pack_enum2.js v2.1). Target checkpoints
// produced by v2.1 split runs carry slice-relative level-0 nextIdx values, which
// match this counter's slice-relative idxArr[0]. Full-space targets (L0LO=0,
// L0HI=len) behave identically to the original.
const l0 = l0full.slice(L0LO, L0HI);
if (T.l0lo !== L0LO || T.l0hi !== L0HI) {
  console.log(JSON.stringify({ error: 'l0 range mismatch', target: [T.l0lo, T.l0hi], env: [L0LO, L0HI] }));
  process.exit(2);
}

// ---- state (identical to pack_enum2.js) ----
const colSumOwner = new Int32Array(2 * m).fill(-1);
const rowSumOwner = new Int32Array(2 * a + 1).fill(-1);
const rowCnt = new Int8Array(m);
const rowSet = Array.from({ length: m }, () => []);
const inW = new Uint8Array(N);
const wList = new Int32Array(N); let wN = 0;
const c2s = Array.from({ length: a }, () => []);
let nodes = 0, dead = 0;
const npScratch = new Int32Array(3 * a);

function applyTriple(x, ti) {
  const t = triples[ti];
  for (const s of t.sums) { const own = colSumOwner[s]; if (own !== -1 && own !== x) return false; }
  for (const y of t.ys) if (rowCnt[y] >= 3) return false;
  let np = 0;
  for (const y of t.ys) {
    for (const x2 of rowSet[y]) {
      const s = x + x2;
      const own = rowSumOwner[s];
      if (own !== -1 && own !== y) return false;
      npScratch[np++] = s; npScratch[np++] = y;
    }
  }
  for (let i = 0; i < np; i += 2) for (let j = i + 2; j < np; j += 2) {
    if (npScratch[i] === npScratch[j] && npScratch[i + 1] !== npScratch[j + 1]) return false;
  }
  let fail = false;
  for (let k = 0; k < 3 && !fail; k++) {
    const pt = x + a * t.ys[k];
    for (let i = 0; i < wN && !fail; i++) {
      const u = wList[i];
      const idx = Math.min(pt, u) * N + Math.max(pt, u);
      for (let p = pairStart[idx]; p < pairStart[idx + 1]; p += 2) {
        if (inW[pairData[p]] && inW[pairData[p + 1]]) { fail = true; break; }
      }
    }
    for (let kk = 0; kk < k && !fail; kk++) {
      const u = x + a * t.ys[kk];
      const idx = Math.min(pt, u) * N + Math.max(pt, u);
      for (let p = pairStart[idx]; p < pairStart[idx + 1]; p += 2) {
        if (inW[pairData[p]] && inW[pairData[p + 1]]) { fail = true; break; }
      }
    }
    inW[pt] = 1;
  }
  for (let k = 0; k < 3; k++) inW[x + a * t.ys[k]] = 0;
  if (fail) return false;
  const journal = c2s[x]; journal.length = 0;
  for (const s of t.sums) colSumOwner[s] = x;
  for (let i = 0; i < np; i += 2) {
    const s = npScratch[i], y = npScratch[i + 1];
    journal.push(s, rowSumOwner[s]);
    rowSumOwner[s] = y;
  }
  for (const y of t.ys) { rowSet[y].push(x); rowCnt[y]++; const pt = x + a * y; inW[pt] = 1; wList[wN++] = pt; }
  return true;
}

function undoTriple(x, ti) {
  const t = triples[ti];
  for (const y of t.ys) { rowSet[y].pop(); rowCnt[y]--; inW[x + a * y] = 0; }
  wN -= 3;
  const journal = c2s[x];
  for (let i = journal.length - 2; i >= 0; i -= 2) rowSumOwner[journal[i]] = journal[i + 1];
  journal.length = 0;
  for (const s of t.sums) colSumOwner[s] = -1;
}

// ---- main: replicate the DFS, stop at the checkpoint-save point matching T ----
const cur = new Int32Array(a).fill(-1);
const idxArr = new Int32Array(a + 1);
let x = 0;
idxArr[0] = 0;
let reached = false;
while (x >= 0) {
  if (x === a) { undoTriple(x - 1, cur[x - 1]); x--; continue; } // witnesses exist past target; not needed for counting
  const list = x === 0 ? l0 : null;
  const n = list ? list.length : triples.length;
  if (idxArr[x] >= n) {
    if (x === 0) break;
    undoTriple(x - 1, cur[x - 1]); x--; continue;
  }
  const ti = list ? list[idxArr[x]++] : idxArr[x]++;
  nodes++;
  if (x === T.level && idxArr[x] === T.nextIdx) {
    let sm = true;
    for (let y = 0; y < x; y++) if (cur[y] !== T.stack[y]) { sm = false; break; }
    if (sm) { reached = true; break; } // report BEFORE applyTriple: ckpt semantics
  }
  if (applyTriple(x, ti)) { cur[x] = ti; x++; idxArr[x] = 0; }
  else dead++;
}

console.log(JSON.stringify({
  a, m, l0lo: L0LO, l0hi: L0HI, reached, stack_prefix_match: reached ? true : stackMatch,
  nodes, dead, wall_ms: Date.now() - t0,
  target: { level: T.level, nextIdx: T.nextIdx, stack: T.stack }
}));
