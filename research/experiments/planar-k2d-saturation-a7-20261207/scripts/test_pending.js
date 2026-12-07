// test_pending.js — did a checkpoint's PENDING candidate (the one fetched but not
// yet applied when a run died) succeed? Derived from pack_enum2.js (same
// applyTriple). Replays the checkpoint's committed prefix, then applies the
// pending candidate (index nextIdx-1 at level ck.level). Reports:
//   {pending_applied: false}  -> the candidate fails (dead-end): the old (v2/v2.1)
//                                resume lost only its dead++ — search coverage intact.
//   {pending_applied: true, prefix_ok, ...} -> the candidate succeeds: the old resume
//                                dropped this candidate's ENTIRE SUBTREE — the run that
//                                resumed from this checkpoint is incomplete and the
//                                subtree must be searched separately.
// Usage: node test_pending.js <a> <m> <catalog.json> <ckpt.json>
'use strict';
const fs = require('fs');
const a = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const quads = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
const ck = JSON.parse(fs.readFileSync(process.argv[5], 'utf8'));
const N = a * m;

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
const triples = [];
for (let y1 = 0; y1 < m; y1++) for (let y2 = y1 + 1; y2 < m; y2++) for (let y3 = y2 + 1; y3 < m; y3++) {
  triples.push({ ys: [y1, y2, y3], sums: [y1 + y2, y1 + y3, y2 + y3] });
}
const colSumOwner = new Int32Array(2 * m).fill(-1);
const rowSumOwner = new Int32Array(2 * a + 1).fill(-1);
const rowCnt = new Int8Array(m);
const rowSet = Array.from({ length: m }, () => []);
const inW = new Uint8Array(N);
const wList = new Int32Array(N); let wN = 0;
const c2s = Array.from({ length: a }, () => []);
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

// replay committed prefix
let prefixOk = true;
for (let y = 0; y < ck.level; y++) {
  if (!applyTriple(y, ck.stack[y])) { prefixOk = false; break; }
}
const pendingIdx = ck.nextIdx - 1;
let pendingApplied = false;
let pendingId = -1;
if (prefixOk && pendingIdx >= 0) {
  if (ck.level === 0) {
    // level-0 candidate list is the (possibly sliced) reflection-filtered l0;
    // ckpt nextIdx is slice-relative (v2.1+) or absolute (v2, when l0lo=0).
    const l0full = triples.map((t, i) => i).filter(i => {
      const t = triples[i].ys;
      const r = [m - 1 - t[2], m - 1 - t[1], m - 1 - t[0]];
      return !(t[0] > r[0] || (t[0] === r[0] && (t[1] > r[1] || (t[1] === r[1] && t[2] > r[2]))));
    });
    pendingId = l0full[ck.l0lo + pendingIdx];
  } else {
    pendingId = pendingIdx; // levels > 0 index the full triples array directly
  }
  pendingApplied = applyTriple(ck.level, pendingId);
}
console.log(JSON.stringify({
  a: ck.a, m: ck.m, l0lo: ck.l0lo, l0hi: ck.l0hi, level: ck.level, nextIdx: ck.nextIdx,
  stack: ck.stack, prefix_ok: prefixOk, pending_candidate: pendingId,
  pending_applied: pendingApplied,
  verdict: !prefixOk ? 'PREFIX-REPLAY-FAILED' : (pendingApplied ? 'SUBTREE-LOST-BY-OLD-RESUME' : 'dead-end-no-loss')
}));
