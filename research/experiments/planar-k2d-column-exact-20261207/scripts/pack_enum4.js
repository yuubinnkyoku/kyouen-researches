// pack_enum4.js — generalized column-by-column safe-set enumeration with INCREMENTAL
// catalog pruning. Four modes (superset of pack_enum3.js; T/P code paths byte-equivalent):
//
//  T  ALLTRIPLES (default): k=3a safe sets. Identical search to pack_enum3 T-mode
//     (level 0 = y-reflection-canonical triples of column 0 with L0LO/L0HI slice;
//     levels 1..a-1 = all triples of columns 1..a-1).
//
//  P  PAIR (env PAIRC=c): k=3a-1 safe sets. Identical to pack_enum3 P-mode. Exactly one
//     column holds 2 points (column multiset forced by caps<=3: deficits-from-3 sum to 1).
//     Reflection orbit coverage: run c=0..floor((a-1)/2); self-reflective column
//     (2c=a-1) canonicalizes the pair to y1+y2<=m-1.
//
//  2P TWO-PAIR (env PAIRS="c1,c2", c1<c2): k=3a-2 safe sets, column multiset with two
//     deficit-1 columns: 2 pair columns (c1,c2) + (a-2) triple columns. Level 0 = pair
//     in column c1 (L0LO/L0HI slice), level 1 = pair in column c2, levels 2..a-1 =
//     triples of the remaining columns in increasing x order.
//     Completeness (no in-run canonicalization; over-coverage harmless): every k=3a-2
//     safe set has column deficits summing to 2 with all columns nonempty (an empty
//     column alone has deficit 3), so its multiset is exactly 2P or S. x-reflection
//     x->a-1-x maps pair columns (c1,c2) -> (a-1-c2, a-1-c1); each orbit has exactly
//     one member with c1+c2 <= a-1. Running all c1<c2 with c1+c2<=a-1 covers every
//     2P-type set at least once (Y-reflection images are enumerated redundantly).
//
//  S  SINGLE (env SINGLEC=c): k=3a-2 safe sets, one deficit-2 column: 1 single-point
//     column c + (a-1) triple columns. Level 0 = the single point (slice), levels
//     1..a-1 = triples. x-reflection maps single column c -> a-1-c; run
//     c=0..floor((a-1)/2) covers every S-type set at least once.
//
// Necessary conditions (published lemmas K1758/K1759): C1 column pair-sums
// cross-column disjoint, C2 row pair-sums cross-row disjoint, row cap <=3,
// column cap <=3 (4 collinear forbidden). Catalog quads_<a>x<m>.json = ground truth
// (all forbidden 4-subsets, concyclic OR collinear), enforced incrementally at
// apply time; complete assignments are automatically catalog-clean.
//
// Iterative DFS with exact checkpoint/resume (v2.2 semantics: the pending candidate
// at save time is re-processed on resume) and budget exit.
//
// Usage: node pack_enum4.js <a> <m> <catalog.json> <ckpt.json> <budgetMs>
//        [PAIRC=c | PAIRS=c1,c2 | SINGLEC=c in env]
// Output: single-line JSON {a,m,mode,...,found,witness?,nodes,dead,wall_ms};
// exit 3 = budget hit (checkpoint saved), exit 4 = resume failed, exit 0 = complete.
'use strict';
const fs = require('fs');
const a = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const quads = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
// SAFETY GUARD (2026-12-07 lesson): the catalog must be exactly for this a×m box.
{
  let maxId = 0; for (const q of quads) for (const p of q) if (p > maxId) maxId = p;
  if (maxId >= a * m) { fs.writeSync(2, `catalog/box mismatch: maxId ${maxId} >= N ${a * m}\n`); process.exit(5); }
}
const ckptFile = process.argv[5];
const budgetMs = parseInt(process.argv[6], 10) || 200000;
const N = a * m;
const t0 = Date.now();

let MODE = 'T', PAIRC = -1, C1_ = -1, C2_ = -1, SC = -1;
if (process.env.PAIRC !== undefined) {
  PAIRC = parseInt(process.env.PAIRC, 10); MODE = 'P';
  if (PAIRC < 0 || PAIRC >= a) { fs.writeSync(2, 'PAIRC out of range\n'); process.exit(4); }
} else if (process.env.PAIRS !== undefined) {
  const parts = process.env.PAIRS.split(',').map(s => parseInt(s, 10));
  C1_ = parts[0]; C2_ = parts[1]; MODE = '2P';
  if (!(C1_ >= 0 && C1_ < C2_ && C2_ < a)) { fs.writeSync(2, 'PAIRS out of range or not c1<c2\n'); process.exit(4); }
  if (C1_ + C2_ > a - 1) { fs.writeSync(2, 'PAIRS sum > a-1 (mirror-covered, do not run)\n'); process.exit(4); }
} else if (process.env.SINGLEC !== undefined) {
  SC = parseInt(process.env.SINGLEC, 10); MODE = 'S';
  if (SC < 0 || SC >= a) { fs.writeSync(2, 'SINGLEC out of range\n'); process.exit(4); }
}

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

// ---- candidate lists ----
const triples = [];
for (let y1 = 0; y1 < m; y1++) for (let y2 = y1 + 1; y2 < m; y2++) for (let y3 = y2 + 1; y3 < m; y3++) {
  triples.push({ ys: [y1, y2, y3], sums: [y1 + y2, y1 + y3, y2 + y3] });
}
const reflOk = (t) => {
  const r = [m - 1 - t.ys[2], m - 1 - t.ys[1], m - 1 - t.ys[0]];
  return !(t.ys[0] > r[0] || (t.ys[0] === r[0] && (t.ys[1] > r[1] || (t.ys[1] === r[1] && t.ys[2] > r[2]))));
};
const pairs = [];
for (let y1 = 0; y1 < m; y1++) for (let y2 = y1 + 1; y2 < m; y2++) pairs.push({ ys: [y1, y2], sums: [y1 + y2] });
const singles = [];
for (let y = 0; y < m; y++) singles.push({ ys: [y], sums: [] });

const L0LO = parseInt(process.env.L0LO || '0', 10);
let l0full;
if (MODE === 'T') {
  l0full = triples.map((t, i) => i).filter(i => reflOk(triples[i]));
} else if (MODE === 'P') {
  // canonicalize only for the self-reflective column 2c = a-1
  const selfRefl = (2 * PAIRC === a - 1);
  l0full = pairs.map((p, i) => i).filter(i => !selfRefl || pairs[i].ys[0] + pairs[i].ys[1] <= m - 1);
} else if (MODE === '2P') {
  l0full = pairs.map((p, i) => i); // no in-run canonicalization (over-coverage harmless)
} else { // S
  l0full = singles.map((s, i) => i); // no in-run canonicalization
}
const L0HI = parseInt(process.env.L0HI || String(l0full.length), 10);
const l0 = l0full.slice(L0LO, L0HI);

// level -> column mapping
const cols = []; // triple columns in increasing x order
for (let x = 0; x < a; x++) {
  if (MODE === 'P' && x === PAIRC) continue;
  if (MODE === '2P' && (x === C1_ || x === C2_)) continue;
  if (MODE === 'S' && x === SC) continue;
  cols.push(x);
}
const colOf = new Int32Array(a);
if (MODE === 'T') { for (let L = 0; L < a; L++) colOf[L] = L; }
else if (MODE === 'P') { colOf[0] = PAIRC; for (let L = 1; L < a; L++) colOf[L] = cols[L - 1]; }
else if (MODE === '2P') { colOf[0] = C1_; colOf[1] = C2_; for (let L = 2; L < a; L++) colOf[L] = cols[L - 2]; }
else { colOf[0] = SC; for (let L = 1; L < a; L++) colOf[L] = cols[L - 1]; }

// candidate accessor: level 0 -> l0 slice; 2P level 1 -> full pairs; else triples
const candAt = (L, i) => {
  if (L === 0) {
    if (MODE === 'T') return triples[l0[i]];
    if (MODE === 'P' || MODE === '2P') return pairs[l0[i]];
    return singles[l0[i]];
  }
  if (MODE === '2P' && L === 1) return pairs[i];
  return triples[i];
};
const listLen = (L) => L === 0 ? l0.length : (MODE === '2P' && L === 1 ? pairs.length : triples.length);

// ---- state ----
const colSumOwner = new Int32Array(2 * m).fill(-1); // C1: y-pair-sum -> column
const rowSumOwner = new Int32Array(2 * a + 1).fill(-1); // C2: x-pair-sum -> row
const rowCnt = new Int8Array(m);
const rowSet = Array.from({ length: m }, () => []); // x's per row
const inW = new Uint8Array(N);
const wList = new Int32Array(N); let wN = 0; // placed witness points
const c2s = Array.from({ length: a }, () => []); // per-level C2 undo journal
let nodes = 0, dead = 0, witness = null;
const npScratch = new Int32Array(3 * a);
let lastCkpt = 0;

// generic column assignment apply: x = column, cand = {ys, sums}
function applyCol(x, cand) {
  const ys = cand.ys, sums = cand.sums;
  for (const s of sums) { const own = colSumOwner[s]; if (own !== -1 && own !== x) return false; }
  for (const y of ys) if (rowCnt[y] >= 3) return false;
  let np = 0;
  for (const y of ys) {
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
  for (let k = 0; k < ys.length && !fail; k++) {
    const pt = x + a * ys[k];
    for (let i = 0; i < wN && !fail; i++) {
      const u = wList[i];
      const idx = Math.min(pt, u) * N + Math.max(pt, u);
      for (let p = pairStart[idx]; p < pairStart[idx + 1]; p += 2) {
        if (inW[pairData[p]] && inW[pairData[p + 1]]) { fail = true; break; }
      }
    }
    for (let kk = 0; kk < k && !fail; kk++) {
      const u = x + a * ys[kk];
      const idx = Math.min(pt, u) * N + Math.max(pt, u);
      for (let p = pairStart[idx]; p < pairStart[idx + 1]; p += 2) {
        if (inW[pairData[p]] && inW[pairData[p + 1]]) { fail = true; break; }
      }
    }
    inW[pt] = 1; // temp-visible to later new points; cleared below
  }
  for (let k = 0; k < ys.length; k++) inW[x + a * ys[k]] = 0; // clear temps (failure-safe)
  if (fail) return false;
  const journal = c2s[x]; journal.length = 0;
  for (const s of sums) colSumOwner[s] = x;
  for (let i = 0; i < np; i += 2) {
    const s = npScratch[i], y = npScratch[i + 1];
    journal.push(s, rowSumOwner[s]);
    rowSumOwner[s] = y;
  }
  for (const y of ys) { rowSet[y].push(x); rowCnt[y]++; const pt = x + a * y; inW[pt] = 1; wList[wN++] = pt; }
  return true;
}

function undoCol(x, cand) {
  const ys = cand.ys;
  for (const y of ys) { rowSet[y].pop(); rowCnt[y]--; inW[x + a * y] = 0; }
  wN -= ys.length;
  const journal = c2s[x];
  for (let i = journal.length - 2; i >= 0; i -= 2) rowSumOwner[journal[i]] = journal[i + 1];
  journal.length = 0;
  for (const s of cand.sums) colSumOwner[s] = -1;
}

// ---- checkpoint ----
const cur = new Int32Array(a).fill(-1);
const idxArr = new Int32Array(a + 1);
function saveCkpt(x) {
  const st = [];
  for (let k = 0; k < a; k++) st.push(cur[k]);
  fs.writeFileSync(ckptFile, JSON.stringify({ a, m, mode: MODE, pairc: PAIRC, c1: C1_, c2: C2_, sc: SC, l0lo: L0LO, l0hi: L0HI, stack: st, level: x, nextIdx: idxArr[x], nodes, dead, wall: Date.now() - t0 }));
}

// ---- resume ----
let x = 0;
idxArr[0] = 0;
if (fs.existsSync(ckptFile)) {
  const ck = JSON.parse(fs.readFileSync(ckptFile, 'utf8'));
  if (ck.a === a && ck.m === m && ck.mode === MODE && ck.pairc === PAIRC && ck.c1 === C1_ && ck.c2 === C2_ && ck.sc === SC && ck.l0lo === L0LO && ck.l0hi === L0HI) {
    for (let y = 0; y < ck.level; y++) {
      const cand = candAt(y, ck.stack[y]);
      if (!applyCol(colOf[y], cand)) { fs.writeSync(2, 'RESUME FAILED at level ' + y + '\n'); process.exit(4); }
      cur[y] = ck.stack[y]; idxArr[y] = ck.stack[y] + 1;
    }
    nodes = ck.nodes || 0; dead = ck.dead || 0;
    x = ck.level;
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
  const n = listLen(x);
  if (idxArr[x] >= n) {
    if (x === 0) break;
    undoCol(colOf[x - 1], candAt(x - 1, cur[x - 1])); x--; continue;
  }
  const i = idxArr[x]++;
  nodes++;
  if ((nodes & 0xFFFF) === 0) {
    const dt = Date.now() - t0;
    if (dt - lastCkpt > 15000) { lastCkpt = dt; saveCkpt(x); fs.writeSync(2, `ckpt@${dt}ms x=${x} i=${idxArr[x]} nodes=${nodes} dead=${dead}\n`); }
    if (dt > budgetMs) { saveCkpt(x); fs.writeSync(2, `BUDGET exit at ${dt}ms nodes=${nodes}\n`); process.exit(3); }
  }
  if (applyCol(colOf[x], candAt(x, i))) { cur[x] = i; x++; idxArr[x] = 0; }
  else dead++;
}

const tag = MODE === 'P' ? { pairc: PAIRC } : MODE === '2P' ? { c1: C1_, c2: C2_ } : MODE === 'S' ? { singlec: SC } : {};
if (found) {
  const pts = witness.slice().sort((u, v) => u - v);
  console.log(JSON.stringify({ a, m, mode: MODE, ...tag, found: true, witness: pts, nodes, dead, wall_ms: Date.now() - t0 }));
} else {
  console.log(JSON.stringify({ a, m, mode: MODE, ...tag, found: false, nodes, dead, wall_ms: Date.now() - t0 }));
}
try { fs.unlinkSync(ckptFile); } catch (e) {}
