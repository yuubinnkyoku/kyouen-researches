// pack_enum2.js — column-by-column witness enumeration with INCREMENTAL catalog pruning.
//
// Target: 3a-point safe sets ("witnesses") in the a×m grid (id = x + a*y, x<a columns, y<m rows).
// Structure (necessary-condition lemmas K1758/K1759, published):
//   - each column holds EXACTLY 3 witness points  -> one triple of rows per column,
//   - C1: column pair-sums (y_i+y_j) are cross-column disjoint,
//   - C2: row pair-sums (x+x') are cross-row disjoint,
//   - row cap: <= 3 points per row.
// Catalog: quads_<a>x<m>.json lists ALL forbidden 4-subsets (concyclic OR collinear;
// verified to contain row/col/diagonal collinear quads). A witness contains none of them.
// The catalog is the ground truth and SUBSUMES C1/C2/caps (each fires exactly when a
// forbidden quad's 4th point is placed); C1/C2/caps are kept as cheap pre-filters.
// NEW in v2: the catalog is enforced INCREMENTALLY at apply time via a per-pair
// complementary-pair table (pair (u,v) -> list of (w,z) with {u,v,w,z} forbidden).
// A triple is rejected the moment it completes a forbidden quad with already-placed
// points. Complete assignments are therefore automatically catalog-clean.
//
// Iterative DFS with exact checkpoint/resume (full backtracking through all levels)
// and L0 range split via env L0LO/L0HI.
//
// Usage: node pack_enum2.js <a> <m> <catalog.json> <ckpt.json> <budgetMs>
// Output: single-line JSON {a,m,found,witness?,nodes,dead,wall_ms}; exit 3 = budget hit
// (checkpoint saved), exit 4 = resume failed, exit 0 = complete.
'use strict';
const fs = require('fs');
const a = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const quads = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
const ckptFile = process.argv[5];
const budgetMs = parseInt(process.argv[6], 10) || 200000;
const N = a * m;
const t0 = Date.now();

// ---- pair -> complementary pairs (CSR) ----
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
// v2.1 FIX (a7 lane, 2026-12-07): in K1784's v2 the L0LO/L0HI env vars were written
// to checkpoints and checked on resume but NEVER used to restrict the level-0
// candidate list, so "split" workers each searched the FULL l0 space from position 0
// (duplicated work; results stayed sound because each worker was a complete
// full-space search). v2.1 slices the level-0 list to l0full[L0LO..L0HI) so splits
// partition the space. Level-0 resume needs an offset fix: ckpt stack[0] holds an
// ABSOLUTE triple index, while idxArr[0] is now slice-relative.
const l0 = l0full.slice(L0LO, L0HI);

// ---- state ----
const colSumOwner = new Int32Array(2 * m).fill(-1); // C1: y-pair-sum -> column
const rowSumOwner = new Int32Array(2 * a + 1).fill(-1); // C2: x-pair-sum -> row
const rowCnt = new Int8Array(m);
const rowSet = Array.from({ length: m }, () => []); // x's per row
const inW = new Uint8Array(N);
const wList = new Int32Array(N); let wN = 0; // placed witness points
// per-level C2 undo journal: (s, prevOwner) pairs
const c2s = Array.from({ length: a }, () => []);
let nodes = 0, dead = 0, witness = null;

// scratch for C2 same-commit check
const npScratch = new Int32Array(3 * a);
let lastCkpt = 0;

function applyTriple(x, ti) {
  const t = triples[ti];
  // C1: column pair sums cross-column disjoint
  for (const s of t.sums) { const own = colSumOwner[s]; if (own !== -1 && own !== x) return false; }
  // row caps
  for (const y of t.ys) if (rowCnt[y] >= 3) return false;
  // C2: new row pairs vs existing owners
  let np = 0;
  for (const y of t.ys) {
    for (const x2 of rowSet[y]) {
      const s = x + x2;
      const own = rowSumOwner[s];
      if (own !== -1 && own !== y) return false;
      npScratch[np++] = s; npScratch[np++] = y;
    }
  }
  // C2 same-commit: equal sums in different rows
  for (let i = 0; i < np; i += 2) for (let j = i + 2; j < np; j += 2) {
    if (npScratch[i] === npScratch[j] && npScratch[i + 1] !== npScratch[j + 1]) return false;
  }
  // catalog: incremental quad completion via complementary pairs.
  // Process the 3 new points in order; point k is checked against inW (which
  // already contains earlier new points), so every quad with >=1 new point is caught.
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
    inW[pt] = 1; // temp-visible to later new points; cleared below
  }
  for (let k = 0; k < 3; k++) inW[x + a * t.ys[k]] = 0; // clear temps (failure-safe)
  if (fail) return false;
  // commit
  const journal = c2s[x]; journal.length = 0;
  for (const s of t.sums) colSumOwner[s] = x;
  for (let i = 0; i < np; i += 2) {
    const s = npScratch[i], y = npScratch[i + 1];
    journal.push(s, rowSumOwner[s]); // prev owner is -1 or y (check guaranteed)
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

// ---- checkpoint ----
const cur = new Int32Array(a).fill(-1);
const idxArr = new Int32Array(a + 1);
function saveCkpt(x) {
  const st = [];
  for (let k = 0; k < a; k++) st.push(cur[k]);
  fs.writeFileSync(ckptFile, JSON.stringify({ a, m, l0lo: L0LO, l0hi: L0HI, stack: st, level: x, nextIdx: idxArr[x], nodes, dead, wall: Date.now() - t0 }));
}

// ---- resume ----
let x = 0;
idxArr[0] = 0;
if (fs.existsSync(ckptFile)) {
  const ck = JSON.parse(fs.readFileSync(ckptFile, 'utf8'));
  if (ck.a === a && ck.m === m && ck.l0lo === L0LO && ck.l0hi === L0HI) {
    for (let y = 0; y < ck.level; y++) {
      if (!applyTriple(y, ck.stack[y])) { fs.writeSync(2, 'RESUME FAILED at level ' + y + '\n'); process.exit(4); }
      cur[y] = ck.stack[y]; idxArr[y] = ck.stack[y] + 1;
    }
    // v2.1: level-0 idx is slice-relative; ckpt stack[0] is an absolute triple index.
    if (ck.level > 0) idxArr[0] = l0full.indexOf(ck.stack[0]) + 1 - L0LO;
    nodes = ck.nodes || 0; dead = ck.dead || 0;
    x = ck.level;
    // v2.2 FIX (a7 lane, 2026-12-07): checkpoints are saved AFTER fetching the
    // current candidate (nodes includes it) but BEFORE applyTriple. The old resume
    // set idxArr[x] = ck.nextIdx, which SKIPPED that pending candidate entirely:
    // its dead++ was lost (off-by-one in dead) and, if it would have succeeded,
    // its whole subtree was silently dropped (incomplete search). v2.2 steps back
    // one candidate and un-counts it, so the pending candidate is re-processed
    // exactly as in a fresh run.
    if (ck.nextIdx > 0) { idxArr[x] = ck.nextIdx - 1; nodes = Math.max(0, nodes - 1); }
    else idxArr[x] = ck.nextIdx;
    fs.writeSync(2, `resumed at level ${x} idx ${ck.nextIdx} nodes=${nodes} dead=${dead}\n`);
  } else fs.writeSync(2, 'checkpoint mismatch, fresh start\n');
}

// ---- iterative DFS with full backtracking ----
let found = false;
while (x >= 0) {
  if (x === a) { // complete assignment = witness (catalog-clean by construction)
    witness = [];
    for (let pp = 0; pp < N; pp++) if (inW[pp]) witness.push(pp);
    found = true; break;
  }
  const list = x === 0 ? l0 : null;
  const n = list ? list.length : triples.length;
  if (idxArr[x] >= n) {
    if (x === 0) break;
    undoTriple(x - 1, cur[x - 1]); x--; continue;
  }
  const ti = list ? list[idxArr[x]++] : idxArr[x]++;
  nodes++;
  if ((nodes & 0xFFFF) === 0) {
    const dt = Date.now() - t0;
    if (dt - lastCkpt > 15000) { lastCkpt = dt; saveCkpt(x); fs.writeSync(2, `ckpt@${dt}ms x=${x} i=${idxArr[x]} nodes=${nodes} dead=${dead}\n`); }
    if (dt > budgetMs) { saveCkpt(x); fs.writeSync(2, `BUDGET exit at ${dt}ms nodes=${nodes}\n`); process.exit(3); }
  }
  if (applyTriple(x, ti)) { cur[x] = ti; x++; idxArr[x] = 0; }
  else dead++;
}

if (found) {
  const pts = witness.slice().sort((u, v) => u - v);
  console.log(JSON.stringify({ a, m, found: true, witness: pts, nodes, dead, wall_ms: Date.now() - t0 }));
} else {
  console.log(JSON.stringify({ a, m, found: false, nodes, dead, wall_ms: Date.now() - t0 }));
}
try { fs.unlinkSync(ckptFile); } catch (e) {}
