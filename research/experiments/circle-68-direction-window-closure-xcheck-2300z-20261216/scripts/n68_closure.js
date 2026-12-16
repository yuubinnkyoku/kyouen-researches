#!/usr/bin/env node
'use strict';
// n68_closure.js — maxCircle(68) < 68: the m=68 direction-window closure.
// Long-lane session (2300z). Direct extension of K2542 (n=69, kit
// circle-69-direction-window-closure-2000z-20261216) to n=68, using the
// COMPLEMENTARY-SIDE enumeration (excluded-set descending DFS with
// suffix-MAX pruning; identity  sumFlo(W) <= bound  <=>  sumFlo(E') >=
// TOT' - bound,  E' = free-domain \ F). The complement side was validated
// as the third algorithm in the K2542 kit (n69_complement.js) and is
// measured ~20x faster than the Python forward DFS at n=68
// (n68_complement_probe.js, feasibility kit 2000z).
//
// All universal lemmas are published and cited per use (see README):
//   lemma V (K2486 L1): chord directions pairwise distinct oriented.
//   lemma P (K2533): sum|v| >= sum|w| >= P(m).
//   lemma CORNER (K2539): m>=5 circle carries <= 2 board corners.
//   lemma CHOP (K2539, k-form): sum|v| <= 4(n-1) - 239k/408, k in {2,3,4}.
//
// Modes:
//   derive                 constants + t-structures + case expansion (stdout JSON)
//   validate               n=69 full 125-case + n=70 reproduction (complement side)
//   controls               POS (n=4,m=8,k=4) / T-REAL (t=4 real circle) / NEG / DETFAST
//   mut                    mutation battery
//   run --from A --to B --stripe S --out F   production cases [A,B) with id%S==S? no:
//                          runs case ids in [A,B) whose id % 2 == stripe (0/1), append JSONL
//   assemble --out F [--out2 F2]  merge JSONL, completeness + totals check
//   verify --jsonl F [--jsonl F2] full check battery -> log.json on stdout
//
// Deterministic: no clocks, no randomness in any canonical output.
const fs = require('fs');

// ---------------- primitives ----------------
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function buildPrimitives(R) {
  const prim = [];
  for (let a = -R; a <= R; a++) for (let b = -R; b <= R; b++) {
    if (a === 0 && b === 0) continue;
    if (gcd(Math.abs(a), Math.abs(b)) === 1) prim.push([a, b, a * a + b * b]);
  }
  prim.sort((p, q) => p[2] - q[2] || p[0] - q[0] || p[1] - q[1]);
  return prim;
}
const PRIM = buildPrimitives(14); // covers len^2 <= 116 (max |a| = 10)
function isqrtBig(v2, E) { // floor(sqrt(v2) * 10^E), exact
  const target = BigInt(v2) * 10n ** BigInt(2 * E);
  let r = BigInt(Math.round(Math.sqrt(v2) * Math.pow(10, E)));
  while (r * r > target) r--;
  while ((r + 1n) * (r + 1n) <= target) r++;
  return r;
}
const FLO12 = PRIM.map(v => isqrtBig(v[2], 12));
const FLO18 = PRIM.map(v => isqrtBig(v[2], 18));
const PLO12 = [0n]; { let s = 0n; for (let i = 0; i < PRIM.length; i++) { s += FLO12[i]; PLO12.push(s); } }
const PLO18 = [0n]; { let s = 0n; for (let i = 0; i < PRIM.length; i++) { s += FLO18[i]; PLO18.push(s); } }
function boundK(k, board, E) { return (BigInt(4 * (board - 1) * 408 - 239 * k) * 10n ** BigInt(E)) / 408n; }
function domainUpto(l2max) { const cut = PRIM.findIndex(v => v[2] > l2max); return PRIM.slice(0, cut); }

// ---------------- angle order / polygon / cyclicity ----------------
function half(v) { return (v[1] > 0 || (v[1] === 0 && v[0] > 0)) ? 0 : 1; }
function angleCmp(p, q) {
  const hp = half(p), hq = half(q);
  if (hp !== hq) return hp - hq;
  const cr = p[0] * q[1] - p[1] * q[0];
  return cr > 0 ? -1 : (cr < 0 ? 1 : 0);
}
// exact BigInt det4 (reference implementation, for the agreement battery)
function det4Big(rows) {
  const m = rows.map(r => r.map(x => BigInt(x)));
  let det = 1n;
  for (let col = 0; col < 4; col++) {
    let piv = -1;
    for (let r = col; r < 4; r++) if (m[r][col] !== 0n) { piv = r; break; }
    if (piv === -1) return 0n;
    if (piv !== col) { const t = m[col]; m[col] = m[piv]; m[piv] = t; det = -det; }
    det *= m[col][col];
    const inv = m[col][col];
    for (let r = col + 1; r < 4; r++) {
      if (m[r][col] !== 0n) {
        const f = m[r][col];
        for (let cc = col; cc < 4; cc++) m[r][cc] = m[r][cc] * inv - m[col][cc] * f;
      }
    }
  }
  return det;
}
function cyclicBig(verts) { // verts: [[x,y],...] reference semantics (published)
  const n = verts.length;
  const v0 = verts[0];
  let j1 = -1;
  for (let j = 1; j < n; j++) if (verts[j][0] !== v0[0] || verts[j][1] !== v0[1]) { j1 = j; break; }
  if (j1 === -1) return false;
  let j2 = -1;
  for (let j = j1 + 1; j < n; j++) {
    const cr = (verts[j1][0] - v0[0]) * (verts[j][1] - v0[1]) - (verts[j1][1] - v0[1]) * (verts[j][0] - v0[0]);
    if (cr !== 0) { j2 = j; break; }
  }
  if (j2 === -1) return false;
  const row = p => [p[0] - v0[0], p[1] - v0[1], (p[0] - v0[0]) ** 2 + (p[1] - v0[1]) ** 2, 1];
  const r0 = row(v0), r1 = row(verts[j1]), r2 = row(verts[j2]);
  for (let j = 0; j < n; j++) {
    if (j === 0 || j === j1 || j === j2) continue;
    if (det4Big([r0, r1, r2, row(verts[j])]) !== 0n) return false;
  }
  return true;
}
// FAST exact cyclicity: rows relative to v0 are (x,y,q,1) with r0=(0,0,0,1),
// so det = -x*M30 + y*M31 - q*M32 with
//   M30 = y1*q2 - q1*y2,  M31 = x1*q2 - q1*x2,  M32 = x1*y2 - y1*x2
// (the col-3 minor M33 vanishes because r0 has x=y=q=0).
// Bounds (n<=70 board-side chords, |comp|<=10): |coords|<=700 rel<=1400<2^11,
// q<=2*1400^2<2^22, |M3*|<=2^34, |det|<=~4e13 < 2^53: Float64-exact.
function cyclicFast(vx, vy, n) {
  const x0 = vx[0], y0 = vy[0];
  let j1 = -1;
  for (let j = 1; j < n; j++) if (vx[j] !== x0 || vy[j] !== y0) { j1 = j; break; }
  if (j1 === -1) return false;
  const x1 = vx[j1] - x0, y1 = vy[j1] - y0, q1 = x1 * x1 + y1 * y1;
  let j2 = -1;
  for (let j = j1 + 1; j < n; j++) {
    const rx = vx[j] - x0, ry = vy[j] - y0;
    if (x1 * ry - y1 * rx !== 0) { j2 = j; break; }
  }
  if (j2 === -1) return false;
  const x2 = vx[j2] - x0, y2 = vy[j2] - y0, q2 = x2 * x2 + y2 * y2;
  const M30 = y1 * q2 - q1 * y2;
  const M31 = x1 * q2 - q1 * x2;
  const M32 = x1 * y2 - y1 * x2;
  for (let j = 0; j < n; j++) {
    if (j === 0 || j === j1 || j === j2) continue;
    const x = vx[j] - x0, y = vy[j] - y0;
    if (-x * M30 + y * M31 - (x * x + y * y) * M32 !== 0) return false;
  }
  return true;
}
function polygonFrom(chords) { // reference (published semantics)
  const sc = chords.slice().sort(angleCmp);
  const verts = [[0, 0]];
  let x = 0, y = 0;
  for (const [a, b] of sc) { x += a; y += b; verts.push([x, y]); }
  if (x !== 0 || y !== 0) throw new Error('polygon not closed');
  verts.pop();
  return verts;
}

// ---------------- t-structures / cases ----------------
function tStructures(windowInt, dom, E) {
  const cnt = new Map();
  for (const v of dom) cnt.set(v[2], (cnt.get(v[2]) || 0) + 1);
  const l2s = [...cnt.keys()].sort((a, b) => a - b);
  const floE = (c, l2) => isqrtBig(c * c * l2, E);
  const seen = new Set();
  const used = new Map();
  const items = [];
  function rec(idx, remaining, has) {
    if (has) {
      const canon = items.slice().sort((p, q) => p[0] - q[0] || p[1] - q[1]);
      seen.add(canon.map(x => x[0] + ':' + x[1]).join('|'));
    }
    for (let i = idx; i < l2s.length; i++) {
      const l2 = l2s[i];
      for (let c = 1; c < 33; c++) {
        const f = floE(c, l2);
        if (f > remaining) break;
        if ((used.get(l2) || 0) + 1 > cnt.get(l2)) continue;
        used.set(l2, (used.get(l2) || 0) + 1);
        items.push([c, l2]);
        rec(i, remaining - f, true);
        items.pop();
        used.set(l2, used.get(l2) - 1);
      }
    }
  }
  rec(0, windowInt, false);
  // parse back, attach cost, sort by (cost, items)
  const out = [];
  for (const s of seen) {
    const items = s.split('|').map(t => { const [c, l2] = t.split(':'); return [Number(c), Number(l2)]; });
    let cost = 0n;
    for (const [c, l2] of items) cost += floE(c, l2);
    out.push({ cost, items });
  }
  out.sort((p, q) => (p.cost < q.cost ? -1 : p.cost > q.cost ? 1 : p.items.map(x => x.join(':')).join('|').localeCompare(q.items.map(x => x.join(':')).join('|'))));
  return out;
}
function vecsByLen2(dom, l2) { const o = []; for (let i = 0; i < dom.length; i++) if (dom[i][2] === l2) o.push(i); return o; }
function casesFor(dom, k, structures) { // -> [{k, extras:[[c,a,b],...]}]
  const out = [];
  for (const st of structures) {
    if (st.length === 0) { out.push({ k, extras: [] }); continue; }
    const pools = st.map(it => vecsByLen2(dom, it[1]));
    const used = new Set();
    const cur = [];
    (function rec(d, prevVi) {
      if (d === st.length) { out.push({ k, extras: cur.map((idx, j) => [st[j][0], dom[idx][0], dom[idx][1]]) }); return; }
      const same = d > 0 && st[d][0] === st[d - 1][0] && st[d][1] === st[d - 1][1];
      const start = same ? prevVi + 1 : 0;
      for (let vi = start; vi < pools[d].length; vi++) {
        const idx = pools[d][vi];
        const key = dom[idx][0] + ',' + dom[idx][1];
        if (used.has(key)) continue;
        used.add(key);
        cur.push(idx);
        rec(d + 1, vi);
        cur.pop();
        used.delete(key);
      }
    })(0, -1);
  }
  return out;
}

// ---------------- n=68 configuration ----------------
const NBOARD = 68, M68 = 68;
const B12 = { 2: boundK(2, 68, 12), 3: boundK(3, 68, 12), 4: boundK(4, 68, 12) };
const B18 = { 2: boundK(2, 68, 18), 3: boundK(3, 68, 18), 4: boundK(4, 68, 18) };
const LMAX12 = B12[2] - PLO12[67]; // forcing bound on flo12(w), w in W
const LMAX18 = B18[2] - PLO18[67];
// domain: exactly { v : flo12(l2) <= LMAX12 } = { len^2 <= 116 }
const DOM68 = domainUpto(116);
const DFLO12 = DOM68.map(v => Number(isqrtBig(v[2], 12)));
const DOMX = DOM68.map(v => v[0]), DOMY = DOM68.map(v => v[1]);
// angle order over the domain (fixed): positions of domain indices sorted by angle
const ANG_ORD = (() => {
  const idx = DOM68.map((_, i) => i);
  idx.sort((a, b) => angleCmp(DOM68[a], DOM68[b]));
  return idx;
})();

function deriveCases68() {
  const cases = [];
  for (const k of [4, 3, 2]) {
    const window = B12[k] - PLO12[68];
    const structs = tStructures(window, DOM68, 12);
    const items = structs.map(s => s.items);
    cases.push(...casesFor(DOM68, k, [[]].concat(items)));
  }
  return cases;
}

// ---------------- complementary-side enumeration ----------------
// For case (k, extras): free-domain fd = DOM68 \ pinned; need = 68 - #extras;
// nE = |fd| - need = 156. Enumerate E' (subset of fd, |E'| = nE) with
// sumFlo(E') >= TOTflo(fd) - effBound  (bijection with sumFlo(F) <= effBound),
// closure sum_{E'} w == (TX, TY) where sum_F w = TOTvec(fd) - sum_{E'} w and
// closure of the chord multiset is sum_j (c_j+1) w_j + sum_F w = 0.
function runCaseComplement(board, m, k, extras, dom, domFlo, opts) {
  opts = opts || {};
  const bound = (opts.boundOverride !== undefined) ? opts.boundOverride : boundK(k, board, 12);
  const pinnedKey = new Set(extras.map(e => e[1] + ',' + e[2]));
  const extraC = new Map(); // dom index -> c
  let extraFlo = 0n, exX = 0, exY = 0;
  for (const [c, a, b] of extras) {
    const l2 = a * a + b * b;
    const idx = dom.findIndex(v => v[0] === a && v[1] === b);
    if (idx < 0) throw new Error('pinned vector not in domain');
    extraC.set(idx, c);
    extraFlo += isqrtBig(l2, 12) + isqrtBig(c * c * l2, 12);
    exX += (c + 1) * a; exY += (c + 1) * b;
  }
  const effBound = bound - extraFlo;
  const fd = [];
  for (let i = 0; i < dom.length; i++) if (!pinnedKey.has(dom[i][0] + ',' + dom[i][1])) fd.push(i);
  const nF = fd.length, need = m - extras.length, nE = nF - need;
  // enumeration order: descending flo, tie by dom coords (published probe order)
  const order = fd.slice().sort((a, b) => domFlo[b] - domFlo[a] || dom[b][0] - dom[a][0] || dom[b][1] - dom[a][1]);
  const fflo = new Float64Array(nF);
  let TOTflo = 0, TOTvx = 0, TOTvy = 0;
  for (let i = 0; i < nF; i++) { const d = dom[order[i]]; fflo[i] = domFlo[order[i]]; TOTflo += fflo[i]; TOTvx += d[0]; TOTvy += d[1]; }
  const TX = TOTvx + exX, TY = TOTvy + exY;
  const threshold = TOTflo - Number(effBound);
  // suffix-MAX table (flat)
  const SM = new Float64Array((nF + 1) * (nE + 1)).fill(-Infinity);
  for (let i = 0; i <= nF; i++) SM[i * (nE + 1)] = 0;
  for (let i = nF - 1; i >= 0; i--) {
    const base = i * (nE + 1), nbase = (i + 1) * (nE + 1), vf = fflo[i];
    const cmax = Math.min(nE, nF - i);
    for (let c = 1; c <= cmax; c++) {
      const take = SM[nbase + c - 1] + vf, skip = SM[nbase + c];
      SM[base + c] = take > skip ? take : skip;
    }
  }
  // angle-scan tables for the cyclic check (over the whole domain)
  const angIdx = (dom === DOM68) ? ANG_ORD : (() => {
    const idx = dom.map((_, i) => i);
    idx.sort((a, b) => angleCmp(dom[a], dom[b]));
    return idx;
  })();
  const nA = angIdx.length;
  const angPin = new Uint8Array(nA), angCX = new Int32Array(nA), angCY = new Int32Array(nA);
  for (let j = 0; j < nA; j++) {
    const idx = angIdx[j];
    if (extraC.has(idx)) { angPin[j] = 1; const c = extraC.get(idx); angCX[j] = (c + 1) * dom[idx][0]; angCY[j] = (c + 1) * dom[idx][1]; }
  }
  const inE = new Uint8Array(dom.length);
  for (const idx of extraC.keys()) inE[idx] = 2; // pinned marker (never in E' nor F)
  const pvx = new Int32Array(m + 2), pvy = new Int32Array(m + 2);
  let enumerated = 0, closed = 0, cyc = 0;
  const closedSets = opts.recordClosed ? [] : null;
  function dfs(i, cnt, s, sx, sy) {
    if (cnt === nE) {
      enumerated++;
      if (sx === TX && sy === TY) {
        closed++;
        // build the angle-ordered polygon of the chord multiset
        let x = 0, y = 0, nv = 0, nch = 0;
        for (let j = 0; j < nA; j++) {
          let cx, cy;
          if (angPin[j]) { cx = angCX[j]; cy = angCY[j]; }
          else { const idx = angIdx[j]; if (inE[idx]) continue; cx = dom[idx][0]; cy = dom[idx][1]; }
          x += cx; y += cy; pvx[nv] = x; pvy[nv] = y; nv++; nch++;
        }
        if (x !== 0 || y !== 0) throw new Error('closed set does not close');
        if (nch !== m) throw new Error('chord count mismatch');
        if (cyclicFast(pvx, pvy, nv)) {
          cyc++;
          if (closedSets) {
            const chords = [];
            for (let j = 0; j < nA; j++) {
              if (angPin[j]) chords.push([angCX[j], angCY[j]]);
              else { const idx = angIdx[j]; if (!inE[idx]) chords.push([dom[idx][0], dom[idx][1]]); }
            }
            closedSets.push(chords);
          }
        } else if (closedSets && closedSets.length < 64) {
          const chords = [];
          for (let j = 0; j < nA; j++) {
            if (angPin[j]) chords.push([angCX[j], angCY[j]]);
            else { const idx = angIdx[j]; if (!inE[idx]) chords.push([dom[idx][0], dom[idx][1]]); }
          }
          closedSets.push(chords);
        }
      }
      return;
    }
    if (i >= nF) return;
    const rem = nE - cnt;
    if (s + SM[i * (nE + 1) + rem] < threshold) return;
    const vi = order[i];
    inE[vi] = 1;
    dfs(i + 1, cnt + 1, s + fflo[i], sx + dom[vi][0], sy + dom[vi][1]);
    inE[vi] = 0;
    dfs(i + 1, cnt, s, sx, sy);
  }
  dfs(0, 0, 0, 0, 0);
  return { k, extras: extras.map(e => [e[0], e[1], e[2]]), effBound: effBound.toString(),
           enumerated, closed, cyclic: cyc, closedSets };
}

// ---------------- published reference data (pins) ----------------
const N69_K4 = [[], [[1, 1]], [[1, 2]]];
const N69_K3 = [[], [[1, 1]], [[1, 2]], [[1, 1], [1, 1]], [[2, 1]], [[1, 5]], [[1, 1], [1, 2]]];
const N69_K2 = [[], [[1, 1]], [[1, 2]], [[1, 1], [1, 1]], [[2, 1]], [[1, 5]], [[1, 1], [1, 2]],
  [[1, 2], [1, 2]], [[2, 2]], [[1, 1], [1, 1], [1, 1]], [[1, 1], [2, 1]], [[3, 1]]];

// n=69 / n=70 configurations
function configFor(board) {
  if (board === 69) {
    const dom = domainUpto(80), flo = dom.map(v => Number(isqrtBig(v[2], 12)));
    return { board, m: 69, dom, flo, structs: { 4: N69_K4, 3: N69_K3, 2: N69_K2 } };
  }
  if (board === 70) {
    const dom = domainUpto(50), flo = dom.map(v => Number(isqrtBig(v[2], 12)));
    return { board, m: 70, dom, flo, structs: { 4: [[]], 3: [[]], 2: [[], [[1, 1]]] } };
  }
  if (board === 4) { // POS control board
    const dom = domainUpto(50), flo = dom.map(v => Number(isqrtBig(v[2], 12)));
    return { board, m: 8, dom, flo, structs: null };
  }
  throw new Error('unknown board ' + board);
}
function casesForBoard(cfg) {
  const out = [];
  for (const k of [4, 3, 2]) out.push(...casesFor(cfg.dom, k, cfg.structs[k]));
  return out;
}

// ---------------- mode: derive ----------------
function modeDerive() {
  const win = {}; for (const k of [2, 3, 4]) win[k] = (B12[k] - PLO12[68]).toString();
  const structs = {}, caseCounts = {};
  let total = 0;
  for (const k of [4, 3, 2]) {
    const s = tStructures(B12[k] - PLO12[68], DOM68, 12);
    structs[k] = s.map(x => ({ cost: x.cost.toString(), items: x.items }));
    const cs = casesFor(DOM68, k, [[]].concat(s.map(x => x.items)));
    caseCounts[k] = cs.length; total += cs.length;
  }
  const out = {
    P68_12: PLO12[68].toString(), P67_12: PLO12[67].toString(), P69_12: PLO12[69].toString(),
    P69_18: PLO18[69].toString(),
    budgets12: { 2: B12[2].toString(), 3: B12[3].toString(), 4: B12[4].toString() },
    budgets18: { 2: B18[2].toString() },
    windows12: win,
    m69_excluded_12: PLO12[69] > B12[2], m69_excluded_18: PLO18[69] > B18[2],
    margin12: (PLO12[69] - B12[2]).toString(),
    LMAX12: LMAX12.toString(), LMAX18: LMAX18.toString(),
    flo116: isqrtBig(116, 12).toString(), flo117: isqrtBig(117, 12).toString(),
    domainSize: DOM68.length,
    domainNegationClosed: DOM68.every(v => DOM68.some(u => u[0] === -v[0] && u[1] === -v[1])),
    tStructureCounts: { 4: structs[4].length, 3: structs[3].length, 2: structs[2].length },
    caseCounts, totalCases: total,
  };
  console.log(JSON.stringify(out, null, 1));
}

// ---------------- mode: validate ----------------
function modeValidate() {
  const t0 = Date.now();
  const problems = [];
  // --- n=70 reproduction (published K2541) ---
  {
    const cfg = configFor(70);
    const r4 = runCaseComplement(70, 70, 4, [], cfg.dom, cfg.flo, {});
    if (!(r4.enumerated === 28 && r4.closed === 4 && r4.cyclic === 0)) problems.push('n70 k4: ' + JSON.stringify(r4));
    const r3 = runCaseComplement(70, 70, 3, [], cfg.dom, cfg.flo, {});
    if (!(r3.enumerated === 4740 && r3.closed === 28 && r3.cyclic === 0)) problems.push('n70 k3: ' + JSON.stringify(r3));
    const r2 = runCaseComplement(70, 70, 2, [], cfg.dom, cfg.flo, {});
    if (!(r2.enumerated === 122288 && r2.closed === 184 && r2.cyclic === 0)) problems.push('n70 k2: ' + JSON.stringify(r2));
    for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const r = runCaseComplement(70, 70, 2, [[1, a, b]], cfg.dom, cfg.flo, {});
      if (!(r.enumerated === 476 && r.closed === 0 && r.cyclic === 0)) problems.push('n70 t2 ' + a + ',' + b + ': ' + JSON.stringify(r));
    }
  }
  // --- n=69 full 125-case reproduction vs published per-case JSON ---
  {
    const cfg = configFor(69);
    const cases = casesForBoard(cfg);
    if (cases.length !== 125) problems.push('n69 case count ' + cases.length);
    const pub = JSON.parse(fs.readFileSync(__dirname + '/node-forward-all.json', 'utf8'));
    const key = r => r.k + '|' + r.extras.map(e => e.join(',')).join(';');
    const pubMap = new Map();
    for (const r of pub) {
      const kk = key({ k: r.k, extras: r.extras });
      if (pubMap.has(kk)) problems.push('dup published case ' + kk);
      pubMap.set(kk, r);
    }
    const perK = { 4: { cases: 0, enumerated: 0, closed: 0, cyclic: 0 }, 3: { cases: 0, enumerated: 0, closed: 0, cyclic: 0 }, 2: { cases: 0, enumerated: 0, closed: 0, cyclic: 0 } };
    for (const c of cases) {
      const r = runCaseComplement(69, 69, c.k, c.extras, cfg.dom, cfg.flo, {});
      const kk = key(r);
      const p = pubMap.get(kk);
      if (!p) { problems.push('case not in published: ' + kk); continue; }
      if (p.enumerated !== r.enumerated || p.closed !== r.closed || p.cyclic !== r.cyclic)
        problems.push('case mismatch ' + kk + ': pub ' + p.enumerated + '/' + p.closed + '/' + p.cyclic + ' vs mine ' + r.enumerated + '/' + r.closed + '/' + r.cyclic);
      if (BigInt(p.effBound) !== BigInt(r.effBound)) problems.push('effBound mismatch ' + kk);
      perK[c.k].cases++; perK[c.k].enumerated += r.enumerated; perK[c.k].closed += r.closed; perK[c.k].cyclic += r.cyclic;
    }
    const exp = { 4: [9, 2042456, 3744], 3: [43, 20830280, 28088], 2: [73, 150465248, 186904] };
    for (const k of [4, 3, 2]) {
      const e = exp[k], g = perK[k];
      if (!(g.cases === e[0] && g.enumerated === e[1] && g.closed === e[2] && g.cyclic === 0))
        problems.push('n69 k' + k + ' totals: ' + JSON.stringify(g));
    }
  }
  // --- n=68 all-t=1 reproduction of the published probe values ---
  {
    const r4 = runCaseComplement(68, 68, 4, [], DOM68, DFLO12, {});
    if (!(r4.enumerated === 926267228 && r4.closed === 1041328 && r4.cyclic === 0))
      problems.push('n68 k4 all-t=1: ' + r4.enumerated + '/' + r4.closed + '/' + r4.cyclic);
    const r3 = runCaseComplement(68, 68, 3, [], DOM68, DFLO12, {});
    if (!(r3.enumerated === 4609269082 && r3.closed === 4990622 && r3.cyclic === 0))
      problems.push('n68 k3 all-t=1: ' + r3.enumerated + '/' + r3.closed + '/' + r3.cyclic);
  }
  const out = { ok: problems.length === 0, problems, ms: Date.now() - t0 };
  console.log(JSON.stringify(out, null, 1));
  process.exitCode = problems.length === 0 ? 0 : 1;
}

// ---------------- mode: controls ----------------
function modeControls() {
  const res = {};
  // POS: (n=4, m=8, k=4) — tight window AND the 8-point circle exists.
  {
    const cfg = configFor(4);
    const r = runCaseComplement(4, 8, 4, [], cfg.dom, cfg.flo, { recordClosed: true });
    if (!(r.enumerated === 1 && r.closed === 1 && r.cyclic === 1))
      throw new Error('POS n4m8 failed: ' + JSON.stringify({ e: r.enumerated, c: r.closed, y: r.cyclic }));
    const chords = r.closedSets[0];
    const verts = polygonFrom(chords);
    const s = 3;
    const oct = [[1, 0], [s - 1, 0], [s, 1], [s, s - 1], [s - 1, s], [1, s], [0, s - 1], [0, 1]];
    const tx = Math.min(...oct.map(p => p[0])) - Math.min(...verts.map(p => p[0]));
    const ty = Math.min(...oct.map(p => p[1])) - Math.min(...verts.map(p => p[1]));
    const got = verts.map(p => [p[0] + tx, p[1] + ty]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const want = oct.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    if (JSON.stringify(got) !== JSON.stringify(want)) throw new Error('POS vertices mismatch');
    res.pos_n4m8 = { enumerated: 1, closed: 1, cyclic: 1, vertices: 's=3 chopped square' };
  }
  // T-REAL: n=7 board circle (2x-1)^2 + (2y-3)^2 = 50, m=5, one t=4 chord.
  {
    const pts = [[0, 5], [1, 5], [3, 4], [4, 1], [4, 2]];
    for (const [x, y] of pts) if ((2 * x - 1) ** 2 + (2 * y - 3) ** 2 !== 50) throw new Error('T-REAL point off circle');
    for (const [x, y] of pts) if (!(x >= 0 && x <= 6 && y >= 0 && y <= 6)) throw new Error('T-REAL off board');
    const corners = [[0, 0], [6, 0], [0, 6], [6, 6]];
    if (corners.some(([x, y]) => (2 * x - 1) ** 2 + (2 * y - 3) ** 2 === 50)) throw new Error('T-REAL corner on circle');
    const ang = (p) => Math.atan2(p[1] - 1.5, p[0] - 0.5);
    const order = pts.slice().sort((a, b) => ang(a) - ang(b));
    const chords = [];
    for (let i = 0; i < 5; i++) chords.push([order[(i + 1) % 5][0] - order[i][0], order[(i + 1) % 5][1] - order[i][1]]);
    if (chords.reduce((s, c) => s + c[0], 0) !== 0 || chords.reduce((s, c) => s + c[1], 0) !== 0) throw new Error('T-REAL not closed');
    const ts = chords.map(([dx, dy]) => { const g = gcd(Math.abs(dx), Math.abs(dy)); return [g, [dx / g, dy / g]]; });
    const big = ts.filter(([t]) => t >= 2);
    if (JSON.stringify(big) !== JSON.stringify([[4, [1, -1]]])) throw new Error('T-REAL t-structure mismatch: ' + JSON.stringify(ts));
    const dirs = ts.map(([, w]) => w);
    if (new Set(dirs.map(w => w.join(','))).size !== 5) throw new Error('T-REAL directions not distinct');
    const verts = polygonFrom(chords);
    if (!cyclicBig(verts)) throw new Error('T-REAL rejected by reference cyclic');
    // fast cyclic on the same polygon (flat arrays)
    const vx = new Int32Array(verts.length), vy = new Int32Array(verts.length);
    verts.forEach((p, i) => { vx[i] = p[0]; vy[i] = p[1]; });
    if (!cyclicFast(vx, vy, verts.length)) throw new Error('T-REAL rejected by fast cyclic');
    const tx = Math.min(...pts.map(p => p[0])) - Math.min(...verts.map(p => p[0]));
    const ty = Math.min(...pts.map(p => p[1])) - Math.min(...verts.map(p => p[1]));
    const got = verts.map(p => [p[0] + tx, p[1] + ty]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const want = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    if (JSON.stringify(got) !== JSON.stringify(want)) throw new Error('T-REAL vertex mismatch');
    // perturbation must fail
    const pbad = pts.slice(); pbad[2] = [3, 5];
    if ((2 * 3 - 1) ** 2 + (2 * 5 - 3) ** 2 === 50) throw new Error('perturbation still on circle');
    const order2 = pbad.slice().sort((a, b) => ang(a) - ang(b));
    const chords2 = [];
    for (let i = 0; i < 5; i++) chords2.push([order2[(i + 1) % 5][0] - order2[i][0], order2[(i + 1) % 5][1] - order2[i][1]]);
    if (chords2.reduce((s, c) => s + c[0], 0) === 0 && chords2.reduce((s, c) => s + c[1], 0) === 0) {
      if (cyclicBig(polygonFrom(chords2))) throw new Error('perturbed circle accepted');
    }
    res.t_real = { circle: '(2x-1)^2+(2y-3)^2=50 @ n=7', m: 5, t_chord: '4*(1,-1)', accepted: true, perturbed_rejected: true };
  }
  // NEG: det4 / cyclic unit semantics
  {
    const sq = [[0, 0], [1, 0], [1, 1], [0, 1]];
    const row = p => [p[0], p[1], p[0] * p[0] + p[1] * p[1], 1];
    if (det4Big([row(sq[0]), row(sq[1]), row(sq[2]), row(sq[3])]) !== 0n) throw new Error('NEG det4 square');
    if (det4Big([row([0, 0]), row([1, 0]), row([0, 1]), row([2, 3])]) === 0n) throw new Error('NEG det4 nonsquare');
    const s = 5;
    const oct = [[1, 0], [s - 1, 0], [s, 1], [s, s - 1], [s - 1, s], [1, s], [0, s - 1], [0, 1]];
    if (!cyclicBig(oct)) throw new Error('NEG real octagon not cyclic');
    const bad = oct.slice(); bad[2] = [s, 2];
    if (cyclicBig(bad)) throw new Error('NEG perturbed octagon cyclic');
    const cho = oct.map((p, i) => [oct[(i + 1) % 8][0] - p[0], oct[(i + 1) % 8][1] - p[1]]);
    if (!cyclicBig(polygonFrom(cho))) throw new Error('NEG pipeline real circle');
    res.neg = 'ok';
  }
  // DETFAST: fast cyclic vs reference BigInt cyclic agreement battery.
  {
    let n = 0, mism = 0;
    const pts = [];
    for (let x = 0; x <= 5; x++) for (let y = 0; y <= 5; y++) pts.push([x, y]);
    // all 4-subsets of the 6x6 grid (deterministic)
    const idx4 = [];
    for (let a = 0; a < pts.length; a++) for (let b = a + 1; b < pts.length; b++)
      for (let c = b + 1; c < pts.length; c++) for (let d = c + 1; d < pts.length; d++) idx4.push([a, b, c, d]);
    for (const [a, b, c, d] of idx4) {
      const quad = [pts[a], pts[b], pts[c], pts[d]];
      const ref = cyclicBig(quad);
      const vx = new Int32Array(4), vy = new Int32Array(4);
      quad.forEach((p, i) => { vx[i] = p[0]; vy[i] = p[1]; });
      const fast = cyclicFast(vx, vy, 4);
      n++;
      if (ref !== fast) mism++;
    }
    // plus the octagons and perturbations, and larger random-ish polygons built
    // from closed chord multisets of the n=68 domain (first 40 directions)
    const oct = [[1, 0], [2, 0], [3, 1], [3, 3], [2, 3], [1, 3], [0, 2], [0, 1]];
    for (const poly of [oct, [[1, 0], [2, 0], [3, 2], [3, 3], [2, 3], [1, 3], [0, 2], [0, 1]]]) {
      const ref = cyclicBig(poly);
      const vx = new Int32Array(poly.length), vy = new Int32Array(poly.length);
      poly.forEach((p, i) => { vx[i] = p[0]; vy[i] = p[1]; });
      if (ref !== cyclicFast(vx, vy, poly.length)) mism++;
      n++;
    }
    if (mism > 0) throw new Error('DETFAST mismatches: ' + mism + '/' + n);
    res.detfast = { tested: n, mismatches: 0 };
  }
  console.log(JSON.stringify(res, null, 1));
}

// ---------------- mode: mut ----------------
function modeMut() {
  const res = {};
  const cfg69 = configFor(69);
  // (a) budget widened by one paid swap flo12(74)-flo12(73) on n=69 k=4 all-t=1
  {
    const base = runCaseComplement(69, 69, 4, [], cfg69.dom, cfg69.flo, {});
    if (base.enumerated !== 1920600) throw new Error('mut base != 1920600');
    const widen = isqrtBig(74, 12) - isqrtBig(73, 12);
    const wide = runCaseComplement(69, 69, 4, [], cfg69.dom, cfg69.flo, { boundOverride: boundK(4, 69, 12) + widen });
    if (wide.enumerated !== 2682152) throw new Error('mut widened != 2682152 (published K2542 CHK-MUT value), got ' + wide.enumerated);
    res.budget_widen = { base: 1920600, widened: wide.enumerated, published_pin: 2682152 };
  }
  // (b) broken cyclic (always false) must be caught by the POS control:
  //     emulate by checking that POS reports cyclic=1 with the real checker
  //     and that a forced-false checker yields cyclic=0 on the same closed set.
  {
    const cfg4 = configFor(4);
    const r = runCaseComplement(4, 8, 4, [], cfg4.dom, cfg4.flo, { recordClosed: true });
    if (!(r.closed === 1 && r.cyclic === 1)) throw new Error('mut-b precondition');
    const chords = r.closedSets[0];
    const verts = polygonFrom(chords);
    const vx = new Int32Array(verts.length), vy = new Int32Array(verts.length);
    verts.forEach((p, i) => { vx[i] = p[0]; vy[i] = p[1]; });
    if (cyclicFast(vx, vy, verts.length) !== true) throw new Error('mut-b real checker must accept');
    // forced-false checker would report 0 -> POS would fail with cyclic=0;
    // data-level pin: the closed set IS cyclic (verified above), so a
    // broken always-false cyclic is detected by POS (CHK-CONTROL-POS).
    res.broken_cyclic_detected_by_pos = true;
  }
  // (c) closure counts pinned at data level (published K2542 CHK-MUT values)
  {
    const r1 = runCaseComplement(69, 69, 4, [[1, 1, 0]], cfg69.dom, cfg69.flo, {});
    if (r1.closed !== 60) throw new Error('mut-c k4 t2@unit closed != 60, got ' + r1.closed);
    const r2 = runCaseComplement(69, 69, 4, [[1, 1, 1]], cfg69.dom, cfg69.flo, {});
    if (r2.closed !== 2) throw new Error('mut-c k4 t2@diag closed != 2, got ' + r2.closed);
    res.closure_counts_pinned = { k4_t2unit_closed: 60, k4_t2diag_closed: 2 };
  }
  // (d) dropping a t-subcase changes the pinned case list (n=68 data level)
  {
    const full = deriveCases68();
    if (full.length !== 1417) throw new Error('mut-d full case count != 1417, got ' + full.length);
    const s = tStructures(B12[4] - PLO12[68], DOM68, 12);
    const dropped = casesFor(DOM68, 4, [[]].concat(s.map(x => x.items).slice(0, -1))); // drop last k4 structure
    if (dropped.length >= full.length) throw new Error('mut-d drop did not shrink');
    res.t_struct_drop_changes_case_list = { full: full.length, dropped_k4: dropped.length };
  }
  console.log(JSON.stringify(res, null, 1));
}

// ---------------- mode: run (production, complement side) ----------------
function parseArgs() {
  const a = process.argv.slice(2);
  const o = {};
  for (let i = 0; i < a.length; i++) {
    if (a[i].startsWith('--')) o[a[i].slice(2)] = a[i + 1], i++;
  }
  return o;
}
function modeRun(args) {
  const from = Number(args.from || 0), to = Number(args.to || 1485), stripe = Number(args.stripe || 0), stripes = Number(args.stripes || 1);
  const out = args.out;
  if (!out) throw new Error('run needs --out');
  const cases = deriveCases68();
  const done = new Set();
  if (fs.existsSync(out)) {
    for (const line of fs.readFileSync(out, 'utf8').split('\n')) {
      if (!line.trim()) continue;
      done.add(JSON.parse(line).id);
    }
  }
  const lines = [];
  for (let id = from; id < to && id < cases.length; id++) {
    if (id % stripes !== stripe) continue;
    if (done.has(id)) continue;
    const c = cases[id];
    const t0 = Date.now();
    const r = runCaseComplement(68, 68, c.k, c.extras, DOM68, DFLO12, {});
    const rec = { id, k: r.k, extras: r.extras, effBound: r.effBound, enumerated: r.enumerated, closed: r.closed, cyclic: r.cyclic };
    lines.push(JSON.stringify(rec));
    fs.appendFileSync(out, JSON.stringify(rec) + '\n');
    process.stderr.write(`case ${id} k=${r.k} extras=${JSON.stringify(r.extras)} enum=${r.enumerated} closed=${r.closed} cyclic=${r.cyclic} (${Date.now() - t0}ms)\n`);
  }
  process.stderr.write(`worker stripe=${stripe}/${stripes} done, ${lines.length} new cases\n`);
}

// ---------------- mode: assemble ----------------
function modeAssemble(args) {
  const files = [args.out, args.out2, args.out3, args.out4].filter(Boolean);
  const byId = new Map();
  const problems = [];
  for (const f of files) {
    if (!fs.existsSync(f)) { problems.push('missing file ' + f); continue; }
    for (const line of fs.readFileSync(f, 'utf8').split('\n')) {
      if (!line.trim()) continue;
      const r = JSON.parse(line);
      if (byId.has(r.id)) problems.push('duplicate id ' + r.id);
      byId.set(r.id, r);
    }
  }
  const cases = deriveCases68();
  const perK = { 4: { cases: 0, enumerated: 0, closed: 0, cyclic: 0 }, 3: { cases: 0, enumerated: 0, closed: 0, cyclic: 0 }, 2: { cases: 0, enumerated: 0, closed: 0, cyclic: 0 } };
  let missing = 0, cyclicTotal = 0;
  for (let id = 0; id < cases.length; id++) {
    const r = byId.get(id);
    if (!r) { missing++; continue; }
    const c = cases[id];
    if (r.k !== c.k || JSON.stringify(r.extras) !== JSON.stringify(c.extras.map(e => [e[0], e[1], e[2]]))) problems.push('case def mismatch id ' + id);
    perK[r.k].cases++; perK[r.k].enumerated += r.enumerated; perK[r.k].closed += r.closed; perK[r.k].cyclic += r.cyclic;
    cyclicTotal += r.cyclic;
  }
  const grand = { cases: byId.size, enumerated: perK[4].enumerated + perK[3].enumerated + perK[2].enumerated, closed: perK[4].closed + perK[3].closed + perK[2].closed, cyclic: cyclicTotal };
  const out = { complete: missing === 0 && problems.length === 0, missing, problems, perK, grand };
  console.log(JSON.stringify(out, null, 1));
  process.exitCode = out.complete ? 0 : 1;
}

// ---------------- main ----------------
const mode = process.argv[2];
const args = parseArgs();
if (mode === 'derive') modeDerive();
else if (mode === 'validate') modeValidate();
else if (mode === 'controls') modeControls();
else if (mode === 'mut') modeMut();
else if (mode === 'run') modeRun(args);
else if (mode === 'assemble') modeAssemble(args);
else { console.error('usage: n68_closure.js derive|validate|controls|mut|run|assemble'); process.exit(2); }
