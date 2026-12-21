// Exhaustive backtracking for complete caps of size K in AG(2,16). v2
//
// Rigor: any complete cap S with |S|=K>=3 contains a triangle; AGL(2,16) acts
// transitively on triangles and preserves caps/secants/coverage/completeness,
// so WLOG the triangle is A=(0,0), B=(1,0), C=(0,1) (point ids 0, 1, 16 with
// id = 16*x + y; free points with id 2..15 lie on the secant x=0 and are
// never addable).
//
// Complete branching: next point must be addable (cap invariant) and have id
// greater than the last free point (canonical order, no duplicates).
//
// Sound pruning (must-join counting): an uncovered point p that cannot be
// covered even by future placements must itself join S; if more such points
// exist than the remaining budget r, backtrack. "Cannot be covered": every
// line through p with lineCnt==1 has no addable point (other than p), and
// every line with lineCnt==0 has <2 addable points (usable only when r>=2).
// Addability is monotone decreasing, so current addable sets over-estimate
// future ones -> prune is sound. Applied when r<=2.
//
// Usage: node bb16.js K [maxNodes]
'use strict';
const fs = require('fs');
const K = parseInt(process.argv[2], 10);
const maxNodes = parseInt(process.argv[3] || '4000000000', 10);

const linesBin = fs.readFileSync('lines.bin');
const meta = JSON.parse(fs.readFileSync('meta.json', 'utf8'));
const N = meta.n, NL = meta.nlines, Q = 16;
const linePts = new Uint16Array(NL * Q);
for (let i = 0; i < NL * Q; i++) linePts[i] = linesBin.readUInt16LE(i * 2);
const ptLines = new Uint16Array(N * 17);
{
  const raw = fs.readFileSync('ptlines.bin');
  for (let i = 0; i < N * 17; i++) ptLines[i] = raw.readUInt16LE(i * 2);
}
const lineCnt = new Uint8Array(NL);
const inS = new Uint8Array(N);
const cnt2 = new Uint8Array(N);
let sz = 0;

function addPt(p) {
  inS[p] = 1; sz++;
  const base = p * 17;
  for (let t = 0; t < 17; t++) {
    const li = ptLines[base + t];
    const c = ++lineCnt[li];
    if (c === 2) {
      const lp = li * Q;
      for (let u = 0; u < Q; u++) cnt2[linePts[lp + u]]++;
    }
  }
}
function remPt(p) {
  inS[p] = 0; sz--;
  const base = p * 17;
  for (let t = 0; t < 17; t++) {
    const li = ptLines[base + t];
    const c = --lineCnt[li];
    if (c === 1) {
      const lp = li * Q;
      for (let u = 0; u < Q; u++) cnt2[linePts[lp + u]]--;
    }
  }
}
function isAddable(x) { return !inS[x] && cnt2[x] === 0; }
function covered(p) { return cnt2[p] > 0; }
function dead(p, r) {
  const base = p * 17;
  for (let t = 0; t < 17; t++) {
    const li = ptLines[base + t];
    const c = lineCnt[li];
    if (c === 1) {
      const lp = li * Q;
      for (let u = 0; u < Q; u++) {
        const x = linePts[lp + u];
        if (x !== p && isAddable(x)) return false;
      }
    } else if (c === 0 && r >= 2) {
      const lp = li * Q;
      let addable = 0;
      for (let u = 0; u < Q && addable < 2; u++) {
        const x = linePts[lp + u];
        if (x !== p && isAddable(x)) addable++;
      }
      if (addable >= 2) return false;
    }
  }
  return true;
}
function mustJoinExceeds(r) {
  let must = 0;
  for (let p = 0; p < N; p++) {
    if (!inS[p] && !covered(p) && dead(p, r)) {
      must++;
      if (must > r) return true;
    }
  }
  return false;
}

let nodes = 0;
let witness = null;
const t0 = Date.now();
function dfs(lastIdx) {
  const r = K - sz;
  if (r === 0) {
    for (let p = 0; p < N; p++) {
      if (!inS[p] && !covered(p)) return false;
    }
    witness = [];
    for (let p = 0; p < N; p++) if (inS[p]) witness.push(p);
    return true;
  }
  if (r <= 2 && mustJoinExceeds(r)) return false;
  nodes++;
  if ((nodes & 0xFFFFF) === 0) {
    process.stdout.write(JSON.stringify({ nodes, sz,
      seconds: (Date.now() - t0) / 1000 }) + '\n');
  }
  if (nodes > maxNodes) return false;
  for (let x = lastIdx + 1; x < N; x++) {
    if (!isAddable(x)) continue;
    addPt(x);
    if (dfs(x)) return true;
    remPt(x);
  }
  return false;
}

const A = 0, B = 1, C = 16;
addPt(A); addPt(B); addPt(C);
const ok = dfs(16);
if (ok) {
  const S = new Uint8Array(N);
  for (const p of witness) S[p] = 1;
  let bad = 0;
  for (let li = 0; li < NL; li++) {
    let c = 0;
    for (let u = 0; u < Q; u++) if (S[linePts[li * Q + u]]) c++;
    if (c >= 3) bad++;
  }
  const cov = new Uint8Array(N);
  for (let li = 0; li < NL; li++) {
    let c = 0;
    for (let u = 0; u < Q; u++) if (S[linePts[li * Q + u]]) c++;
    if (c >= 2) for (let u = 0; u < Q; u++) cov[linePts[li * Q + u]] = 1;
  }
  for (const p of witness) cov[p] = 1;
  let unc = 0;
  for (let x = 0; x < N; x++) if (!cov[x]) unc++;
  console.log(JSON.stringify({ result: 'FOUND', K, witness,
    cap_violations: bad, uncovered: unc, nodes,
    seconds: (Date.now() - t0) / 1000 }));
  process.exit(0);
} else {
  console.log(JSON.stringify({ result: witness ? 'FOUND' : 'EXHAUSTED',
    K, nodes, seconds: (Date.now() - t0) / 1000,
    truncated: nodes > maxNodes }));
  process.exit(witness ? 0 : 2);
}
