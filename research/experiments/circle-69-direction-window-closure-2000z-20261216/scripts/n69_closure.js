#!/usr/bin/env node
'use strict';
// n=69 direction-window closure — full case runner (Node, exact integer sums in Float64)
// Cases: k in {4,3,2} x t-subcases. All sums < 2^53 so Float64 is exact.
// Usage: node n69_closure.js <casefilter>   e.g. "k4" runs k=4 cases, "all" runs everything.

const args = process.argv.slice(2);
const filter = args[0] || 'all';
const BOARD = args[1] === 'n70' ? 70 : 69;   // validation mode against published K2541 counts
const M = BOARD === 70 ? 70 : 69;
const DOML2 = BOARD === 70 ? 50 : 80;
const SBOARD = BOARD - 1; // s = n-1

// ---------- primitives ----------
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function buildPrimitives() {
  const prim = [];
  for (let a = -9; a <= 9; a++) {
    for (let b = -9; b <= 9; b++) {
      if (a === 0 && b === 0) continue;
      if (gcd(Math.abs(a), Math.abs(b)) === 1) prim.push([a, b, a * a + b * b]);
    }
  }
  prim.sort((p, q) => p[2] - q[2] || p[0] - q[0] || p[1] - q[1]);
  return prim;
}
const PRIM = buildPrimitives();
const E12 = 1e12;
// exact isqrt for v2 * 10^24 (v2*1e24 may exceed 2^53, so correct via BigInt):
function isqrt24(v2) {
  // floor(sqrt(v2 * 10^24)) computed exactly: v2*10^24 may exceed 2^53, so do it in two parts.
  // sqrt(v2)*1e12: split 1e12 = 1e6*1e6. r = floor(sqrt(v2)*1e6) then floor(sqrt(v2*1e12)*1e6)?
  // Simpler: r0 = round(sqrt(v2)*1e12); correct downward.
  let r = Math.round(Math.sqrt(v2) * E12);
  // correct: while r*r > v2*1e24 decrement; while (r+1)^2 <= v2*1e24 increment.
  // v2*1e24 as float loses precision beyond 2^53 — but v2 <= 80, and 80*1e24 = 8e25.
  // Instead compare r^2 <= v2 * 10^24 exactly via BigInt once at build time is fine (small count).
  const target = BigInt(v2) * 10n ** 24n;
  let rb = BigInt(r);
  while (rb * rb > target) rb--;
  while ((rb + 1n) * (rb + 1n) <= target) rb++;
  return Number(rb);
}
const FLO = PRIM.map(v => isqrt24(v[2]));
const PLO = [0];
{ let s = 0; for (let i = 0; i < PRIM.length; i++) { s += FLO[i]; PLO.push(s); } }

// domain
const CUT = PRIM.findIndex(v => v[2] > DOML2);
const DOM = PRIM.slice(0, CUT);
const DFLO = DOM.map(v => isqrt24(v[2]));
const N_EL = DOM.length; // 152


// budgets: bound_k = floor((4*68*408 - 239k)/408 * 1e12)  (exact integer division)
function boundK(k) {
  const num = 4 * SBOARD * 408 - 239 * k;
  // floor(num/408 * 1e12) = floor(num * 1e12 / 408); num*1e12 up to ~2.8e17 > 2^53 -> use exact math
  const numB = BigInt(num) * 10n ** 12n;
  return Number(numB / 408n);
}

// suffix-min sums: sufmin[i][c] = min sum of c elements from DOM[i..]
const sufmin = [];
{
  for (let i = 0; i <= N_EL; i++) sufmin.push(new Float64Array(M + 2));
  // sufmin[N_EL][0] = 0, sufmin[N_EL][c>0] = INF
  for (let c = 1; c <= M; c++) sufmin[N_EL][c] = Infinity;
  for (let i = N_EL - 1; i >= 0; i--) {
    sufmin[i][0] = 0;
    for (let c = 1; c <= M; c++) {
      const a = sufmin[i + 1][c - 1] === Infinity ? Infinity : sufmin[i + 1][c - 1] + DFLO[i];
      const b = sufmin[i + 1][c];
      sufmin[i][c] = Math.min(a, b);
    }
  }
}

// ---------- cyclicity (det4, integer) ----------
function det4(rows) {
  // rows: [[x,y,x2y2,1],...] integers; exact via integer arithmetic (values small)
  const m = rows.map(r => r.slice());
  let det = 1n;
  const big = m.map(r => r.map(x => BigInt(x)));
  for (let col = 0; col < 4; col++) {
    let piv = -1;
    for (let r = col; r < 4; r++) if (big[r][col] !== 0n) { piv = r; break; }
    if (piv === -1) return 0;
    if (piv !== col) { [big[col], big[piv]] = [big[piv], big[col]]; det = -det; }
    det *= big[col][col];
    const inv = big[col][col];
    for (let r = col + 1; r < 4; r++) {
      if (big[r][col] !== 0n) {
        const f = big[r][col];
        for (let cc = col; cc < 4; cc++) big[r][cc] = big[r][cc] * inv - big[col][cc] * f;
      }
    }
  }
  return Number(det);
}
function cyclic(vertices) {
  const n = vertices.length;
  const v0 = vertices[0];
  let j1 = -1;
  for (let j = 1; j < n; j++) if (vertices[j][0] !== v0[0] || vertices[j][1] !== v0[1]) { j1 = j; break; }
  if (j1 === -1) return false;
  let j2 = -1;
  for (let j = j1 + 1; j < n; j++) {
    const cr = (vertices[j1][0] - v0[0]) * (vertices[j][1] - v0[1]) - (vertices[j1][1] - v0[1]) * (vertices[j][0] - v0[0]);
    if (cr !== 0) { j2 = j; break; }
  }
  if (j2 === -1) return false;
  const row = p => [p[0] - v0[0], p[1] - v0[1], (p[0] - v0[0]) ** 2 + (p[1] - v0[1]) ** 2, 1];
  const r0 = row(v0), r1 = row(vertices[j1]), r2 = row(vertices[j2]);
  for (let j = 0; j < n; j++) {
    if (j === 0 || j === j1 || j === j2) continue;
    if (det4([r0, r1, r2, row(vertices[j])]) !== 0) return false;
  }
  return true;
}
function angleHalf(v) { return (v[1] > 0 || (v[1] === 0 && v[0] > 0)) ? 0 : 1; }
function polygonFrom(chords) {
  // chords: array of [dx,dy] (actual chord vectors t*w), distinct directed directions
  const sc = chords.slice().sort((p, q) => {
    const hp = angleHalf(p), hq = angleHalf(q);
    if (hp !== hq) return hp - hq;
    const cr = p[0] * q[1] - p[1] * q[0];
    return cr > 0 ? -1 : (cr < 0 ? 1 : 0);
  });
  const verts = [[0, 0]];
  let x = 0, y = 0;
  for (const [a, b] of sc) { x += a; y += b; verts.push([x, y]); }
  if (x !== 0 || y !== 0) throw new Error('polygon not closed');
  verts.pop();
  return verts;
}

// ---------- enumeration ----------
// Case: k, pinned extra vectors EXTRAS = [[c, idx], ...] (c = t-1 >= 1, idx in domain)
// W contains pinned dirs; free part: M - EXTRAS.length elements from DOM \ pinned
// closure: sum(W) + sum(c_j * w_j) = 0
// floor condition: sumFlo(W) <= bound_k - sum flo(c_j^2 * l2_j)
function runCase(k, extras) {
  const bound = boundK(k);
  let extraFlo = 0n;
  let exX = 0, exY = 0;
  const pinned = new Set(extras.map(e => e[1]));
  for (const [c, idx] of extras) {
    // chord in direction w_j is (c+1)*w_j; its flo contribution enters via W containing w_j
    // floor condition: sumFlo(W) + sum flo(c^2*l2) <= bound, W = pinned + free
    // -> sumFlo(free) <= bound - sum[ flo(l2_j) + flo(c^2*l2_j) ]
    extraFlo += BigInt(isqrt24(DOM[idx][2])) + BigInt(isqrt24(c * c * DOM[idx][2]));
    // closure: sum of chords = sum_j (c+1) w_j + sum_free w = 0
    exX += (c + 1) * DOM[idx][0];
    exY += (c + 1) * DOM[idx][1];
  }
  const effBound = bound - Number(extraFlo);
  const freeIdx = [];
  for (let i = 0; i < N_EL; i++) if (!pinned.has(i)) freeIdx.push(i);
  const nFree = freeIdx.length;
  const need = M - extras.length;
  // suffix-min over freeIdx
  const fflo = freeIdx.map(i => DFLO[i]);
  const fsuf = [];
  for (let i = 0; i <= nFree; i++) fsuf.push(new Float64Array(need + 2));
  for (let c = 1; c <= need; c++) fsuf[nFree][c] = Infinity;
  for (let i = nFree - 1; i >= 0; i--) {
    fsuf[i][0] = 0;
    for (let c = 1; c <= need; c++) {
      const a = fsuf[i + 1][c - 1] === Infinity ? Infinity : fsuf[i + 1][c - 1] + fflo[i];
      fsuf[i][c] = Math.min(a, fsuf[i + 1][c]);
    }
  }
  let enumerated = 0, closed = 0, cyclicCount = 0;
  const closedSets = [];
  const chosen = [];
  const t0 = Date.now();
  function dfs(i, cnt, s, sx, sy) {
    if (cnt === need) {
      enumerated++;
      if (sx === 0 && sy === 0) {
        closed++;
        // build chord multiset: pinned (c+1)*w + free w
        const chords = [];
        for (const [c, idx] of extras) chords.push([(c + 1) * DOM[idx][0], (c + 1) * DOM[idx][1]]);
        for (const fi of chosen) chords.push([DOM[fi][0], DOM[fi][1]]);
        const verts = polygonFrom(chords);
        if (cyclic(verts)) {
          cyclicCount++;
          closedSets.push(chords.slice().sort((p, q) => p[0] - q[0] || p[1] - q[1]));
        } else {
          closedSets.push(null); // closed but non-cyclic (recorded for count only)
        }
      }
      return;
    }
    if (i >= nFree) return;
    const rem = need - cnt;
    if (s + fsuf[i][rem] > effBound) return; // even min completion exceeds -> prune (sound)
    // include freeIdx[i]
    const fi = freeIdx[i];
    const ns = s + fflo[i];
    if (ns + fsuf[i + 1][rem - 1] <= effBound) {
      chosen.push(fi);
      dfs(i + 1, cnt + 1, ns, sx + DOM[fi][0], sy + DOM[fi][1]);
      chosen.pop();
    }
    dfs(i + 1, cnt, s, sx, sy);
  }
  dfs(0, 0, 0, exX, exY);
  return { k, extras: extras.map(e => [e[0], DOM[e[1]][0], DOM[e[1]][1]]), bound, effBound, enumerated, closed, cyclic: cyclicCount, ms: Date.now() - t0, closedSets };
}

// ---------- t-subcase structures (from constants analysis) ----------
// k=4: [], [[1, unit]], [[1, diag2]]
// k=3: + [[1,unit],[1,unit]], [[2,unit]], [[1, l2=5]], [[1,unit],[1,diag2]]
// k=2: + [[1,diag2],[1,diag2]], [[2,diag2]], [[1,unit]*3], [[1,unit],[2,unit]], [[3,unit]]
function vecsByLen2(l2) {
  const out = [];
  for (let i = 0; i < N_EL; i++) if (DOM[i][2] === l2) out.push(i);
  return out;
}
const UNITS = vecsByLen2(1);   // 4
const DIAG2 = vecsByLen2(2);   // 4
const V5 = vecsByLen2(5);      // 8

const cases = [];
function addCases(k, structures) {
  // structures: list of {items: [[c, len2], ...]}
  for (const st of structures) {
    if (st.items.length === 0) { cases.push({ k, extras: [] }); continue; }
    // choose concrete vectors: distinct, matching len2 per item
    // identical items (same c and len2) must be combinations, not permutations
    const pools = st.items.map(it => vecsByLen2(it[1]));
      const used = new Set();
    const rec = (d, cur, prevVi) => {
      if (d === st.items.length) { cases.push({ k, extras: cur.map((idx, j) => [st.items[j][0], idx]) }); return; }
      const sameAsPrev = d > 0 && st.items[d][0] === st.items[d - 1][0] && st.items[d][1] === st.items[d - 1][1];
      const start = sameAsPrev ? prevVi + 1 : 0;
      for (let vi = start; vi < pools[d].length; vi++) {
        const idx = pools[d][vi];
        if (used.has(idx)) continue;
        used.add(idx);
        cur.push(idx);
        rec(d + 1, cur, vi);
        cur.pop();
        used.delete(idx);
      }
    };
    rec(0, [], -1);
  }
}

const K4_STRUCT = [{ items: [] }, { items: [[1, 1]] }, { items: [[1, 2]] }];
const K3_STRUCT = [{ items: [] }, { items: [[1, 1]] }, { items: [[1, 2]] }, { items: [[1, 1], [1, 1]] }, { items: [[2, 1]] }, { items: [[1, 5]] }, { items: [[1, 1], [1, 2]] }];
const K2_STRUCT = [{ items: [] }, { items: [[1, 1]] }, { items: [[1, 2]] }, { items: [[1, 1], [1, 1]] }, { items: [[2, 1]] }, { items: [[1, 5]] }, { items: [[1, 1], [1, 2]] }, { items: [[1, 2], [1, 2]] }, { items: [[2, 2]] }, { items: [[1, 1], [1, 1], [1, 1]] }, { items: [[1, 1], [2, 1]] }, { items: [[3, 1]] }];

let K4S = K4_STRUCT, K3S = K3_STRUCT, K2S = K2_STRUCT;
if (BOARD === 70) {
  // published K2541 t-structures: k=4,3 all-t=1; k=2 all-t=1 + one t=2 unit
  K4S = [{ items: [] }];
  K3S = [{ items: [] }];
  K2S = [{ items: [] }, { items: [[1, 1]] }];
}
if (filter === 'k4') addCases(4, K4S);
else if (filter === 'k3') addCases(3, K3S);
else if (filter === 'k2') addCases(2, K2S);
else { addCases(4, K4S); addCases(3, K3S); addCases(2, K2S); }

console.log(`# n=69 closure runner: ${cases.length} cases (filter=${filter})`);
console.log(`# domain=${N_EL} M=${M} P_lo12(M)=${PLO[M]} bound2=${boundK(2)} bound3=${boundK(3)} bound4=${boundK(4)}`);

const results = [];
for (const c of cases) {
  const r = runCase(c.k, c.extras);
  results.push(r);
  const ex = r.extras.map(e => `${e[0]}+1)*(${e[1]},${e[2]})`).join(',');
  console.log(`k=${r.k} extras=[${ex}] effBound=${r.effBound} enum=${r.enumerated} closed=${r.closed} cyclic=${r.cyclic} (${r.ms}ms)`);
}
// summary
let totE = 0, totC = 0, totCyc = 0;
for (const r of results) { totE += r.enumerated; totC += r.closed; totCyc += r.cyclic; }
console.log(`# TOTAL enumerated=${totE} closed=${totC} cyclic=${totCyc}`);
const fs = require('fs');
const path = require('path');
const outPath = path.join(__dirname, '..', 'output', `node-forward-${filter}.json`);
fs.writeFileSync(outPath, JSON.stringify(results.map(r => ({ k: r.k, extras: r.extras, effBound: r.effBound, enumerated: r.enumerated, closed: r.closed, cyclic: r.cyclic })), null, 1));
console.log(`# wrote ${outPath}`);
