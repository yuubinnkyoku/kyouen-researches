'use strict';
// Complete search for K-stone maximal safe sets on the N x N standard q=4 board. v2
// Safety: every rich curve (>=4 grid points, circle or line) holds <= 3 stones.
// Maximality: every non-stone point lies on a rich curve holding exactly 3 stones.
// Pruning stack:
//   F-bound:  F(S) = sum over rich curves C with |C cap S| = 3 of (|C|-3).
//     (1) F_final >= NP - K  (union <= sum)
//     (2) F_final >= F_cur + U_now - r  (each future stone covers itself + <=dF new pts)
//     available future contribution bounded by:
//     r=1: max_s G[s];  r=2: maxG + max(G+H);  r>=3: maxG + max(G+H) + (r-2)*maxW
//     where G[s]=sum comp over curves thru s with cnt=2, H[s]: cnt=1, W[s]: all.
//   coverage propagation with liveness (thr = 3-r), D4 prefix-canonicity,
//   width constraint (relies on published s_{N-1}=N-1 exclusion when enabled).
const fs = require('fs');

const N = parseInt(process.argv[2] || '11');
const K = parseInt(process.argv[3] || '8');
const WIDTH_CONSTR = process.argv[4] !== 'noconstr';
const CATALOG = process.argv[5] || `/home/user/knowledge/kyouen-research/_s11-20261208/output/catalog_n${N}.json`;
const TIME_LIMIT_S = parseFloat(process.argv[6] || '3600');

const NP = N * N;
const NEED = NP - K;
const cat = JSON.parse(fs.readFileSync(CATALOG, 'utf8'));
const rich = cat.rich;
const NC = rich.length;
const comp = new Int32Array(NC);
const cpts = [];
for (let i = 0; i < NC; i++) {
  const p = rich[i].pts;
  cpts.push(Int32Array.from(p));
  comp[i] = rich[i].size - 3;
}
const curvesOf = Array.from({ length: NP }, () => []);
for (let i = 0; i < NC; i++) for (const p of cpts[i]) curvesOf[p].push(i);
const buckets = Array.from({ length: NP }, () => []);
for (let i = 0; i < NC; i++) buckets[rich[i].pts[rich[i].pts.length - 1]].push(i);
// W[s] = sum comp over all rich curves through s (state-independent)
const W = new Int32Array(NP);
for (let i = 0; i < NC; i++) for (const p of cpts[i]) W[p] += comp[i];
let maxW = 0; for (let i = 0; i < NP; i++) if (W[i] > maxW) maxW = W[i];
// D4 index maps
const d4 = [];
{
  const maps = [
    (x, y) => [x, y], (x, y) => [N - 1 - x, y], (x, y) => [x, N - 1 - y],
    (x, y) => [N - 1 - x, N - 1 - y], (x, y) => [y, x], (x, y) => [N - 1 - y, x],
    (x, y) => [y, N - 1 - x], (x, y) => [N - 1 - y, N - 1 - x],
  ];
  for (const f of maps) {
    const arr = new Int32Array(NP);
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
      const [nx, ny] = f(x, y);
      arr[x + y * N] = nx + ny * N;
    }
    d4.push(arr);
  }
}

// state
const cnt = new Int32Array(NC);
const h = Array.from({ length: NP }, () => new Int32Array(4));
const liveh = Array.from({ length: NP }, () => new Int32Array(4));
const forbidden = new Int32Array(NP);
const G = new Int32Array(NP); // sum comp over curves thru s with cnt=2
const H = new Int32Array(NP); // cnt=1
const chosen = new Int32Array(K);
const inS = new Uint8Array(NP);
for (let p = 0; p < NP; p++) { h[p][0] = curvesOf[p].length; liveh[p][0] = curvesOf[p].length; }
let Fcur = 0, Unow = NP; // uncovered non-stone count
let nodes = 0, leaves = 0, statF = 0, statSkip = 0, statForce = 0, statWidth = 0, statCanon = 0, statU = 0;
let witnesses = [];
const start = Date.now();
const DEADLINE = start + TIME_LIMIT_S * 1000;
const depthNodes = new Int32Array(K + 1);
let lastProg = start;

function bruteUnow() {
  let u = 0;
  for (let p = 0; p < NP; p++) if (!inS[p] && h[p][3] === 0) u++;
  return u;
}
function bruteFcur() {
  let f = 0;
  for (let c = 0; c < NC; c++) if (cnt[c] === 3) f += comp[c];
  return f;
}
function bruteG(p) {
  let g = 0;
  for (const c of curvesOf[p]) if (cnt[c] === 2) g += comp[c];
  return g;
}
function bruteH(p) {
  let hh = 0;
  for (const c of curvesOf[p]) if (cnt[c] === 1) hh += comp[c];
  return hh;
}
function checkAll(tag, skipF) {
  const bu = bruteUnow();
  if (bu !== Unow) { console.error(`MISMATCH Unow at ${tag}: inc=${Unow} brute=${bu}`); printState(); throw 'UNOW'; }
  const bf = skipF ? Fcur : bruteFcur();
  if (bf !== Fcur) { console.error(`MISMATCH Fcur at ${tag}: inc=${Fcur} brute=${bf}`); printState(); throw 'FCUR'; }
  for (let p = 0; p < NP; p++) {
    if (bruteG(p) !== G[p]) { console.error(`MISMATCH G[${p}] at ${tag}: inc=${G[p]} brute=${bruteG(p)}`); printState(); throw 'G'; }
    if (bruteH(p) !== H[p]) { console.error(`MISMATCH H[${p}] at ${tag}: inc=${H[p]} brute=${bruteH(p)}`); printState(); throw 'H'; }
    const sj = killPtr - 1;
    for (let k = 0; k < 4; k++) {
      let lk = 0;
      for (const c of curvesOf[p]) {
        if (cpts[c][cpts[c].length - 1] <= sj) continue;
        if (cnt[c] === k) lk++;
      }
      if (lk !== liveh[p][k]) { console.error(`MISMATCH liveh[${p}][${k}] at ${tag}: inc=${liveh[p][k]} brute=${lk}`); printState(); throw 'LIVEH'; }
    }
  }
  for (let p = 0; p < NP; p++) {
    let f3 = 0;
    for (const c of curvesOf[p]) if (cnt[c] === 3) f3++;
    if (f3 !== forbidden[p]) { console.error(`MISMATCH forbidden[${p}] at ${tag}`); printState(); throw 'FORB'; }
    for (let k = 0; k < 4; k++) {
      let hk = 0;
      for (const c of curvesOf[p]) if (cnt[c] === k) hk++;
      if (hk !== h[p][k]) { console.error(`MISMATCH h[${p}][${k}] at ${tag}`); printState(); throw 'H3'; }
    }
  }
}
function printState() {
  const st = [];
  for (let i = 0; i < K; i++) if (chosen[i] >= 0) st.push(chosen[i]);
  console.error('chosen so far:', st.join(','));
}

let killPtr = 0;
const killStack = [];
function killUpto(sj) {
  while (killPtr <= sj) {
    for (const c of buckets[killPtr]) {
      const cc = cnt[c];
      for (const p of cpts[c]) liveh[p][cc]--;
      killStack.push(c);
    }
    killPtr++;
  }
}
function reviveTo(mark, ptrMark) {
  while (killStack.length > mark) {
    const c = killStack.pop();
    const cc = cnt[c];
    for (const p of cpts[c]) liveh[p][cc]++;
  }
  killPtr = ptrMark;
}
function addStone(s) {
  inS[s] = 1;
  Unow--; // s itself no longer needs coverage
  for (const c of curvesOf[s]) {
    const cc = cnt[c];
    cnt[c] = cc + 1;
    const w = comp[c];
    for (const p of cpts[c]) {
      h[p][cc]--; h[p][cc + 1]++;
      liveh[p][cc]--; liveh[p][cc + 1]++; // c is live here: max(c) >= s > sj >= killPtr-1
      if (cc === 0) H[p] += w;
      else if (cc === 1) { H[p] -= w; G[p] += w; }
      else { G[p] -= w; if (cc + 1 === 3) forbidden[p]++; }
    }
    // coverage gain: curves reaching cnt=3 cover their non-stone points
    if (cc + 1 === 3) {
      for (const p of cpts[c]) if (!inS[p] && h[p][3] === 1) Unow--; // first time covered
    }
  }
}
function removeStone(s) {
  // Interleave coverage-undo with h-decrement per curve (mirrors addStone).
  // Checking all curves before decrementing misses the case of two cnt=3 curves
  // through s sharing a point p: both see h[p][3]=2, neither fires, p ends uncovered.
  for (const c of curvesOf[s]) {
    const cc = cnt[c];
    if (cc === 3) {
      // h still counts c; h[p][3]===1 means c is p's only cnt=3 curve -> p loses coverage
      for (const p of cpts[c]) if (!inS[p] && h[p][3] === 1) Unow++;
    }
    cnt[c] = cc - 1;
    const w = comp[c];
    for (const p of cpts[c]) {
      h[p][cc]--; h[p][cc - 1]++;
      liveh[p][cc]--; liveh[p][cc - 1]++; // c is live here: reviveTo already restored killPtr
      if (cc === 1) H[p] -= w;
      else if (cc === 2) { H[p] += w; G[p] -= w; }
      else { G[p] += w; if (cc === 3) forbidden[p]--; }
    }
  }
  inS[s] = 0;
  Unow++; // s itself needs coverage again (it lies on no cnt=3 curve after removal)
}
function canonicOK(j) {
  for (let g = 1; g < 8; g++) {
    const map = d4[g];
    const img = [];
    for (let i = 0; i < j; i++) img.push(map[chosen[i]]);
    img.sort((a, b) => a - b);
    for (let i = 0; i < j; i++) {
      if (img[i] < chosen[i]) return false;
      if (img[i] > chosen[i]) break;
    }
  }
  return true;
}
function dfs(j) {
  nodes++;
  checkAll("dfs" + j);
  depthNodes[j]++;
  const now = Date.now();
  if (now - lastProg > 30000) {
    lastProg = now;
    console.log(`PROG t=${((now - start) / 1000).toFixed(0)}s j=${j} nodes=${nodes} F=${statF} U=${statU} skip=${statSkip} force=${statForce} canon=${statCanon} leaves=${leaves} Unow=${Unow} Fcur=${Fcur}`);
  }
  if (now > DEADLINE) throw 'TIMEOUT';
  const r = K - j;
  const sj = j > 0 ? chosen[j - 1] : -1;
  // ---- F / U bounds ----
  // future contribution bound
  let maxG = 0, maxGH = 0;
  for (let s = sj + 1; s < NP; s++) {
    if (inS[s] || forbidden[s] > 0) continue;
    const g = G[s], gh = g + H[s];
    if (g > maxG) maxG = g;
    if (gh > maxGH) maxGH = gh;
  }
  let fut;
  if (r === 0) fut = 0; // no future stones; leaf maximality is checked via Unow below
  else if (r === 1) fut = maxG;
  else if (r === 2) fut = maxG + maxGH;
  else fut = maxG + maxGH + (r - 2) * maxW;
  // demand bound: F_final >= F_cur + U_now - r
  const need2 = Fcur + Unow - r;
  if (Fcur + fut < NEED || Fcur + fut < need2) { statF++; return; }
  // ---- coverage propagation ----
  const thr = 3 - r;
  if (thr >= 1) {
    let forced = 0;
    for (let p = 0; p < NP; p++) {
      if (inS[p]) continue;
      if (h[p][3] > 0) continue;
      const lh = liveh[p];
      let lm = -1;
      if (lh[3] > 0) lm = 3; else if (lh[2] > 0) lm = 2; else if (lh[1] > 0) lm = 1; else if (lh[0] > 0) lm = 0;
      if (lm >= thr) continue;
      if (p < sj) { statSkip++; return; }
      forced++;
      if (forced > r) { statForce++; return; }
    }
  }
  if (j === K) {
    leaves++;
    let xmin = N, xmax = -1, ymin = N, ymax = -1;
    for (let i = 0; i < K; i++) {
      const x = chosen[i] % N, y = (chosen[i] / N) | 0;
      if (x < xmin) xmin = x; if (x > xmax) xmax = x;
      if (y < ymin) ymin = y; if (y > ymax) ymax = y;
    }
    if (WIDTH_CONSTR && (xmax - xmin < N - 1) && (ymax - ymin < N - 1)) { statWidth++; return; }
    if (Unow !== 0) { statU++; return; }
    witnesses.push(Array.from(chosen));
    return;
  }
  for (let s = sj + 1; s < NP; s++) {
    if (forbidden[s] > 0) continue;
    chosen[j] = s;
    let dF = 0;
    for (const c of curvesOf[s]) if (cnt[c] === 2) dF += comp[c];
    const km = killStack.length, kp = killPtr;
    addStone(s);
    checkAll("afterAdd j=" + j + " s=" + s, true);
    killUpto(s);
    if (canonicOK(j + 1)) { Fcur += dF; dfs(j + 1); Fcur -= dF; }
    else statCanon++;
    reviveTo(km, kp);
    removeStone(s);
    checkAll("afterRemove j=" + j + " s=" + s);
  }
}

try {
  dfs(0);
  console.log(`N=${N} K=${K} DONE nodes=${nodes} leaves=${leaves} witnesses=${witnesses.length}`);
  console.log(`prunes: F=${statF} skip=${statSkip} force=${statForce} width=${statWidth} canon=${statCanon} U=${statU}`);
  console.log('depthNodes:', JSON.stringify(Array.from(depthNodes)));
  for (const w of witnesses) console.log('WITNESS ' + JSON.stringify(w));
} catch (e) {
  if (e !== 'TIMEOUT') throw e;
  console.log(`N=${N} K=${K} TIMEOUT nodes=${nodes} leaves=${leaves} witnesses=${witnesses.length}`);
  console.log(`prunes: F=${statF} skip=${statSkip} force=${statForce} width=${statWidth} canon=${statCanon} U=${statU}`);
  console.log('depthNodes:', JSON.stringify(Array.from(depthNodes)));
}
console.log('elapsed_s', ((Date.now() - start) / 1000).toFixed(1));
