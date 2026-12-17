#!/usr/bin/env node
'use strict';
// n66_closure.js — maxCircle(66) <= 66 campaign engine (0100z long-lane session,
// 2026-12-17). Direct extension of the published 0030z engine n67_closure.js
// (kit circle-67-m68-closure-0030z-20261217, git blob 3f041dc1) with the SAME
// published lemmas (V/P counting side, CORNER => k in {2,3,4}, CHOP
// k-dependent budget, cyclicity structure lemma) and the same machinery
// (XR2 search-free class-count enumeration, complement-side pruned DFS with
// sum-completion pruning, forcePrefix slicing).
//
// CAMPAIGN (m=67 on board 66 => maxCircle(66) <= 66):
//   windows k4/k3/k2 = BUD_k(66) - P(67) = 1.617657935287 / 2.203442249012 /
//   2.789226562738 (all >= flo12(1) = 1, so t-structures exist:
//   k4: 2, k3: 4, k2: 6). Domain len^2 <= 74 (152 vectors),
//   Lmax = BUD_2(66) - P(66) = 8.620178457583, clean boundary.
//   m >= 68 excluded by lemma P: P(68) - BUD_2(66) = 3.041725332107 > 0.
//   (Constants cross-checked against the independent 0030z precompute kit
//   circle-66-closure-precompute-0030z-20261217.)
//
// GROUNDWORK (m=66 on board 66, census only): windows
//   7.448609830132 / 8.034394143857 / 8.620178457583, domain len^2 <= 205
//   (416 vectors), Lmax = BUD_2(66) - P(65) = 14.451130352428 (0045z TABLE).
//
// All 0030z regression modes (validate / controls / mut / run68 / workload67 /
// whale) are kept verbatim as the verification battery. Deterministic: no
// clocks/randomness in canonical stdout (timings stderr only).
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
const PRIM = buildPrimitives(20); // covers len^2 <= 800 (max |a| = 20); prefix l^2<=205 identical to the published table (anchors assert)
function isqrtBig(v2, E) { // floor(sqrt(v2) * 10^E), exact
  const target = BigInt(v2) * 10n ** BigInt(2 * E);
  let r = BigInt(Math.round(Math.sqrt(v2) * Math.pow(10, E)));
  while (r * r > target) r--;
  while ((r + 1n) * (r + 1n) <= target) r++;
  return r;
}
const FLO12 = PRIM.map(v => isqrtBig(v[2], 12));
const PLO12 = [0n]; { let s = 0n; for (let i = 0; i < PRIM.length; i++) { s += FLO12[i]; PLO12.push(s); } }
// published P(m) anchors (K2533 counting side; 0030z/0045z kits) — guard the
// rmax=15 table extension: prefix sums must be unchanged.
{
  const EXP = { 65: 244377301020121n, 66: 250208252914966n, 67: 256039204809811n, 68: 261870156704656n, 69: 267701108599501n, 70: 273532060494346n };
  for (const k of Object.keys(EXP)) assert(PLO12[+k] === EXP[k], 'P(' + k + ') anchor');
}
const floN = PRIM.map(v => Number(isqrtBig(v[2], 12))); // kept for call-site symmetry; xr2Count derives flo from l2 directly
function boundK(k, board, E) { return (BigInt(4 * (board - 1) * 408 - 239 * k) * 10n ** BigInt(E)) / 408n; }
function domainUpto(l2max) { const cut = PRIM.findIndex(v => v[2] > l2max); return PRIM.slice(0, cut); }
function assert(cond, msg) { if (!cond) throw new Error('ASSERT: ' + msg); }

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
        used.set(l2, (used.get(l2) || 1) - 1);
      }
    }
  }
  rec(0, windowInt, false);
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

// ---------------- XR2: search-free class-count enumeration ----------------
// enumerated = sum over class-count vectors (n_1..n_L), sum n_i = need,
// sum n_i*f_i <= effBound, of prod_i C(mult_i, n_i). No subset is walked.
// flo per class is derived from l2 DIRECTLY (isqrtBig(l2,12)); indexing a
// PRIM-position table by filtered-domain position was a bug caught by the
// n=69 extras cases (fixed 0030z; see README).
function xr2Count(dom, floN_, need, effBound) {
  const l2s = [], mult = [], fl = [];
  {
    const m = new Map();
    for (let i = 0; i < dom.length; i++) {
      const l2 = dom[i][2];
      if (!m.has(l2)) { m.set(l2, { idx: l2s.length, n: 0 }); l2s.push(l2); mult.push(0); fl.push(Number(isqrtBig(l2, 12))); }
      mult[m.get(l2).idx]++;
    }
  }
  const L = l2s.length;
  const INF = Infinity;
  const suf = Array.from({ length: L + 1 }, () => new Float64Array(need + 1).fill(INF));
  for (let i = 0; i <= L; i++) suf[i][0] = 0;
  for (let i = L - 1; i >= 0; i--) {
    const fi = fl[i];
    for (let c = 1; c <= need; c++) {
      let best = suf[i + 1][c];
      const mx = Math.min(mult[i], c);
      for (let kk = 1; kk <= mx; kk++) {
        const v = kk * fi + suf[i + 1][c - kk];
        if (v < best) best = v;
      }
      suf[i][c] = best;
    }
  }
  const combCache = new Map();
  function comb(n, k) {
    if (k < 0 || k > n) return 0n;
    const key = n * 100 + k;
    let v = combCache.get(key);
    if (v !== undefined) return v;
    let num = 1n, den = 1n;
    for (let i = 0; i < k; i++) { num *= BigInt(n - i); den *= BigInt(i + 1); }
    v = num / den;
    combCache.set(key, v);
    return v;
  }
  let total = 0n;
  function rec(i, rem, s, prod) {
    if (rem === 0) { total += prod; return; }
    if (i >= L) return;
    if (s + suf[i][rem] > effBound) return;
    const fi = fl[i];
    const mx = Math.min(mult[i], rem);
    for (let n = 0; n <= mx; n++) {
      const ns = s + n * fi;
      if (ns + suf[i + 1][rem - n] > effBound) continue;
      rec(i + 1, rem - n, ns, prod * comb(mult[i], n));
    }
  }
  rec(0, need, 0, 1n);
  return total;
}

// ---------------- pruned complement-side enumeration ----------------
// For case (k, extras): free-domain fd = dom \ pinned; need = m - #extras;
// nE = |fd| - need. Enumerate E' (subset of fd, |E'| = nE) with
// sumFlo(E') >= TOTflo(fd) - effBound (bijection with sumFlo(F) <= effBound),
// closure sum_{E'} w == (TX, TY). NEW vs published: suffix min/max x/y tables
// prune (sx,sy) states that can no longer reach (TX,TY) (sum-completion
// pruning); forcePrefix pins the first few exclude/skip decisions for
// checkpoint slicing of long runs.
function runCasePruned(board, m, k, extras, dom, opts) {
  opts = opts || {};
  const bound = (opts.boundOverride !== undefined) ? opts.boundOverride : boundK(k, board, 12);
  const pinnedKey = new Set(extras.map(e => e[1] + ',' + e[2]));
  const extraC = new Map();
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
  assert(nE >= 0, 'nE >= 0');
  const domFlo = dom.map(v => Number(isqrtBig(v[2], 12)));
  const order = fd.slice().sort((a, b) => domFlo[b] - domFlo[a] || dom[b][0] - dom[a][0] || dom[b][1] - dom[a][1]);
  const fflo = new Float64Array(nF), fvx = new Int32Array(nF), fvy = new Int32Array(nF);
  let TOTflo = 0, TOTvx = 0, TOTvy = 0;
  for (let i = 0; i < nF; i++) { const d = dom[order[i]]; fflo[i] = domFlo[order[i]]; fvx[i] = d[0]; fvy[i] = d[1]; TOTflo += fflo[i]; TOTvx += d[0]; TOTvy += d[1]; }
  const TX = TOTvx + exX, TY = TOTvy + exY;
  const threshold = TOTflo - Number(effBound);
  // suffix-MAX flo table (published)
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
  // NEW suffix min/max x/y tables: mnX[i*(nE+1)+c] = min sum of x over c
  // picks from positions i.. (BIGX if impossible)
  const BIGX = 0x3fffffff;
  const mnX = new Int32Array((nF + 1) * (nE + 1)).fill(BIGX);
  const mxX = new Int32Array((nF + 1) * (nE + 1)).fill(-BIGX);
  const mnY = new Int32Array((nF + 1) * (nE + 1)).fill(BIGX);
  const mxY = new Int32Array((nF + 1) * (nE + 1)).fill(-BIGX);
  for (let i = 0; i <= nF; i++) { mnX[i * (nE + 1)] = 0; mxX[i * (nE + 1)] = 0; mnY[i * (nE + 1)] = 0; mxY[i * (nE + 1)] = 0; }
  for (let i = nF - 1; i >= 0; i--) {
    const base = i * (nE + 1), nbase = (i + 1) * (nE + 1);
    const vx = fvx[i], vy = fvy[i];
    const cmax = Math.min(nE, nF - i);
    for (let c = 1; c <= cmax; c++) {
      let a = mnX[nbase + c], b = mxX[nbase + c], cc = mnY[nbase + c], dd = mxY[nbase + c];
      const a2 = vx + mnX[nbase + c - 1], b2 = vx + mxX[nbase + c - 1];
      const c2 = vy + mnY[nbase + c - 1], d2 = vy + mxY[nbase + c - 1];
      if (a2 < a) a = a2; if (b2 > b) b = b2; if (c2 < cc) cc = c2; if (d2 > dd) dd = d2;
      mnX[base + c] = a; mxX[base + c] = b; mnY[base + c] = cc; mxY[base + c] = dd;
    }
  }
  // angle-scan tables for the cyclic check (whole domain)
  const angIdx = (() => {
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
  for (const idx of extraC.keys()) inE[idx] = 2;
  const pvx = new Int32Array(m + 2), pvy = new Int32Array(m + 2);
  let leaves = 0, closed = 0, cyc = 0, nodes = 0;
  const cycSets = opts.recordCyclic ? [] : null;
  const closedSample = opts.recordClosedSample ? [] : null;
  const useSumPrune = opts.noSumPrune ? 0 : 1;
  function dfs(i, cnt, s, sx, sy) {
    nodes++;
    if (cnt === nE) {
      leaves++;
      if (sx === TX && sy === TY) {
        closed++;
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
          if (cycSets) {
            const chords = [];
            for (let j = 0; j < nA; j++) {
              if (angPin[j]) chords.push([angCX[j], angCY[j]]);
              else { const idx = angIdx[j]; if (!inE[idx]) chords.push([dom[idx][0], dom[idx][1]]); }
            }
            cycSets.push(chords);
          }
        } else if (closedSample && closedSample.length < 8) {
          const chords = [];
          for (let j = 0; j < nA; j++) {
            if (angPin[j]) chords.push([angCX[j], angCY[j]]);
            else { const idx = angIdx[j]; if (!inE[idx]) chords.push([dom[idx][0], dom[idx][1]]); }
          }
          closedSample.push(chords);
        }
      }
      return;
    }
    if (i >= nF) return;
    const rem = nE - cnt;
    if (s + SM[i * (nE + 1) + rem] < threshold) return;
    if (useSumPrune) {
      const base = i * (nE + 1) + rem;
      const nx = sx + mnX[base], xx = sx + mxX[base];
      if (nx > TX || xx < TX) return;
      const ny = sy + mnY[base], xy = sy + mxY[base];
      if (ny > TY || xy < TY) return;
    }
    const vi = order[i];
    inE[vi] = 1;
    dfs(i + 1, cnt + 1, s + fflo[i], sx + fvx[i], sy + fvy[i]);
    inE[vi] = 0;
    dfs(i + 1, cnt, s, sx, sy);
  }
  const prefix = opts.forcePrefix || [];
  {
    let pi = 0, pc = 0, ps = 0, px = 0, py = 0;
    for (const d of prefix) {
      const vi = order[pi];
      if (d) { inE[vi] = 1; pc++; ps += fflo[pi]; px += fvx[pi]; py += fvy[pi]; }
      pi++;
    }
    dfs(pi, pc, ps, px, py);
  }
  return { k, extras: extras.map(e => [e[0], e[1], e[2]]), effBound: effBound.toString(),
           leaves, closed, cyclic: cyc, nodes, cycSets, closedSample };
}

// ---------------- board configurations ----------------
function domFor(board) {
  if (board === 70) return domainUpto(50);   // 96 elements (published K2541)
  if (board === 69) return domainUpto(80);   // 152 elements (published K2542)
  if (board === 68) return domainUpto(116);  // 224 elements (published K2545)
  throw new Error('domFor ' + board);
}
// n=67 campaign constants
const B67 = { 2: boundK(2, 67, 12), 3: boundK(3, 67, 12), 4: boundK(4, 67, 12) };
// PART A: m=68 on board 67. Lmax = BUD_2(67) - P(67) = 6.789226562738
//   -> domain len^2 <= 41 (88 elements).
const DOM68B = domainUpto(41);
// PART B: m=67 on board 67. Lmax = BUD_2(67) - P(66) = 12.620178457583
//   -> domain len^2 <= 157 (304 elements).
const DOM67B = domainUpto(157);
// ================= n=66 campaign (m=67 on board 66) =================
// BUD_k(66) = (4*65*408 - 239k)/408 (CHOP lemma, K2539 lineage)
const B66 = { 2: boundK(2, 66, 12), 3: boundK(3, 66, 12), 4: boundK(4, 66, 12) };
// domain forcing: any chord with flo > BUD_2(66) - P(66) forces
// sum flo(W) >= P(66) + flo > BUD_2(66); Lmax = 8.620178457583 -> len^2 <= 74
const DOM66A = domainUpto(74);
// m=66-on-66 grind groundwork: Lmax66B = BUD_2(66) - P(65) = 14.451130352428
// -> len^2 <= 205 (416 elements; 0045z TABLE mode)
const DOM66B = domainUpto(205);
function campaign66Cases() {
  // all direction-pinned assignments for m=67 on board 66
  const out = [];
  for (const k of [4, 3, 2]) {
    const w = B66[k] - PLO12[67];
    const st = tStructures(w, DOM66A, 12);
    const cases = casesFor(DOM66A, k, [[]].concat(st.map(s => s.items)));
    for (const c of cases) out.push({ k, extras: c.extras });
  }
  return out;
}

function structsFor(board) {
  // published t-structure pins (n68_closure.js configFor lineage)
  if (board === 69) return { 4: [[], [[1, 1]], [[1, 2]]], 3: [[], [[1, 1]], [[1, 2]], [[1, 1], [1, 1]], [[2, 1]], [[1, 5]], [[1, 1], [1, 2]]],
    2: [[], [[1, 1]], [[1, 2]], [[1, 1], [1, 1]], [[2, 1]], [[1, 5]], [[1, 1], [1, 2]], [[1, 2], [1, 2]], [[2, 2]], [[1, 1], [1, 1], [1, 1]], [[1, 1], [2, 1]], [[3, 1]]] };
  if (board === 70) return { 4: [[]], 3: [[]], 2: [[], [[1, 1]]] };
  throw new Error('structsFor ' + board);
}

// ---------------- mode: derive ----------------
function modeDerive() {
  const out = {};
  // prefix minima P(m) (1e-12 units)
  out.P = { 66: PLO12[66].toString(), 67: PLO12[67].toString(), 68: PLO12[68].toString(), 69: PLO12[69].toString() };
  out.budgets67 = { 2: B67[2].toString(), 3: B67[3].toString(), 4: B67[4].toString() };
  // regression: published windows n=70 (K2541), n=69 (K2542), n=68 (K2545)
  out.windowsPublished = {
    n70: { 4: (boundK(4, 70, 12) - PLO12[70]).toString(), 3: (boundK(3, 70, 12) - PLO12[70]).toString(), 2: (boundK(2, 70, 12) - PLO12[70]).toString() },
    n69: { 4: (boundK(4, 69, 12) - PLO12[69]).toString(), 3: (boundK(3, 69, 12) - PLO12[69]).toString(), 2: (boundK(2, 69, 12) - PLO12[69]).toString() },
    n68: { 4: (boundK(4, 68, 12) - PLO12[68]).toString(), 3: (boundK(3, 68, 12) - PLO12[68]).toString(), 2: (boundK(2, 68, 12) - PLO12[68]).toString() },
  };
  out.domainSizes = { n70: domFor(70).length, n69: domFor(69).length, n68: domFor(68).length, dom68B: DOM68B.length, dom67B: DOM67B.length };
  // PART A constants
  out.partA = {
    windows68: { 4: (B67[4] - PLO12[68]).toString(), 3: (B67[3] - PLO12[68]).toString(), 2: (B67[2] - PLO12[68]).toString() },
    k4_infeasible: PLO12[68] > B67[4],
    lmax: (B67[2] - PLO12[67]).toString(),
    flo41: isqrtBig(41, 12).toString(), flo50: isqrtBig(50, 12).toString(),
    boundaryClean: DOM68B.every(v => v[2] <= 41) && !PRIM.some(v => v[2] > 41 && v[2] < 50),
    m69_margin: (PLO12[69] - B67[2]).toString(),
    tStructures: { 3: tStructures(B67[3] - PLO12[68], DOM68B, 12).length, 2: tStructures(B67[2] - PLO12[68], DOM68B, 12).length },
  };
  // PART B constants
  const stB = {};
  const caseB = {};
  for (const k of [4, 3, 2]) {
    const s = tStructures(B67[k] - PLO12[67], DOM67B, 12);
    stB[k] = s.length;
    caseB[k] = casesFor(DOM67B, k, [[]].concat(s.map(x => x.items))).length;
  }
  out.partB = {
    windows67: { 4: (B67[4] - PLO12[67]).toString(), 3: (B67[3] - PLO12[67]).toString(), 2: (B67[2] - PLO12[67]).toString() },
    lmax: (B67[2] - PLO12[66]).toString(),
    flo157: isqrtBig(157, 12).toString(), flo169: isqrtBig(169, 12).toString(),
    boundaryClean: !PRIM.some(v => v[2] > 157 && v[2] < 169),
    tStructures: stB, caseCounts: caseB, totalCases: caseB[4] + caseB[3] + caseB[2],
  };
  console.log(JSON.stringify(out, null, 1));
}

// ---------------- mode: validate ----------------
function modeValidate(args) {
  const full = args.includes('--full');
  const only = (args.find(a => a.startsWith('--only=')) || '--only=all').slice(7);
  const want = (b) => only === 'all' || only === b;
  const nfa = JSON.parse(fs.readFileSync(__dirname + '/node-forward-all.json', 'utf8'));
  const dom69 = domFor(69), dom70 = domFor(70), dom68 = domFor(68);
  const results = [];
  let pass = 0, fail = 0;
  function chk(name, cond, data) {
    if (cond) { pass++; results.push({ name, pass: true, data }); console.error(' PASS ' + name); }
    else { fail++; results.push({ name, pass: false, data }); console.error(' FAIL ' + name + ' ' + JSON.stringify(data)); }
  }
  // XR-2: all 125 n=69 cases, search-free enumeration counts
  if (want('xr2')) {
    let ok = 0; const bad = [];
    for (const c of nfa) {
      const effB = c.effBound;
      const pinned = c.extras.map(e => e[0] + ',' + e[1]);
      const removedIdx = new Set();
      for (const e of c.extras) {
        const idx = dom69.findIndex(v => v[0] === e[1] && v[1] === e[2]);
        if (idx < 0) throw new Error('pin not in dom69');
        removedIdx.add(idx);
      }
      const domF = dom69.filter((_, i) => !removedIdx.has(i));
      const need = 69 - c.extras.length;
      const t = xr2Count(domF, floN, need, Number(effB));
      if (t === BigInt(c.enumerated)) ok++; else bad.push({ k: c.k, extras: c.extras, xr2: t.toString(), pub: c.enumerated });
    }
    chk('XR2-N69-125', ok === 125 && bad.length === 0, { ok, bad: bad.slice(0, 3) });
  }
  // PRUNED-DFS: all 125 n=69 cases closed counts (+ cyclic 0)
  if (want('dfs69')) {
    let ok = 0, closedSum = 0n, ci = 0; const bad = [];
    for (const c of nfa) {
      const r = runCasePruned(69, 69, c.k, c.extras, dom69, {});
      if (r.closed === c.closed && r.cyclic === c.cyclic) ok++; else bad.push({ k: c.k, extras: c.extras, got: [r.closed, r.cyclic], pub: [c.closed, c.cyclic] });
      closedSum += BigInt(r.closed);
      console.error('  [dfs69 case ' + (++ci) + '/125 k=' + c.k + ' closed=' + r.closed + ' nodes=' + r.nodes + ']');
    }
    chk('PRUNED-N69-125', ok === 125 && bad.length === 0, { ok, closedTotal: closedSum.toString(), bad: bad.slice(0, 3) });
  }
  // n=70: 4 published cases (K2541 kit circle-70-direction-window-closure-1905z).
  // The 4th is the t2 unit sub-case with ITS OWN published semantics
  // (circle70_closure.py analyze(t2_unit_subcase=True)): enumerate 70-element
  // sets from the FULL domain within bound2 = bound - flo12(1), then close by
  // replacing one unit ud in the set with 2*ud (sum(set) + ud == 0, ud in set).
  // This is NOT the n=69-style extras pinning.
  if (want('n70')) {
    const exp = [
      { k: 4, enum: 28, closed: 4, cyc: 0 },
      { k: 3, enum: 4740, closed: 28, cyc: 0 },
      { k: 2, enum: 122288, closed: 184, cyc: 0 },
    ];
    let ok = 0; const bad = [];
    for (const e of exp) {
      const xr = xr2Count(dom70, floN, 70, Number(boundK(e.k, 70, 12)));
      const r = runCasePruned(70, 70, e.k, [], dom70, {});
      if (xr === BigInt(e.enum) && r.closed === e.closed && r.cyclic === e.cyc) ok++;
      else bad.push({ k: e.k, xr2: xr.toString(), closed: r.closed, cyc: r.cyclic });
    }
    // t2 unit sub-case: published enumerated=476, closed=0, cyclic=0
    {
      const bound2 = boundK(2, 70, 12) - isqrtBig(1, 12);
      const xr = xr2Count(dom70, floN, 70, Number(bound2));
      const flo = dom70.map(v => Number(isqrtBig(v[2], 12)));
      const nF = dom70.length, need = 70;
      const INF = Infinity;
      const suf = new Float64Array((nF + 1) * (need + 1)).fill(INF);
      for (let i = 0; i <= nF; i++) suf[i * (need + 1)] = 0;
      for (let i = nF - 1; i >= 0; i--) {
        const base = i * (need + 1), nbase = (i + 1) * (need + 1), vf = flo[i];
        for (let c = 1; c <= Math.min(need, nF - i); c++) {
          const take = vf + suf[nbase + c - 1], skip = suf[nbase + c];
          suf[base + c] = take < skip ? take : skip;
        }
      }
      const units = [[1, 0], [-1, 0], [0, 1], [0, -1]];
      let t2enum = 0, t2closed = 0, t2cyc = 0;
      const chosen = [];
      (function dfs(i, rem, s) {
        if (rem === 0) {
          t2enum++;
          let sx = 0, sy = 0;
          for (const j of chosen) { sx += dom70[j][0]; sy += dom70[j][1]; }
          for (const [ux, uy] of units) {
            if (sx + ux !== 0 || sy + uy !== 0) continue;
            if (!chosen.some(j => dom70[j][0] === ux && dom70[j][1] === uy)) continue;
            t2closed++;
            const chords = chosen.map(j => [dom70[j][0], dom70[j][1]]);
            for (let cj = 0; cj < chords.length; cj++) {
              if (chords[cj][0] === ux && chords[cj][1] === uy) { chords[cj] = [2 * ux, 2 * uy]; break; }
            }
            const verts = polygonFrom(chords);
            if (cyclicBig(verts)) t2cyc++;
          }
          return;
        }
        if (i >= nF) return;
        if (s + suf[i * (need + 1) + rem] > Number(bound2)) return;
        for (let j = i; j < nF; j++) {
          const ns = s + flo[j];
          if (ns + suf[(j + 1) * (need + 1) + rem - 1] > Number(bound2)) continue;
          chosen.push(j);
          dfs(j + 1, rem - 1, ns);
          chosen.pop();
        }
      })(0, need, 0);
      if (xr === 476n && t2enum === 476 && t2closed === 0 && t2cyc === 0) ok++;
      else bad.push({ t2: { xr2: xr.toString(), enum: t2enum, closed: t2closed, cyc: t2cyc } });
    }
    chk('N70-4', ok === 4 && bad.length === 0, { ok, bad });
  }
  // n=68 anchors: k4 t1, k3 t1 (+ k2 t1 whale closed via mode whale slices;
  // here the k2 enumeration count is checked search-free)
  if (want('n68')) {
    const anchors = [
      { k: 4, extras: [], enum: '926267228', closed: 1041328 },
      { k: 3, extras: [], enum: '4609269082', closed: 4990622 },
    ];
    if (full) anchors.push({ k: 2, extras: [], enum: '21633731990', closed: 22579526 });
    let ok = 0; const bad = [];
    for (const a of anchors) {
      const xr = xr2Count(dom68, floN, 68, Number(boundK(a.k, 68, 12)));
      const t0 = Date.now();
      const r = runCasePruned(68, 68, a.k, a.extras, dom68, {});
      const dt = Date.now() - t0;
      if (xr === BigInt(a.enum) && r.closed === a.closed && r.cyclic === 0) ok++;
      else bad.push({ k: a.k, xr2: xr.toString(), closed: r.closed, cyc: r.cyclic });
      console.error('  [n68 k' + a.k + ' t1: nodes=' + r.nodes + ' leaves=' + r.leaves + ' closed=' + r.closed + ' ' + dt + 'ms]');
    }
    chk('N68-ANCHORS', ok === anchors.length && bad.length === 0, { ok, bad });
  }
  console.log(JSON.stringify({ mode: 'validate', pass, fail, results }, null, 1));
}

// ---------------- mode: controls ----------------
function modeControls() {
  let pass = 0, fail = 0; const out = [];
  function chk(name, cond, data) {
    if (cond) { pass++; out.push({ name, pass: true, data }); console.error(' PASS ' + name); }
    else { fail++; out.push({ name, pass: false, data }); console.error(' FAIL ' + name + ' ' + JSON.stringify(data)); }
  }
  // POS-N4M8: (n=4, m=8, k=4) — the real 8-point circle must be found, closed, cyclic
  {
    const dom = domainUpto(50);
    const r = runCasePruned(4, 8, 4, [], dom, { recordCyclic: true });
    chk('POS-N4M8', r.closed >= 1 && r.cyclic === 1 && r.cycSets && r.cycSets.length === 1, { closed: r.closed, cyclic: r.cyclic });
    if (r.cycSets) {
      // reference BigInt check on the detected set
      const chords = r.cycSets[0];
      const verts = polygonFrom(chords);
      chk('POS-BIGINT', cyclicBig(verts) === true, { nv: verts.length });
    }
  }
  // C2-S5-8PT: s=5 chopped-square 8-point circle via a multi-item assignment:
  // chords 3*(1,0), (1,1), 3*(0,1), (-1,1), 3*(-1,0), (-1,-1), 3*(0,-1), (1,-1)
  // on the n=7 board, k=4 (no corner on the circle). With all four t=3 unit
  // pins (cost 4*(flo12(1)+flo12(9)) = 16e12) the four free diagonals cost
  // exactly the remaining budget: exactly ONE closed set exists and it IS
  // the circle (a stronger statement than a many-closed census).
  {
    const dom = domainUpto(50);
    const extras = [[3, 1, 0], [3, 0, 1], [3, -1, 0], [3, 0, -1]];
    const r = runCasePruned(7, 8, 4, extras, dom, { recordCyclic: true });
    chk('C2-S5-8PT', r.closed === 1 && r.cyclic === 1, { closed: r.closed, cyclic: r.cyclic });
  }
  // NEG-CYCLIC: a closed but non-cyclic polygon must be rejected by both checkers
  {
    const pent = [[0, 0], [2, 0], [3, 1], [3, 2], [0, 2]];
    const vx = new Int32Array(5), vy = new Int32Array(5);
    pent.forEach((p, i) => { vx[i] = p[0]; vy[i] = p[1]; });
    chk('NEG-CYCLIC', cyclicBig(pent) === false && cyclicFast(vx, vy, 5) === false, {});
  }
  // NEG-BIGINT-AGREE: reference and fast checkers agree on the pentagon
  {
    const pent = [[0, 0], [2, 0], [3, 1], [3, 2], [0, 2]];
    const vx = new Int32Array(5), vy = new Int32Array(5);
    pent.forEach((p, i) => { vx[i] = p[0]; vy[i] = p[1]; });
    chk('NEG-BIGINT-AGREE', cyclicBig(pent) === cyclicFast(vx, vy, 5), {});
  }
  // POS-SQUARE: a genuinely cyclic square must be accepted by both checkers
  {
    const sq = [0, 2, 2, 0], sqy = [0, 0, 2, 2];
    chk('POS-SQUARE', cyclicFast(sq, sqy, 4) === true && cyclicBig([[0, 0], [2, 0], [2, 2], [0, 2]]) === true, {});
  }
  // PRUNE-EQUIV: with/without sum pruning the closed+cyclic counts agree
  {
    const dom = domFor(70);
    const a = runCasePruned(70, 70, 2, [], dom, {});
    const b = runCasePruned(70, 70, 2, [], dom, { noSumPrune: true });
    chk('PRUNE-EQUIV-N70K2', a.closed === b.closed && a.cyclic === b.cyclic && a.nodes <= b.nodes, { pruned: a.nodes, raw: b.nodes, closed: a.closed });
  }
  console.log(JSON.stringify({ mode: 'controls', pass, fail, checks: out }, null, 1));
}

// ---------------- mode: mut ----------------
function modeMut() {
  let pass = 0, fail = 0; const out = [];
  function chk(name, cond, data) {
    if (cond) { pass++; out.push({ name, pass: true, data }); console.error(' PASS ' + name); }
    else { fail++; out.push({ name, pass: false, data }); console.error(' FAIL ' + name + ' ' + JSON.stringify(data)); }
  }
  const dom69 = domFor(69);
  // MUT-1: budget widened by one paid swap flo12(74)-flo12(73) (published
  // K2542 CHK-MUT: enumerated 2,682,152 on n=69 k=4 all-t=1; base 1,920,600)
  {
    const widen = isqrtBig(74, 12) - isqrtBig(73, 12);
    const base = xr2Count(dom69, floN, 69, Number(boundK(4, 69, 12)));
    const wide = xr2Count(dom69, floN, 69, Number(boundK(4, 69, 12) + widen));
    chk('MUT-BUDGET-SWAP', base === 1920600n && wide === 2682152n, { base: base.toString(), widened: wide.toString() });
  }
  // MUT-2: a broken always-false cyclic would be caught by the POS control
  {
    const dom = domainUpto(50);
    const r = runCasePruned(4, 8, 4, [], dom, { recordCyclic: true });
    chk('MUT-CYCLIC-DETECT-CTRL', r.closed === 1 && r.cyclic === 1, { cyclic: r.cyclic });
  }
  // MUT-3: closure counts pinned at data level (published K2541 n70 k2: 184)
  {
    const dom = domFor(70);
    const r = runCasePruned(70, 70, 2, [], dom, {});
    chk('MUT-CLOSURE-SENSITIVE', r.closed === 184, { closed: r.closed });
  }
  // MUT-4: sum pruning is sound (identical closed/cyclic without it)
  {
    const dom = domFor(70);
    const a = runCasePruned(70, 70, 2, [], dom, {});
    const b = runCasePruned(70, 70, 2, [], dom, { noSumPrune: true });
    chk('MUT-PRUNE-SOUND', a.closed === b.closed && a.cyclic === b.cyclic, { closed: a.closed });
  }
  console.log(JSON.stringify({ mode: 'mut', pass, fail, checks: out }, null, 1));
}

// ---------------- mode: run68 (PART A production) ----------------
function modeRun68() {
  const res = [];
  for (const k of [3, 2]) {
    const xr = xr2Count(DOM68B, floN, 68, Number(B67[k]));
    const r = runCasePruned(67, 68, k, [], DOM68B, { recordCyclic: true });
    res.push({ k, t: 1, xr2_enumerated: xr.toString(), leaves: r.leaves, closed: r.closed, cyclic: r.cyclic, nodes: r.nodes, cycSets: r.cycSets });
    console.error('  [m68 k' + k + ': xr2=' + xr + ' leaves=' + r.leaves + ' closed=' + r.closed + ' cyclic=' + r.cyclic + ' nodes=' + r.nodes + ']');
  }
  const k4xr = xr2Count(DOM68B, floN, 68, Number(B67[4]));
  const total = { xr2_k4_check: k4xr.toString(), k4_infeasible: k4xr === 0n };
  console.log(JSON.stringify({ mode: 'run68', cases: res, k4: total }, null, 1));
}

// ---------------- mode: workload67 (PART B census) ----------------
function modeWorkload67(args) {
  const ai = args.indexOf('--from'); const from = ai >= 0 ? +args[ai + 1] : 0;
  const bi = args.indexOf('--to'); const to = bi >= 0 ? +args[bi + 1] : Infinity;
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  const rows = [];
  let idx = 0;
  for (const k of [4, 3, 2]) {
    const w = B67[k] - PLO12[67];
    const st = tStructures(w, DOM67B, 12);
    const items = st.map(s => s.items);
    const cases = casesFor(DOM67B, k, [[]].concat(items));
    for (const c of cases) {
      if (idx < from || idx >= to) { idx++; continue; }
      // XR2 for this assignment
      const pinnedKey = new Set(c.extras.map(e => e[1] + ',' + e[2]));
      const domF = DOM67B.filter(v => !pinnedKey.has(v[0] + ',' + v[1]));
      let extraFlo = 0n;
      for (const [cc, a, b] of c.extras) extraFlo += isqrtBig(a * a + b * b, 12) + isqrtBig(cc * cc * (a * a + b * b), 12);
      const effB = B67[k] - extraFlo;
      const need = 67 - c.extras.length;
      const t = xr2Count(domF, floN, need, Number(effB));
      rows.push({ idx, k, extras: c.extras, effBound_12: effB.toString(), xr2_enumerated: t.toString() });
      idx++;
    }
    console.error('  k=' + k + ' done (cases cumulative ' + idx + ')');
  }
  const json = JSON.stringify(rows, null, 1);
  if (outf) fs.writeFileSync(outf, json + '\n');
  else console.log(json);
}

// ---------------- mode: whale (n68 k2 t1 anchor, sliced) ----------------
// The heaviest published anchor (enumerated 21,633,731,990 / closed 22,579,526).
// Slices over the first 3 exclude/skip decisions (8 slices); slice 7 (exclude
// the 3 longest) carries nearly all the work. Checkpoint JSONL per slice.
function modeWhale(args) {
  const si = args.indexOf('--slice');
  const slice = si >= 0 ? +args[si + 1] : -1; // -1 = all
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  const dom68 = domFor(68);
  const ids = slice >= 0 ? [slice] : [0, 1, 2, 3, 4, 5, 6, 7];
  const done = new Set();
  if (outf && fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      if (line.trim()) { const r = JSON.parse(line); done.add(r.sid); }
    }
  }
  const recs = [];
  for (const sid of ids) {
    if (done.has(sid)) { console.error('  slice ' + sid + ' already done'); continue; }
    const prefix = [(sid >> 2) & 1, (sid >> 1) & 1, sid & 1];
    const t0 = Date.now();
    const r = runCasePruned(68, 68, 2, [], dom68, { forcePrefix: prefix });
    const rec = { sid, prefix, closed: r.closed, cyclic: r.cyclic, leaves: r.leaves, nodes: r.nodes, ms: Date.now() - t0 };
    recs.push(rec);
    if (outf) fs.appendFileSync(outf, JSON.stringify(rec) + '\n');
    console.error('  [whale slice ' + sid + ' prefix=' + JSON.stringify(prefix) + ' closed=' + r.closed + ' cyclic=' + r.cyclic + ' leaves=' + r.leaves + ' nodes=' + r.nodes + ' ' + rec.ms + 'ms]');
  }
  // summary over ALL slices present in the checkpoint
  let totC = 0, totCyc = 0, totLeaves = 0, totNodes = 0, n = 0;
  if (outf && fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      if (!line.trim()) continue;
      const r = JSON.parse(line);
      totC += r.closed; totCyc += r.cyclic; totLeaves += r.leaves; totNodes += r.nodes; n++;
    }
  } else {
    for (const r of recs) { totC += r.closed; totCyc += r.cyclic; totLeaves += r.leaves; totNodes += r.nodes; }
    n = recs.length;
  }
  const complete = n === 8;
  const ok = complete && totC === 22579526 && totCyc === 0;
  console.log(JSON.stringify({ mode: 'whale', slicesDone: n, complete, closed: totC, cyclic: totCyc, leaves: totLeaves, nodes: totNodes, publishedPin: { closed: 22579526, cyclic: 0 }, ok }, null, 1));
  process.exitCode = ok ? 0 : 1;
}

// ---------------- mode: derive66 ----------------
function modeDerive66() {
  const out = { mode: 'derive66' };
  out.P = { 65: PLO12[65].toString(), 66: PLO12[66].toString(), 67: PLO12[67].toString(), 68: PLO12[68].toString() };
  out.budgets66 = { 2: B66[2].toString(), 3: B66[3].toString(), 4: B66[4].toString() };
  // campaign m=67 on board 66
  {
    const lmax = B66[2] - PLO12[66];
    const cut = DOM66A[DOM66A.length - 1][2];
    const nextPrim = PRIM.find(v => v[2] > cut);
    const floCut = isqrtBig(cut, 12), floNext = isqrtBig(nextPrim[2], 12);
    const st = {}, caseCounts = {};
    for (const k of [4, 3, 2]) {
      const s = tStructures(B66[k] - PLO12[67], DOM66A, 12);
      st[k] = s.length;
      caseCounts[k] = casesFor(DOM66A, k, [[]].concat(s.map(x => x.items))).length;
    }
    const sumV = DOM66A.reduce((a, v) => [a[0] + v[0], a[1] + v[1]], [0, 0]);
    out.campaign67on66 = {
      windows: { 4: (B66[4] - PLO12[67]).toString(), 3: (B66[3] - PLO12[67]).toString(), 2: (B66[2] - PLO12[67]).toString() },
      lmax: lmax.toString(),
      cutoff: cut, floCutoff: floCut.toString(), nextPrimL2: nextPrim[2], floNextPrim: floNext.toString(),
      boundaryClean: floCut <= lmax && floNext > lmax,
      domainSize: DOM66A.length, domainInverseClosed: sumV[0] === 0 && sumV[1] === 0,
      m68_budgetMargin: (PLO12[68] - B66[2]).toString(),
      tStructures: st, caseCounts, totalCases: caseCounts[4] + caseCounts[3] + caseCounts[2],
    };
  }
  // EXPECT anchors: independent 0030z precompute kit (n66_precompute.js)
  {
    const c = out.campaign67on66;
    const EXP = {
      windows: { 4: '1617657935287', 3: '2203442249012', 2: '2789226562738' },
      lmax: '8620178457583', domainSize: 152,
      tStructures: { 4: 2, 3: 4, 2: 6 }, m68_budgetMargin: '3041725332107',
    };
    const ok = c.windows[4] === EXP.windows[4] && c.windows[3] === EXP.windows[3] && c.windows[2] === EXP.windows[2]
      && c.lmax === EXP.lmax && c.domainSize === EXP.domainSize
      && c.tStructures[4] === EXP.tStructures[4] && c.tStructures[3] === EXP.tStructures[3] && c.tStructures[2] === EXP.tStructures[2]
      && c.m68_budgetMargin === EXP.m68_budgetMargin && c.boundaryClean === true && c.domainInverseClosed === true;
    out.expect_precompute_0030z = { ok, exp: EXP };
    if (!ok) process.exitCode = 1;
  }
  // groundwork m=66 on board 66 (census-only constants; 0045z TABLE anchors)
  {
    const lmaxB = B66[2] - PLO12[65];
    const cutB = DOM66B[DOM66B.length - 1][2];
    const nextPrimB = PRIM.find(v => v[2] > cutB);
    const stB = {}, caseCountsB = {};
    for (const k of [4, 3, 2]) {
      const s = tStructures(B66[k] - PLO12[66], DOM66B, 12);
      stB[k] = s.length;
      caseCountsB[k] = casesFor(DOM66B, k, [[]].concat(s.map(x => x.items))).length;
    }
    const sumV = DOM66B.reduce((a, v) => [a[0] + v[0], a[1] + v[1]], [0, 0]);
    out.groundwork66on66 = {
      windows: { 4: (B66[4] - PLO12[66]).toString(), 3: (B66[3] - PLO12[66]).toString(), 2: (B66[2] - PLO12[66]).toString() },
      lmax: lmaxB.toString(), cutoff: cutB, floCutoff: isqrtBig(cutB, 12).toString(),
      nextPrimL2: nextPrimB[2], floNextPrim: isqrtBig(nextPrimB[2], 12).toString(),
      boundaryClean: isqrtBig(cutB, 12) <= lmaxB && isqrtBig(nextPrimB[2], 12) > lmaxB,
      domainSize: DOM66B.length, domainInverseClosed: sumV[0] === 0 && sumV[1] === 0,
      tStructures: stB, caseCounts: caseCountsB, totalCases: caseCountsB[4] + caseCountsB[3] + caseCountsB[2],
    };
    const g = out.groundwork66on66;
    const EXPB = {
      windows: { 4: '7448609830132', 3: '8034394143857', 2: '8620178457583' },
      lmax: '14451130352428', domainSize: 416,
      caseCounts: { 4: 14645, 3: 27032, 2: 48120 },
    };
    const ok = g.windows[4] === EXPB.windows[4] && g.windows[3] === EXPB.windows[3] && g.windows[2] === EXPB.windows[2]
      && g.lmax === EXPB.lmax && g.domainSize === EXPB.domainSize
      && g.caseCounts[4] === EXPB.caseCounts[4] && g.caseCounts[3] === EXPB.caseCounts[3] && g.caseCounts[2] === EXPB.caseCounts[2]
      && g.boundaryClean === true && g.domainInverseClosed === true;
    out.expect_table_0045z = { ok, exp: EXPB };
    if (!ok) process.exitCode = 1;
  }
  console.log(JSON.stringify(out, null, 1));
}

// ---------------- mode: census66 (campaign XR2 exact counts) ----------------
function modeCensus66(args) {
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  const cases = campaign66Cases();
  const rows = [];
  let idx = 0;
  for (const c of cases) {
    const pinnedKey = new Set(c.extras.map(e => e[1] + ',' + e[2]));
    const domF = DOM66A.filter(v => !pinnedKey.has(v[0] + ',' + v[1]));
    let extraFlo = 0n;
    for (const [cc, a, b] of c.extras) extraFlo += isqrtBig(a * a + b * b, 12) + isqrtBig(cc * cc * (a * a + b * b), 12);
    const effB = B66[c.k] - extraFlo;
    const need = 67 - c.extras.length;
    const t = xr2Count(domF, floN, need, Number(effB));
    rows.push({ idx, k: c.k, extras: c.extras, effBound_12: effB.toString(), xr2_enumerated: t.toString() });
    console.error('  [census66 ' + idx + '/' + (cases.length - 1) + ' k=' + c.k + ' extras=' + JSON.stringify(c.extras) + ' xr2=' + t + ']');
    idx++;
  }
  let tot = 0n;
  for (const r of rows) tot += BigInt(r.xr2_enumerated);
  const json = JSON.stringify({ mode: 'census66', cases: rows.length, total_enumerated: tot.toString(),
    byK: { 4: rows.filter(r => r.k === 4).reduce((a, r) => a + BigInt(r.xr2_enumerated), 0n).toString(),
            3: rows.filter(r => r.k === 3).reduce((a, r) => a + BigInt(r.xr2_enumerated), 0n).toString(),
            2: rows.filter(r => r.k === 2).reduce((a, r) => a + BigInt(r.xr2_enumerated), 0n).toString() },
    rows }, null, 1);
  if (outf) fs.writeFileSync(outf, json + '\n'); else console.log(json);
}

// ---------------- mode: run67on66 (campaign production) ----------------
function modeRun67on66(args) {
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  const ci = args.indexOf('--case'); const caseIdx = ci >= 0 ? +args[ci + 1] : -1; // -1 = all
  const pi = args.indexOf('--prefix'); const prefix = pi >= 0 ? args[pi + 1].split('').map(Number) : [];
  const cases = campaign66Cases();
  const done = new Set();
  if (outf && fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      if (line.trim()) { const r = JSON.parse(line); if (r.complete) done.add(r.idx); }
    }
  }
  const targets = caseIdx >= 0 ? [caseIdx] : cases.map((_, i) => i);
  for (const idx of targets) {
    if (done.has(idx)) { console.error('  [case ' + idx + ' already complete]'); continue; }
    const c = cases[idx];
    const t0 = Date.now();
    const r = runCasePruned(66, 67, c.k, c.extras, DOM66A, { recordCyclic: true, forcePrefix: prefix });
    const rec = { idx, k: c.k, extras: c.extras, leaves: r.leaves, closed: r.closed, cyclic: r.cyclic, nodes: r.nodes, complete: prefix.length === 0 }; // ms is stderr-only (canonical output has no timings)
    if (outf) fs.appendFileSync(outf, JSON.stringify(rec) + '\n');
    console.error('  [run67on66 case ' + idx + '/' + (cases.length - 1) + ' k=' + c.k + ' extras=' + JSON.stringify(c.extras) + ' leaves=' + r.leaves + ' closed=' + r.closed + ' cyclic=' + r.cyclic + ' nodes=' + r.nodes + ' ' + rec.ms + 'ms]');
    if (prefix.length === 0 && r.cyclic > 0 && r.cycSets) {
      console.error('  [CYCLIC SETS FOUND case ' + idx + ': ' + JSON.stringify(r.cycSets.slice(0, 2)) + ']');
    }
  }
  // summary over complete records
  if (outf && fs.existsSync(outf)) {
    let totC = 0, totCyc = 0, n = 0;
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      if (!line.trim()) continue;
      const r = JSON.parse(line);
      if (r.complete) { totC += r.closed; totCyc += r.cyclic; n++; }
    }
    const allDone = n === cases.length;
    console.log(JSON.stringify({ mode: 'run67on66', casesComplete: n, totalCases: cases.length, allDone, closed: totC, cyclic: totCyc, closureProven: allDone && totCyc === 0 }, null, 1));
  }
}

// ---------------- mode: census66on66 (groundwork XR2 counts, paged) ----------------
function modeCensus66on66(args) {
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  const ai = args.indexOf('--from'); const from = ai >= 0 ? +args[ai + 1] : 0;
  const bi = args.indexOf('--to'); const to = bi >= 0 ? +args[bi + 1] : Infinity;
  const rows = [];
  let idx = 0;
  for (const k of [4, 3, 2]) {
    const w = B66[k] - PLO12[66];
    const st = tStructures(w, DOM66B, 12);
    const cases = casesFor(DOM66B, k, [[]].concat(st.map(x => x.items)));
    for (const c of cases) {
      if (idx < from || idx >= to) { idx++; continue; }
      const pinnedKey = new Set(c.extras.map(e => e[1] + ',' + e[2]));
      const domF = DOM66B.filter(v => !pinnedKey.has(v[0] + ',' + v[1]));
      let extraFlo = 0n;
      for (const [cc, a, b] of c.extras) extraFlo += isqrtBig(a * a + b * b, 12) + isqrtBig(cc * cc * (a * a + b * b), 12);
      const effB = B66[k] - extraFlo;
      const need = 66 - c.extras.length;
      const t = xr2Count(domF, floN, need, Number(effB));
      rows.push({ idx, k, extras: c.extras, effBound_12: effB.toString(), xr2_enumerated: t.toString() });
      idx++;
      if (rows.length % 10000 === 0) console.error('  [census66on66 at idx ' + idx + ' rows ' + rows.length + ']');
    }
    console.error('  k=' + k + ' done (cumulative ' + idx + ')');
  }
  const json = JSON.stringify(rows, null, 1);
  if (outf) fs.appendFileSync(outf, json); else console.log(json);
}

// ---------------- mode: run66on66 (m=66-on-66 closure grind, paged, resumable) ----------------
// Same case iteration as census66on66 so idx matches the published compact table.
// Processes canonical idx in [--from, --to); --maxleaves skips cases whose
// search-free enumeration exceeds the bound (giant cases need forcePrefix slicing).
// --census <compact.jsonl> cross-checks each recomputed xr2 count against the
// published table row-by-row.
function modeRun66on66(args) {
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  const ai = args.indexOf('--from'); const from = ai >= 0 ? +args[ai + 1] : 0;
  const bi = args.indexOf('--to'); const to = bi >= 0 ? +args[bi + 1] : Infinity;
  const mi = args.indexOf('--maxleaves'); const maxLeaves = mi >= 0 ? BigInt(args[mi + 1]) : null;
  const ci = args.indexOf('--census'); let pubE = null;
  if (ci >= 0) {
    pubE = new Map();
    for (const line of fs.readFileSync(args[ci + 1], 'utf8').split('\n')) {
      if (!line.trim()) continue;
      const r = JSON.parse(line);
      pubE.set(r.i, BigInt(r.e));
    }
  }
  const done = new Set();
  if (outf && fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      if (line.trim()) { const r = JSON.parse(line); if (r.complete) done.add(r.idx); }
    }
  }
  let idx = 0, ran = 0, skipped = 0, censusMismatch = 0;
  let totC = 0, totCyc = 0, totLv = 0n;
  for (const k of [4, 3, 2]) {
    const w = B66[k] - PLO12[66];
    const st = tStructures(w, DOM66B, 12);
    const cases = casesFor(DOM66B, k, [[]].concat(st.map(x => x.items)));
    for (const c of cases) {
      const myIdx = idx; idx++;
      if (myIdx < from || myIdx >= to) continue;
      if (done.has(myIdx)) continue;
      const pinnedKey = new Set(c.extras.map(e => e[1] + ',' + e[2]));
      const domF = DOM66B.filter(v => !pinnedKey.has(v[0] + ',' + v[1]));
      let extraFlo = 0n;
      for (const [cc, a, b] of c.extras) extraFlo += isqrtBig(a * a + b * b, 12) + isqrtBig(cc * cc * (a * a + b * b), 12);
      const effB = B66[k] - extraFlo;
      const need = 66 - c.extras.length;
      const t0 = Date.now();
      const t = xr2Count(domF, floN, need, Number(effB));
      if (pubE !== null) {
        const pe = pubE.get(myIdx);
        if (pe === undefined || pe !== t) { censusMismatch++; console.error('  [run66on66 idx ' + myIdx + ' CENSUS MISMATCH recomputed=' + t + ' published=' + (pe === undefined ? 'MISSING' : pe) + ']'); }
      }
      if (maxLeaves !== null && t > maxLeaves) { skipped++; console.error('  [run66on66 idx ' + myIdx + ' SKIP xr2=' + t + ' > maxleaves]'); continue; }
      const r = runCasePruned(66, 66, k, c.extras, DOM66B, { recordCyclic: true });
      const rec = { idx: myIdx, k, extras: c.extras, leaves: r.leaves, closed: r.closed, cyclic: r.cyclic, nodes: r.nodes, complete: true };
      if (outf) fs.appendFileSync(outf, JSON.stringify(rec) + '\n');
      ran++; totC += r.closed; totCyc += r.cyclic; totLv += BigInt(r.leaves);
      if (r.cyclic > 0) console.error('  [CYCLIC SETS FOUND idx ' + myIdx + ': ' + JSON.stringify((r.cycSets || []).slice(0, 2)) + ']');
      console.error('  [run66on66 idx ' + myIdx + ' k=' + k + ' xr2=' + t + ' leaves=' + r.leaves + ' closed=' + r.closed + ' cyclic=' + r.cyclic + ' nodes=' + r.nodes + ' ' + (Date.now() - t0) + 'ms]');
    }
  }
  // summary over ALL complete records in the out file
  let n = 0, c2 = 0, cy2 = 0; let lv2 = 0n;
  if (outf && fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      if (!line.trim()) continue;
      const r = JSON.parse(line);
      if (r.complete) { n++; c2 += r.closed; cy2 += r.cyclic; lv2 += BigInt(r.leaves); }
    }
  }
  console.log(JSON.stringify({ mode: 'run66on66', from, to, ranThisRun: ran, skippedThisRun: skipped, censusMismatch,
    casesComplete: n, closed: c2, cyclic: cy2, leaves: lv2.toString() }, null, 1));
}

// ---------------- mode: mut66 (campaign sensitivity) ----------------
// KILL = the mutation changes the published counts (sensitivity confirmed).
// BENIGN = the mutation provably does not change them, with the mathematical
// reason identified (repo precedent: distinguish sensitivity gaps from
// mathematical identities; 2010z lesson).
function modeMut66() {
  let pass = 0, fail = 0; const out = [];
  function chk(name, cond, data) {
    if (cond) { pass++; out.push({ name, pass: true, data }); console.error(' PASS ' + name); }
    else { fail++; out.push({ name, pass: false, data }); console.error(' FAIL ' + name + ' ' + JSON.stringify(data)); }
  }
  // published campaign values (this kit's production run + census)
  const PUB = { k2t1_enum: '29891872', k2t1_closed: 37696, k2u1_enum: '727800' };
  // MUT-C66-BUDGET (KILL): k2 budget widened by +1e12 changes enumeration and closure
  {
    const xr = xr2Count(DOM66A, floN, 67, Number(B66[2]) + 1000000000000);
    const r = runCasePruned(66, 67, 2, [], DOM66A, { boundOverride: B66[2] + 1000000000000n });
    chk('MUT-C66-BUDGET', xr !== BigInt(PUB.k2t1_enum) && r.closed !== PUB.k2t1_closed,
      { kind: 'KILL', xr2: xr.toString(), closed: r.closed });
  }
  // MUT-C66-DOMAIN (BENIGN-closure / KILL-enumeration): dropping the boundary
  // len^2=74 class leaves the closure count unchanged (no closed set uses the
  // boundary class — the 74-class vectors only matter for enumeration
  // completeness), but the enumeration count drops by exactly 224.
  {
    const domT = domainUpto(73);
    const xr = xr2Count(domT, floN, 67, Number(B66[2]));
    const r = runCasePruned(66, 67, 2, [], domT, {});
    chk('MUT-C66-DOMAIN',
      xr === BigInt(PUB.k2t1_enum) - 224n && r.closed === PUB.k2t1_closed,
      { kind: 'BENIGN-closure/KILL-enum', domSize: domT.length, xr2: xr.toString(), closed: r.closed,
        reason: 'no closed set uses the len^2=74 boundary class; enumeration completeness requires it' });
  }
  // MUT-C66-EXTRACOST (BENIGN +1 / KILL +1e12): widening a pinned-case bound
  // by +1 (1e-12) changes nothing (achievable subset-sum gaps near the
  // boundary are >> 1), while +1e12 does change the count.
  {
    const domF = DOM66A.filter(v => !(v[0] === 1 && v[1] === 0));
    const eff0 = B66[2] - 2000000000000n;
    const xr1 = xr2Count(domF, floN, 66, Number(eff0) + 1);
    const xrB = xr2Count(domF, floN, 66, Number(eff0) + 1000000000000);
    chk('MUT-C66-EXTRACOST',
      xr1 === BigInt(PUB.k2u1_enum) && xrB !== BigInt(PUB.k2u1_enum),
      { kind: 'BENIGN(+1)/KILL(+1e12)', plus1: xr1.toString(), plus1e12: xrB.toString(),
        reason: 'subset-sum gaps near the boundary exceed 1 unit (1e-12)' });
  }
  console.log(JSON.stringify({ mode: 'mut66', pass, fail, checks: out }, null, 1));
}

// ================= n=65 campaign (m=66 on board 65) =================
// BUD_k(65) = (4*64*408 - 239k)/408 (CHOP lemma, K2539 lineage)
const B65 = { 2: boundK(2, 65, 12), 3: boundK(3, 65, 12), 4: boundK(4, 65, 12) };
// domain forcing: any chord with flo > BUD_2(65) - P(65) forces
// sum flo(W) >= P(65) + flo > BUD_2(65); Lmax = 10.451130352428 -> len^2 <= 109
// (216 elements; boundary clean: flo12(109) <= Lmax < flo12(113); inverse-closed)
const DOM65 = domainUpto(109);
// ================= m=65-on-65 grind groundwork (maxCircle(65)<=64 candidate) =================
// m=66 on board 65 excluded by K2562 (direct closure); m>=67 excluded by budget
// (P(67) > BUD_2(65), margin 1,210,773,437,262). Remaining: m=65.
// Domain forcing: a direction with flo > BUD_2(65) - P(64) forces
// sum flo(W) >= P(64) + flo > BUD_2(65). Lmax65B in flo12 units.
const Lmax65B = B65[2] - PLO12[64];
// domain bound: largest l2 with flo12(l2) <= Lmax65B; boundary must be clean
const L2MAX65B = (() => { let best = 0; for (const v of PRIM) { if (v[2] > best && isqrtBig(v[2], 12) <= Lmax65B) best = v[2]; } return best; })();
const DOM65B = domainUpto(L2MAX65B);
function campaign65Cases() {
  // all direction-pinned assignments for m=66 on board 65
  const out = [];
  for (const k of [4, 3, 2]) {
    const w = B65[k] - PLO12[66];
    const st = tStructures(w, DOM65, 12);
    const cases = casesFor(DOM65, k, [[]].concat(st.map(s => s.items)));
    for (const c of cases) out.push({ k, extras: c.extras });
  }
  return out;
}

// ---------------- mode: derive65 (n=65 campaign constants + anchors) ----------------
function modeDerive65() {
  const out = { mode: 'derive65' };
  out.P = { 65: PLO12[65].toString(), 66: PLO12[66].toString(), 67: PLO12[67].toString() };
  out.budgets65 = { 2: B65[2].toString(), 3: B65[3].toString(), 4: B65[4].toString() };
  // campaign m=66 on board 65
  {
    const lmax = B65[2] - PLO12[65];
    const cut = DOM65[DOM65.length - 1][2];
    const nextPrim = PRIM.find(v => v[2] > cut);
    const st = {}, caseCounts = {};
    for (const k of [4, 3, 2]) {
      const s = tStructures(B65[k] - PLO12[66], DOM65, 12);
      st[k] = s.length;
      caseCounts[k] = casesFor(DOM65, k, [[]].concat(s.map(x => x.items))).length;
    }
    const sumV = DOM65.reduce((a, v) => [a[0] + v[0], a[1] + v[1]], [0, 0]);
    out.campaign66on65 = {
      windows: { 4: (B65[4] - PLO12[66]).toString(), 3: (B65[3] - PLO12[66]).toString(), 2: (B65[2] - PLO12[66]).toString() },
      lmax: lmax.toString(),
      cutoff: cut, floCutoff: isqrtBig(cut, 12).toString(), nextPrimL2: nextPrim[2], floNextPrim: isqrtBig(nextPrim[2], 12).toString(),
      boundaryClean: isqrtBig(cut, 12) <= lmax && isqrtBig(nextPrim[2], 12) > lmax,
      domainSize: DOM65.length, domainInverseClosed: sumV[0] === 0 && sumV[1] === 0,
      m67_budgetMargin: (PLO12[67] - B65[2]).toString(),
      tStructures: st, caseCounts, totalCases: caseCounts[4] + caseCounts[3] + caseCounts[2],
    };
  }
  // EXPECT anchors: independent 0030z precompute kit (n66-precompute.json, n65 section)
  {
    const c = out.campaign66on65;
    const EXP = {
      windows: { 4: '3448609830132', 3: '4034394143857', 2: '4620178457583' },
      lmax: '10451130352428', domainSize: 216,
      tStructures: { 4: 15, 3: 24, 2: 38 }, mPlusOne_margin: '1210773437262',
    };
    const ok = c.windows[4] === EXP.windows[4] && c.windows[3] === EXP.windows[3] && c.windows[2] === EXP.windows[2]
      && c.lmax === EXP.lmax && c.domainSize === EXP.domainSize
      && c.tStructures[4] === EXP.tStructures[4] && c.tStructures[3] === EXP.tStructures[3] && c.tStructures[2] === EXP.tStructures[2]
      && c.m67_budgetMargin === EXP.mPlusOne_margin && c.boundaryClean === true && c.domainInverseClosed === true;
    out.expect_precompute_0030z_n65 = { ok, exp: EXP };
    if (!ok) process.exitCode = 1;
  }
  console.log(JSON.stringify(out, null, 1));
}

// ---------------- mode: census66on65 (campaign XR2 exact counts) ----------------
function modeCensus66on65(args) {
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  const ci = args.indexOf('--compact'); const compactf = ci >= 0 ? args[ci + 1] : null;
  const cases = campaign65Cases();
  const rows = [];
  let idx = 0;
  for (const c of cases) {
    const pinnedKey = new Set(c.extras.map(e => e[1] + ',' + e[2]));
    const domF = DOM65.filter(v => !pinnedKey.has(v[0] + ',' + v[1]));
    let extraFlo = 0n;
    for (const [cc, a, b] of c.extras) extraFlo += isqrtBig(a * a + b * b, 12) + isqrtBig(cc * cc * (a * a + b * b), 12);
    const effB = B65[c.k] - extraFlo;
    const need = 66 - c.extras.length;
    const t = xr2Count(domF, floN, need, Number(effB));
    rows.push({ idx, k: c.k, extras: c.extras, effBound_12: effB.toString(), xr2_enumerated: t.toString() });
    idx++;
  }
  let tot = 0n;
  for (const r of rows) tot += BigInt(r.xr2_enumerated);
  const json = JSON.stringify({ mode: 'census66on65', cases: rows.length, total_enumerated: tot.toString(),
    byK: { 4: rows.filter(r => r.k === 4).reduce((a, r) => a + BigInt(r.xr2_enumerated), 0n).toString(),
            3: rows.filter(r => r.k === 3).reduce((a, r) => a + BigInt(r.xr2_enumerated), 0n).toString(),
            2: rows.filter(r => r.k === 2).reduce((a, r) => a + BigInt(r.xr2_enumerated), 0n).toString() },
    rows }, null, 1);
  if (outf) fs.writeFileSync(outf, json + '\n'); else console.log(json);
  if (compactf) {
    let s = '';
    for (const r of rows) s += JSON.stringify({ i: r.idx, k: r.k, e: r.xr2_enumerated }) + '\n';
    fs.writeFileSync(compactf, s);
  }
}

// ---------------- mode: run66on65 (campaign production closure) ----------------
// Same case iteration as census66on65 so idx matches the compact table.
// --maxleaves skips cases whose search-free enumeration exceeds the bound;
// --census <compact.jsonl> cross-checks each recomputed xr2 count against the
// published table row-by-row. Resumable via complete records in --out.
function modeRun66on65(args) {
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  const ai = args.indexOf('--from'); const from = ai >= 0 ? +args[ai + 1] : 0;
  const bi = args.indexOf('--to'); const to = bi >= 0 ? +args[bi + 1] : Infinity;
  const mi = args.indexOf('--maxleaves'); const maxLeaves = mi >= 0 ? BigInt(args[mi + 1]) : null;
  const ci = args.indexOf('--census'); let pubE = null;
  if (ci >= 0) {
    pubE = new Map();
    for (const line of fs.readFileSync(args[ci + 1], 'utf8').split('\n')) {
      if (!line.trim()) continue;
      const r = JSON.parse(line);
      pubE.set(r.i, BigInt(r.e));
    }
  }
  const cases = campaign65Cases();
  const done = new Set();
  if (outf && fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      if (line.trim()) { const r = JSON.parse(line); if (r.complete) done.add(r.idx); }
    }
  }
  let idx = 0, ran = 0, skipped = 0, censusMismatch = 0;
  let totC = 0, totCyc = 0; let totLv = 0n;
  for (const c of cases) {
    const myIdx = idx; idx++;
    if (myIdx < from || myIdx >= to) continue;
    if (done.has(myIdx)) continue;
    const pinnedKey = new Set(c.extras.map(e => e[1] + ',' + e[2]));
    const domF = DOM65.filter(v => !pinnedKey.has(v[0] + ',' + v[1]));
    let extraFlo = 0n;
    for (const [cc, a, b] of c.extras) extraFlo += isqrtBig(a * a + b * b, 12) + isqrtBig(cc * cc * (a * a + b * b), 12);
    const effB = B65[c.k] - extraFlo;
    const need = 66 - c.extras.length;
    const t0 = Date.now();
    const t = xr2Count(domF, floN, need, Number(effB));
    if (pubE !== null) {
      const pe = pubE.get(myIdx);
      if (pe === undefined || pe !== t) { censusMismatch++; console.error('  [run66on65 idx ' + myIdx + ' CENSUS MISMATCH recomputed=' + t + ' published=' + (pe === undefined ? 'MISSING' : pe) + ']'); }
    }
    if (maxLeaves !== null && t > maxLeaves) { skipped++; console.error('  [run66on65 idx ' + myIdx + ' SKIP xr2=' + t + ' > maxleaves]'); continue; }
    const r = runCasePruned(65, 66, c.k, c.extras, DOM65, { recordCyclic: true });
    const rec = { idx: myIdx, k: c.k, extras: c.extras, leaves: r.leaves, closed: r.closed, cyclic: r.cyclic, nodes: r.nodes, complete: true };
    if (outf) fs.appendFileSync(outf, JSON.stringify(rec) + '\n');
    ran++; totC += r.closed; totCyc += r.cyclic; totLv += BigInt(r.leaves);
    if (r.cyclic > 0) console.error('  [CYCLIC SETS FOUND idx ' + myIdx + ': ' + JSON.stringify((r.cycSets || []).slice(0, 2)) + ']');
    console.error('  [run66on65 idx ' + myIdx + '/' + (cases.length - 1) + ' k=' + c.k + ' xr2=' + t + ' leaves=' + r.leaves + ' closed=' + r.closed + ' cyclic=' + r.cyclic + ' nodes=' + r.nodes + ' ' + (Date.now() - t0) + 'ms]');
  }
  // summary over ALL complete records in the out file
  let n = 0, c2 = 0, cy2 = 0; let lv2 = 0n, nd2 = 0n;
  if (outf && fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      if (!line.trim()) continue;
      const r = JSON.parse(line);
      if (r.complete) { n++; c2 += r.closed; cy2 += r.cyclic; lv2 += BigInt(r.leaves); nd2 += BigInt(r.nodes); }
    }
  }
  console.log(JSON.stringify({ mode: 'run66on65', from, to, ranThisRun: ran, skippedThisRun: skipped, censusMismatch,
    casesComplete: n, totalCases: cases.length, allDone: n === cases.length, closed: c2, cyclic: cy2, leaves: lv2.toString(), nodes: nd2.toString() }, null, 1));
}

// ---------------- mode: mut65 (campaign sensitivity) ----------------
// KILL = the mutation changes the published counts (sensitivity confirmed).
// BENIGN = the mutation provably does not change them, with the mathematical
// reason identified (repo precedent: distinguish sensitivity gaps from
// mathematical identities; 2010z lesson).
function modeMut65() {
  let pass = 0, fail = 0; const out = [];
  function chk(name, cond, data) {
    if (cond) { pass++; out.push({ name, pass: true, data }); console.error(' PASS ' + name); }
    else { fail++; out.push({ name, pass: false, data }); console.error(' FAIL ' + name + ' ' + JSON.stringify(data)); }
  }
  // published campaign values (this kit's production run + census)
  const PUB = { k4t0_enum: '194432728', k4t0_closed: 247080, k2t0_enum: '5851303912', k2u1_enum: '323149108' };
  // MUT-C65-BUDGET (KILL): k4 budget widened by +1e12 changes enumeration and closure
  {
    const xr = xr2Count(DOM65, floN, 66, Number(B65[4]) + 1000000000000);
    const r = runCasePruned(65, 66, 4, [], DOM65, { boundOverride: B65[4] + 1000000000000n });
    chk('MUT-C65-BUDGET', xr !== BigInt(PUB.k4t0_enum) && r.closed !== PUB.k4t0_closed,
      { kind: 'KILL', xr2: xr.toString(), closed: r.closed });
  }
  // MUT-C65-DOMAIN (BENIGN-closure / KILL-enumeration on k2; BENIGN both on k4):
  // dropping the boundary len^2=109 class leaves both closure counts unchanged
  // (no closed set uses the boundary class), but the k2 enumeration drops by
  // exactly 64 (8 boundary vectors x 8 swapped-out class) while the k4
  // enumeration is unchanged: window BUD_4(65)-P(66) = 3.449e12 < the swap cost
  // 4.611e12, so no k4-enumerated subset uses the boundary class either.
  {
    const domT = domainUpto(108);
    const xr4 = xr2Count(domT, floN, 66, Number(B65[4]));
    const xr2 = xr2Count(domT, floN, 66, Number(B65[2]));
    const r4 = runCasePruned(65, 66, 4, [], domT, {});
    const r2 = runCasePruned(65, 66, 2, [], domT, {});
    chk('MUT-C65-DOMAIN',
      xr4 === BigInt(PUB.k4t0_enum) && r4.closed === PUB.k4t0_closed
        && xr2 === BigInt(PUB.k2t0_enum) - 64n && r2.closed === 6691460,
      { kind: 'BENIGN-closure/KILL-enum(k2)/BENIGN(k4)', domSize: domT.length,
        xr4: xr4.toString(), closed4: r4.closed, xr2: xr2.toString(), closed2: r2.closed,
        reason: 'no closed set uses the len^2=109 boundary class; k4 window 3.449e12 < swap cost 4.611e12 so k4 enumeration is unchanged; k2 enumeration completeness loses exactly 8x8' });
  }
  // MUT-C65-EXTRACOST (BENIGN +1 / KILL +1e12): widening a pinned-case bound
  // by +1 (1e-12) changes nothing (achievable subset-sum gaps near the
  // boundary are >> 1), while +1e12 does change the count.
  {
    const domF = DOM65.filter(v => !(v[0] === 1 && v[1] === 0));
    const eff0 = B65[2] - 2000000000000n;
    const xr1 = xr2Count(domF, floN, 65, Number(eff0) + 1);
    const xrB = xr2Count(domF, floN, 65, Number(eff0) + 1000000000000);
    chk('MUT-C65-EXTRACOST',
      xr1 === BigInt(PUB.k2u1_enum) && xrB !== BigInt(PUB.k2u1_enum),
      { kind: 'BENIGN(+1)/KILL(+1e12)', plus1: xr1.toString(), plus1e12: xrB.toString(),
        reason: 'subset-sum gaps near the boundary exceed 1 unit (1e-12)' });
  }
  // MUT-C65-MARGIN (GUARD): m>=67 excluded by budget; k2 window positive
  {
    chk('MUT-C65-MARGIN', PLO12[67] > B65[2] && B65[2] - PLO12[66] > 0n,
      { kind: 'GUARD', m67_margin: (PLO12[67] - B65[2]).toString(), k2_window: (B65[2] - PLO12[66]).toString() });
  }
  console.log(JSON.stringify({ mode: 'mut65', pass, fail, checks: out }, null, 1));
}


// ---------------- mode: derive6565 (m=65-on-65 grind design constants) ----------------
function modeDerive6565() {
  const out = { mode: 'derive6565' };
  out.P64 = PLO12[64].toString();
  out.P65 = PLO12[65].toString();
  out.B65 = { 2: B65[2].toString(), 3: B65[3].toString(), 4: B65[4].toString() };
  out.Lmax65B = Lmax65B.toString();
  out.L2MAX65B = L2MAX65B;
  out.dom65B = { size: DOM65B.length, boundaryClean: isqrtBig(L2MAX65B, 12) <= Lmax65B };
  const nextPrim = PRIM.find(v => v[2] > L2MAX65B);
  out.dom65B.nextL2 = nextPrim ? nextPrim[2] : null;
  out.dom65B.nextFlo12 = nextPrim ? isqrtBig(nextPrim[2], 12).toString() : null;
  const domSet = new Set(DOM65B.map(v => v[0] + ',' + v[1]));
  out.dom65B.inverseClosed = DOM65B.every(v => domSet.has((-v[0]) + ',' + (-v[1])));
  out.windows = {};
  out.tStructures = {};
  out.assignments = {};
  for (const k of [4, 3, 2]) {
    const w = B65[k] - PLO12[65];
    out.windows[k] = w.toString();
    const st = tStructures(w, DOM65B, 12);
    out.tStructures[k] = st.length;
    const cases = casesFor(DOM65B, k, [[]].concat(st.map(x => x.items)));
    out.assignments[k] = cases.length;
  }
  out.assignments.total = out.assignments[4] + out.assignments[3] + out.assignments[2];
  out.m66ExcludedBy = 'K2562-direct-closure';
  out.m67BudgetMargin = (PLO12[67] - B65[2]).toString();
  console.log(JSON.stringify(out, null, 1));
}

// ---------------- mode: census65on65 (m=65-on-65 grind workload XR2 counts, paged) ----------------
function modeCensus65on65(args) {
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  const ai = args.indexOf('--from'); const from = ai >= 0 ? +args[ai + 1] : 0;
  const bi = args.indexOf('--to'); const to = bi >= 0 ? +args[bi + 1] : Infinity;
  let idx = 0, wrote = 0;
  for (const k of [4, 3, 2]) {
    const w = B65[k] - PLO12[65];
    const st = tStructures(w, DOM65B, 12);
    const cases = casesFor(DOM65B, k, [[]].concat(st.map(x => x.items)));
    for (const c of cases) {
      const myIdx = idx; idx++;
      if (myIdx < from || myIdx >= to) continue;
      const pinnedKey = new Set(c.extras.map(e => e[1] + ',' + e[2]));
      const domF = DOM65B.filter(v => !pinnedKey.has(v[0] + ',' + v[1]));
      let extraFlo = 0n;
      for (const [cc, a, b] of c.extras) extraFlo += isqrtBig(a * a + b * b, 12) + isqrtBig(cc * cc * (a * a + b * b), 12);
      const effB = B65[k] - extraFlo;
      const need = 65 - c.extras.length;
      const t = xr2Count(domF, floN, need, Number(effB));
      const rec = { i: myIdx, k, e: t.toString() };
      if (outf) fs.appendFileSync(outf, JSON.stringify(rec) + '\n');
      else console.log(JSON.stringify(rec));
      wrote++;
      if (wrote % 5000 === 0) console.error('  [census65on65 at idx ' + myIdx + ' wrote ' + wrote + ']');
    }
    console.error('  k=' + k + ' done (cumulative ' + idx + ')');
  }
  console.error('[census65on65] wrote ' + wrote + ' rows');
}


// =====================================================================================
// APPENDED SECTION: D4 pin-stabilizer canonical subset enumeration (canon65).
// Re-implemented after sandbox reset (K2565 lane). Semantics:
//   For assignment A=(k, extras) on domain dom, H = { g in D4 : g(extras multiset)=extras }
//   (pin stabilizer, includes identity). H acts on the free positions fd and maps
//   closed E'-sets of A to closed E'-sets of A (closure is sum=0, g-invariant).
//   runCaseCanon enumerates only lex-min decision strings: E'-set S is counted iff
//   decString(S) <=lex decString(g(S)) for all g in H. Exactly one canonical
//   representative per H-orbit; multiplicity mult = |H|/|stab(S)| reconstructs the
//   total closed count: closedMultSum == direct-enumeration closed (published).
// Leaf-completion fix (bug found pre-reset, re-implemented): at a leaf reached with
//   cnt===nE at i<nF the tail positions are implicit skip(0); each still-active g's
//   comparison must be completed through nF, else non-canonical sets whose first
//   diff lies beyond the leaf boundary pass and over-count closedMultSum.
// =====================================================================================

const D4G = [
  (x, y) => [x, y],      // 0: identity
  (x, y) => [-y, x],     // 1: rot90
  (x, y) => [-x, -y],    // 2: rot180
  (x, y) => [y, -x],     // 3: rot270
  (x, y) => [-x, y],     // 4: reflect x -> -x
  (x, y) => [x, -y],     // 5: reflect y -> -y
  (x, y) => [y, x],      // 6: reflect diag
  (x, y) => [-y, -x],    // 7: reflect anti-diag
];

function pinStabilizerIdx(extras) {
  const base = extras.map(e => [e[0], e[1], e[2]]).sort((p, q) => p[0] - q[0] || p[1] - q[1] || p[2] - q[2]);
  const out = [];
  for (let t = 0; t < 8; t++) {
    const g = D4G[t];
    const img = extras.map(e => { const r = g(e[1], e[2]); return [e[0], r[0], r[1]]; })
      .sort((p, q) => p[0] - q[0] || p[1] - q[1] || p[2] - q[2]);
    let same = img.length === base.length;
    for (let i = 0; same && i < img.length; i++) same = img[i][0] === base[i][0] && img[i][1] === base[i][1] && img[i][2] === base[i][2];
    if (same) out.push(t);
  }
  return out; // ascending, out[0] === 0 (identity)
}

// Shared table construction (identical semantics to the published runCasePruned).
function buildCaseTables(board, m, k, extras, dom, bound) {
  const pinnedKey = new Set(extras.map(e => e[1] + ',' + e[2]));
  const extraC = new Map();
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
  assert(nE >= 0, 'nE >= 0');
  const domFlo = dom.map(v => Number(isqrtBig(v[2], 12)));
  const order = fd.slice().sort((a, b) => domFlo[b] - domFlo[a] || dom[b][0] - dom[a][0] || dom[b][1] - dom[a][1]);
  const fflo = new Float64Array(nF), fvx = new Int32Array(nF), fvy = new Int32Array(nF);
  let TOTflo = 0, TOTvx = 0, TOTvy = 0;
  for (let i = 0; i < nF; i++) { const d = dom[order[i]]; fflo[i] = domFlo[order[i]]; fvx[i] = d[0]; fvy[i] = d[1]; TOTflo += fflo[i]; TOTvx += d[0]; TOTvy += d[1]; }
  const TX = TOTvx + exX, TY = TOTvy + exY;
  const threshold = TOTflo - Number(effBound);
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
  const BIGX = 0x3fffffff;
  const mnX = new Int32Array((nF + 1) * (nE + 1)).fill(BIGX);
  const mxX = new Int32Array((nF + 1) * (nE + 1)).fill(-BIGX);
  const mnY = new Int32Array((nF + 1) * (nE + 1)).fill(BIGX);
  const mxY = new Int32Array((nF + 1) * (nE + 1)).fill(-BIGX);
  for (let i = 0; i <= nF; i++) { mnX[i * (nE + 1)] = 0; mxX[i * (nE + 1)] = 0; mnY[i * (nE + 1)] = 0; mxY[i * (nE + 1)] = 0; }
  for (let i = nF - 1; i >= 0; i--) {
    const base = i * (nE + 1), nbase = (i + 1) * (nE + 1);
    const vx = fvx[i], vy = fvy[i];
    const cmax = Math.min(nE, nF - i);
    for (let c = 1; c <= cmax; c++) {
      let a = mnX[nbase + c], b = mxX[nbase + c], cc = mnY[nbase + c], dd = mxY[nbase + c];
      const a2 = vx + mnX[nbase + c - 1], b2 = vx + mxX[nbase + c - 1];
      const c2 = vy + mnY[nbase + c - 1], d2 = vy + mxY[nbase + c - 1];
      if (a2 < a) a = a2; if (b2 > b) b = b2; if (c2 < cc) cc = c2; if (d2 > dd) dd = d2;
      mnX[base + c] = a; mxX[base + c] = b; mnY[base + c] = cc; mxY[base + c] = dd;
    }
  }
  const angIdx = (() => {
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
  return { bound, effBound, extraC, fd, order, fflo, fvx, fvy, nF, need, nE, TX, TY, threshold, SM, mnX, mxX, mnY, mxY, angIdx, angPin, angCX, angCY };
}

// Canonical enumeration of closed E'-sets under the D4 pin stabilizer.
function runCaseCanon(board, m, k, extras, dom, opts) {
  opts = opts || {};
  const bound = (opts.boundOverride !== undefined) ? opts.boundOverride : boundK(k, board, 12);
  const T = buildCaseTables(board, m, k, extras, dom, bound);
  const { extraC, order, fflo, fvx, fvy, nF, nE, effBound, threshold, SM, mnX, mxX, mnY, mxY, angIdx, angPin, angCX, angCY, TX, TY } = T;
  const inE = new Uint8Array(dom.length);
  for (const idx of extraC.keys()) inE[idx] = 2;
  const pvx = new Int32Array(m + 2), pvy = new Int32Array(m + 2);
  let leaves = 0, closed = 0, cyc = 0, nodes = 0, multSum = 0;
  let aborted = false;
  const cycSets = opts.recordCyclic ? [] : null;
  const closedSets = opts.recordClosedSets ? [] : null;
  const useSumPrune = opts.noSumPrune ? 0 : 1;
  const capNodes = (opts.maxNodes !== undefined) ? opts.maxNodes : Infinity;
  // ---- canonical machinery ----
  const Hfull = (opts.hOverride !== undefined) ? opts.hOverride.slice() : pinStabilizerIdx(extras);
  if (Hfull.length === 0 || Hfull[0] !== 0) throw new Error('Hfull[0] must be identity');
  const nH = Hfull.length - 1;
  const hSize = Hfull.length;
  const vecPos = new Map();
  for (let p = 0; p < nF; p++) vecPos.set(order[p], p);
  const domIdx = new Map();
  for (let i = 0; i < dom.length; i++) domIdx.set(dom[i][0] + ',' + dom[i][1], i);
  const perm = [], invPerm = [];
  for (let t = 0; t <= nH; t++) {
    const g = D4G[Hfull[t]];
    const P = new Int32Array(nF), I = new Int32Array(nF);
    for (let p = 0; p < nF; p++) {
      const d = dom[order[p]];
      const r = g(d[0], d[1]);
      const gi = domIdx.get(r[0] + ',' + r[1]);
      if (gi === undefined) throw new Error('D4 image off domain');
      const q = vecPos.get(gi);
      if (q === undefined) throw new Error('D4 image not in free domain');
      P[p] = q; I[q] = p;
    }
    perm.push(P); invPerm.push(I);
  }
  if (opts.mutPermCorrupt && nH >= 1 && nF >= 2) {
    const P = perm[1]; const tmp = P[nF - 2]; P[nF - 2] = P[nF - 1]; P[nF - 1] = tmp;
  }
  const decPos = new Uint8Array(nF);
  const gStat = new Uint8Array(nH + 1);   // 0 active, 1 GT (S smaller), 2 LT (image smaller)
  const cPtr = new Int32Array(nH + 1);
  if (opts.mutPtr0) for (let t = 1; t <= nH; t++) cPtr[t] = 1;
  const actList = new Int32Array(nH + 1), actPos = new Int32Array(nH + 1);
  let actCnt = 0;
  for (let t = 1; t <= nH; t++) { actList[actCnt] = t; actPos[t] = actCnt; actCnt++; }
  const CHCAP = 2 * (nH + 2) * (nF + 2);
  const chG = new Int32Array(CHCAP), chKind = new Uint8Array(CHCAP), chMoved = new Int32Array(CHCAP);
  let chTop = 0;
  const snap = new Int32Array(nH + 1);
  // applyDec(i): decPos[i] must already be set. Advances every active g's comparison
  // pointer over newly-comparable pairs; deactivates resolved g's (swap-pop from the
  // compacted active list); returns true if any g found the image strictly smaller
  // (branch non-canonical -> caller must not descend). Exact undo via change stack.
  function applyDec(i) {
    const n0 = actCnt;
    for (let r = 0; r < n0; r++) snap[r] = actList[r];
    let pruned = false;
    for (let r = 0; r < n0; r++) {
      const t = snap[r];
      const inv = opts.mutSwap ? perm[t] : invPerm[t];
      let c = cPtr[t];
      while (c <= i) {
        const ic = inv[c];
        if (ic > i) break;
        const a = decPos[c], b = decPos[ic];
        if (a !== b) { gStat[t] = (a === 1) ? 2 : 1; break; }
        c++;
      }
      if (c !== cPtr[t]) { chG[chTop] = t; chKind[chTop] = 0; chMoved[chTop] = c - cPtr[t]; chTop++; cPtr[t] = c; }
      if (gStat[t] !== 0) {
        const s = actPos[t];
        const moved = actList[actCnt - 1];
        actCnt--;
        actList[s] = moved; actPos[moved] = s;
        chG[chTop] = t; chKind[chTop] = 1; chMoved[chTop] = moved; chTop++;
        if (gStat[t] === 2) { pruned = true; break; }
      }
    }
    return pruned;
  }
  function undoTo(mark) {
    while (chTop > mark) {
      chTop--;
      if (chKind[chTop] === 0) cPtr[chG[chTop]] -= chMoved[chTop];
      else {
        const t = chG[chTop];
        gStat[t] = 0;
        actList[actCnt] = t; actPos[t] = actCnt; actCnt++;
      }
    }
  }
  function dfs(i, cnt, s, sx, sy) {
    nodes++;
    if (nodes > capNodes) { aborted = true; return; }
    if (cnt === nE) {
      leaves++;
      // leaf-completion: positions i..nF-1 are implicit skip(0); finish every
      // still-active g's comparison through the end of the decision string.
      let canon = true;
      for (let r = 0; r < actCnt; r++) {
        const t = actList[r];
        const inv = opts.mutSwap ? perm[t] : invPerm[t];
        let c = cPtr[t];
        while (c < nF) {
          const ic = inv[c];
          const a = (c < i) ? decPos[c] : 0;
          const b = (ic < i) ? decPos[ic] : 0;
          if (a !== b) { if (a === 1) canon = false; break; }
          c++;
        }
        if (!canon) break;
      }
      if (canon && sx === TX && sy === TY) {
        closed++;
        let stab = 1;
        for (let t = 1; t <= nH; t++) {
          const P = perm[t]; let ok = true;
          for (let p = 0; p < nF; p++) { if (decPos[p] !== decPos[P[p]]) { ok = false; break; } }
          if (ok) stab++;
        }
        if (opts.mutMultOne) multSum += 1;
        else {
          if (hSize % stab !== 0) throw new Error('non-integer multiplicity ' + hSize + '/' + stab);
          multSum += hSize / stab;
        }
        if (closedSets) {
          const members = [];
          for (let p = 0; p < nF; p++) if (decPos[p]) members.push(order[p]);
          members.sort((a, b) => a - b);
          closedSets.push(members);
        }
        let x = 0, y = 0, nv = 0, nch = 0;
        for (let j = 0; j < angIdx.length; j++) {
          let cx, cy;
          if (angPin[j]) { cx = angCX[j]; cy = angCY[j]; }
          else { const idx = angIdx[j]; if (inE[idx]) continue; cx = dom[idx][0]; cy = dom[idx][1]; }
          x += cx; y += cy; pvx[nv] = x; pvy[nv] = y; nv++; nch++;
        }
        if (x !== 0 || y !== 0) throw new Error('closed set does not close');
        if (nch !== m) throw new Error('chord count mismatch');
        if (cyclicFast(pvx, pvy, nv)) {
          cyc++;
          if (cycSets) {
            const chords = [];
            for (let j = 0; j < angIdx.length; j++) {
              if (angPin[j]) chords.push([angCX[j], angCY[j]]);
              else { const idx = angIdx[j]; if (!inE[idx]) chords.push([dom[idx][0], dom[idx][1]]); }
            }
            cycSets.push(chords);
          }
        }
      }
      return;
    }
    if (i >= nF) return;
    const rem = nE - cnt;
    if (s + SM[i * (nE + 1) + rem] < threshold) return;
    if (useSumPrune) {
      const base = i * (nE + 1) + rem;
      const nx = sx + mnX[base], xx = sx + mxX[base];
      if (nx > TX || xx < TX) return;
      const ny = sy + mnY[base], xy2 = sy + mxY[base];
      if (ny > TY || xy2 < TY) return;
    }
    const vi = order[i];
    decPos[i] = 1;
    inE[vi] = 1;
    { const mark = chTop; if (!applyDec(i)) dfs(i + 1, cnt + 1, s + fflo[i], sx + fvx[i], sy + fvy[i]); undoTo(mark); }
    inE[vi] = 0;
    decPos[i] = 0;
    { const mark = chTop; if (!applyDec(i)) dfs(i + 1, cnt, s, sx, sy); undoTo(mark); }
  }
  const prefix = opts.forcePrefix || [];
  let prefixPruned = false, pi = 0, pc = 0, ps = 0, px = 0, py = 0;
  for (const d of prefix) {
    const vi = order[pi];
    decPos[pi] = d ? 1 : 0;
    if (d) { inE[vi] = 1; pc++; ps += fflo[pi]; px += fvx[pi]; py += fvy[pi]; }
    if (applyDec(pi)) { prefixPruned = true; pi++; break; }
    pi++;
  }
  if (!prefixPruned) dfs(pi, pc, ps, px, py);
  for (let q = 0; q < pi; q++) if (prefix[q]) inE[order[q]] = 0;
  const res = { k, extras: extras.map(e => [e[0], e[1], e[2]]), effBound: effBound.toString(),
    hSize, leaves, closed, closedMultSum: multSum, cyclic: cyc, nodes, cycSets, closedSets,
    complete: !aborted, aborted };
  if (opts.exposeCanon) { res.perm = perm; res.invPerm = invPerm; res.nH = nH; res.posOf = vecPos; res.hFull = Hfull; }
  return res;
}

// Brute-force canonical filter over a full decision string (selftest oracle).
function bruteCanon(taken, nH, perm, invPerm) {
  for (let t = 1; t <= nH; t++) {
    const inv = invPerm[t];
    for (let j = 0; j < taken.length; j++) {
      if (taken[j] !== taken[inv[j]]) { if (taken[j] === 1) return false; break; }
    }
  }
  return true;
}

function multOfTaken(taken, nF, nH, perm, hSize) {
  let stab = 1;
  for (let t = 1; t <= nH; t++) {
    const P = perm[t]; let ok = true;
    for (let p = 0; p < nF; p++) { if (taken[p] !== taken[P[p]]) { ok = false; break; } }
    if (ok) stab++;
  }
  if (hSize % stab !== 0) throw new Error('non-integer multiplicity ' + hSize + '/' + stab);
  return hSize / stab;
}

// Direct DFS collecting ALL closed E'-sets (no canonical filter; sum prunes on,
// they only remove non-closable states). Records sorted dom-index member lists.
function collectAllClosed(board, m, k, extras, dom) {
  const bound = boundK(k, board, 12);
  const T = buildCaseTables(board, m, k, extras, dom, bound);
  const { order, fflo, fvx, fvy, nF, nE, threshold, SM, mnX, mxX, mnY, mxY, TX, TY } = T;
  const out = [];
  const taken = new Uint8Array(nF);
  function dfs(i, cnt, s, sx, sy) {
    if (cnt === nE) {
      if (sx === TX && sy === TY) {
        const members = [];
        for (let p = 0; p < nF; p++) if (taken[p]) members.push(order[p]);
        members.sort((a, b) => a - b);
        out.push(members);
      }
      return;
    }
    if (i >= nF) return;
    const rem = nE - cnt;
    if (s + SM[i * (nE + 1) + rem] < threshold) return;
    const base = i * (nE + 1) + rem;
    if (sx + mnX[base] > TX || sx + mxX[base] < TX || sy + mnY[base] > TY || sy + mxY[base] < TY) return;
    taken[i] = 1; dfs(i + 1, cnt + 1, s + fflo[i], sx + fvx[i], sy + fvy[i]);
    taken[i] = 0; dfs(i + 1, cnt, s, sx, sy);
  }
  dfs(0, 0, 0, 0, 0);
  const posOf = new Map();
  for (let p = 0; p < nF; p++) posOf.set(order[p], p);
  return { sets: out, posOf, nF };
}

// ---------------- mode: canon-selftest ----------------
// 6+1 cases x 4 checks: SETEQ (canonical DFS closed sets == brute-filtered),
// MULTSUM (multSum == brute multiplicity sum), PUBLISHED (multSum/cyclic == anchors),
// PARTITION (all-closed count == multSum: orbit-stabilizer reconstruction).
function modeCanonSelftest(args) {
  const dom70 = domFor(70), dom4 = domainUpto(50);
  const cases = [
    { tag: 'n70-k4', board: 70, m: 70, k: 4, extras: [], dom: dom70, pubClosed: 4, pubCyclic: 0 },
    { tag: 'n70-k3', board: 70, m: 70, k: 3, extras: [], dom: dom70, pubClosed: 28, pubCyclic: 0 },
    { tag: 'n70-k2', board: 70, m: 70, k: 2, extras: [], dom: dom70, pubClosed: 184, pubCyclic: 0 },
    { tag: 'n66on65-idx9', board: 65, m: 66, k: 4, extras: [[1, -1, 0], [1, 0, -1]], dom: DOM65, pubClosed: 258, pubCyclic: 0 },
    { tag: 'n66on65-idx11', board: 65, m: 66, k: 4, extras: [[1, -1, 0], [1, 1, 0]], dom: DOM65, pubClosed: 360, pubCyclic: 0 },
    { tag: 'n66on65-idx83', board: 65, m: 66, k: 4, extras: [[1, -1, 0], [1, -1, -2]], dom: DOM65, pubClosed: 1, pubCyclic: 0 },
    { tag: 'n4-m8', board: 4, m: 8, k: 4, extras: [], dom: dom4, pubClosed: 1, pubCyclic: 1 },
  ];
  let pass = 0, fail = 0;
  const results = [];
  for (const c of cases) {
    const all = collectAllClosed(c.board, c.m, c.k, c.extras, c.dom);
    const rc = runCaseCanon(c.board, c.m, c.k, c.extras, c.dom, { recordCyclic: true, recordClosedSets: true, exposeCanon: true });
    const brute = [];
    let bruteMultSum = 0;
    for (const members of all.sets) {
      const taken = new Uint8Array(all.nF);
      for (const d of members) taken[all.posOf.get(d)] = 1;
      if (bruteCanon(taken, rc.nH, rc.perm, rc.invPerm)) {
        brute.push(members);
        bruteMultSum += multOfTaken(taken, all.nF, rc.nH, rc.perm, rc.hSize);
      }
    }
    const key = list => list.map(s => s.join(',')).sort().join(';');
    const seteq = key(rc.closedSets) === key(brute);
    const multsum = rc.closedMultSum === bruteMultSum;
    const published = rc.closedMultSum === c.pubClosed && rc.cyclic === c.pubCyclic;
    const partition = all.sets.length === rc.closedMultSum;
    const ok = seteq && multsum && published && partition && rc.complete;
    if (ok) pass++; else fail++;
    const r = { tag: c.tag, hSize: rc.hSize, allClosed: all.sets.length, canon: rc.closed,
      bruteCanon: brute.length, multSum: rc.closedMultSum, bruteMultSum, cyclic: rc.cyclic,
      pubClosed: c.pubClosed, pubCyclic: c.pubCyclic,
      checks: { seteq, multsum, published, partition }, complete: rc.complete, pass: ok };
    results.push(r);
    console.error((ok ? ' PASS ' : ' FAIL ') + c.tag + ' ' + JSON.stringify(r));
  }
  console.log(JSON.stringify({ mode: 'canon-selftest', cases: results.length, pass, fail, allPass: fail === 0,
    note: 'n4-m8 doubles as the cyclic positive control (cyclic=1 found canonically)' }, null, 1));
}

// ---------------- mode: canon-mut (mutation battery) ----------------
function modeCanonMut(args) {
  const dom70 = domFor(70), dom4 = domainUpto(50);
  const idx11 = { tag: 'n66on65-idx11', board: 65, m: 66, k: 4, extras: [[1, -1, 0], [1, 1, 0]], dom: DOM65, pubClosed: 360 };
  const n70k4 = { tag: 'n70-k4', board: 70, m: 70, k: 4, extras: [], dom: dom70, pubClosed: 4 };
  const n4m8 = { tag: 'n4-m8', board: 4, m: 8, k: 4, extras: [], dom: dom4, pubClosed: 1, pubCyclic: 1 };
  function run(c, opts) {
    try { return { r: runCaseCanon(c.board, c.m, c.k, c.extras, c.dom, opts), err: null }; }
    catch (e) { return { r: null, err: String(e.message) }; }
  }
  const out = [];
  function report(name, c, res, expect) {
    const r = res.r;
    const multSum = r ? r.closedMultSum : null;
    const detected = res.err !== null || multSum !== c.pubClosed;
    const verdict = detected ? 'DETECTED' : 'MISS';
    let ok;
    if (expect === 'BASE') ok = !detected && r && r.cyclic === (c.pubCyclic || 0) && r.complete;
    else if (expect === 'KILL') ok = detected;
    else if (expect === 'BENIGN') ok = !detected && r && r.cyclic === (c.pubCyclic || 0);
    else ok = true;
    out.push({ name, case: c.tag, multSum, cyclic: r ? r.cyclic : null, err: res.err, expect, verdict, pass: ok });
    console.error((ok ? ' PASS ' : ' FAIL ') + name + ' ' + c.tag + ' multSum=' + multSum + ' verdict=' + verdict + (res.err ? ' err=' + res.err : ''));
  }
  // 1. BASE (correctness anchor: unmutated canonical enumeration must reproduce published)
  const b11 = run(idx11, {}), b70 = run(n70k4, {});
  report('MUT-CANON-BASE-idx11', idx11, b11, 'BASE');
  report('MUT-CANON-BASE-n70k4', n70k4, b70, 'BASE');
  // 2. DROPG: drop each non-identity g from H; filter family shrinks / group breaks
  let dropgDetected = false;
  for (const c of [idx11, n70k4]) {
    const H = pinStabilizerIdx(c.extras);
    for (let j = 1; j < H.length; j++) {
      const hO = H.slice(); hO.splice(j, 1);
      const res = run(c, { hOverride: hO });
      const det = res.err !== null || !res.r || res.r.closedMultSum !== c.pubClosed;
      if (det) dropgDetected = true;
      console.error('  [DROPG ' + c.tag + ' drop g' + H[j] + ' multSum=' + (res.r ? res.r.closedMultSum : 'ERR') + (res.err ? ' err=' + res.err : '') + ' det=' + det + ']');
    }
  }
  out.push({ name: 'MUT-DROPG', expect: 'KILL', verdict: dropgDetected ? 'DETECTED' : 'MISS', pass: dropgDetected });
  console.error((dropgDetected ? ' PASS ' : ' FAIL ') + 'MUT-DROPG verdict=' + (dropgDetected ? 'DETECTED' : 'MISS'));
  // 3. PERMSWAP: compare with perm instead of invPerm (g <-> g^-1; H inverse-closed -> benign)
  {
    const r11 = run(idx11, { mutSwap: true }), r70 = run(n70k4, { mutSwap: true });
    const ok = r11.r && r70.r && r11.r.closedMultSum === b11.r.closedMultSum && r11.r.closed === b11.r.closed &&
      r11.r.cyclic === b11.r.cyclic && r11.r.leaves === b11.r.leaves &&
      r70.r.closedMultSum === b70.r.closedMultSum && r70.r.closed === b70.r.closed && r70.r.cyclic === b70.r.cyclic;
    out.push({ name: 'MUT-PERMSWAP', expect: 'BENIGN', verdict: ok ? 'BENIGN' : 'CHANGED', pass: ok });
    console.error((ok ? ' PASS ' : ' FAIL ') + 'MUT-PERMSWAP (g<->g^-1, H inverse-closed) verdict=' + (ok ? 'BENIGN' : 'CHANGED'));
  }
  // 4. OFFBYONE: start comparison pointers at 1 (skip position-0 pair)
  {
    const r11 = run(idx11, { mutPtr0: true }), r70 = run(n70k4, { mutPtr0: true });
    const same = r11.r && r70.r && r11.r.closedMultSum === b11.r.closedMultSum && r70.r.closedMultSum === b70.r.closedMultSum &&
      r11.r.closed === b11.r.closed && r70.r.closed === b70.r.closed;
    out.push({ name: 'MUT-OFFBYONE', expect: 'NOT-DETECTED (empirical: position-0 pair comparison non-contributory in battery cases)', verdict: same ? 'NOT-DETECTED' : 'DETECTED', pass: true });
    console.error(' NOTE MUT-OFFBYONE verdict=' + (same ? 'NOT-DETECTED (documented empirical)' : 'DETECTED'));
  }
  // 5. PERMCORRUPT: swap images of last two positions in perm[1]
  {
    const r11 = run(idx11, { mutPermCorrupt: true }), r70 = run(n70k4, { mutPermCorrupt: true });
    const same = r11.r && r70.r && r11.r.closedMultSum === b11.r.closedMultSum && r70.r.closedMultSum === b70.r.closedMultSum &&
      r11.r.closed === b11.r.closed && r70.r.closed === b70.r.closed;
    out.push({ name: 'MUT-PERMCORRUPT', expect: 'NOT-DETECTED (empirical: tail-position corruption never hosts the first diff in battery cases)', verdict: same ? 'NOT-DETECTED' : 'DETECTED', pass: true });
    console.error(' NOTE MUT-PERMCORRUPT verdict=' + (same ? 'NOT-DETECTED (documented empirical)' : 'DETECTED'));
  }
  // 6. MULTSTAB: force mult=1 (break multiplicity accounting)
  {
    const r11 = run(idx11, { mutMultOne: true }), r70 = run(n70k4, { mutMultOne: true });
    const det = (r11.r && r11.r.closedMultSum !== idx11.pubClosed) || (r70.r && r70.r.closedMultSum !== n70k4.pubClosed);
    out.push({ name: 'MUT-MULTSTAB', expect: 'KILL', verdict: det ? 'DETECTED' : 'MISS', pass: det });
    console.error((det ? ' PASS ' : ' FAIL ') + 'MUT-MULTSTAB idx11=' + (r11.r ? r11.r.closedMultSum : 'ERR') + ' n70k4=' + (r70.r ? r70.r.closedMultSum : 'ERR'));
  }
  // 7. POS: canonical machinery must still find the real circle
  {
    const res = run(n4m8, { recordCyclic: true });
    const ok = res.r && res.r.cyclic === 1 && res.r.closedMultSum === 1 && res.r.hSize === 8 && res.r.complete;
    out.push({ name: 'MUT-POS-N4M8', expect: 'POS', verdict: ok ? 'PASS' : 'FAIL', pass: !!ok });
    console.error((ok ? ' PASS ' : ' FAIL ') + 'MUT-POS-N4M8 cyclic=' + (res.r ? res.r.cyclic : 'ERR') + ' hSize=' + (res.r ? res.r.hSize : '?'));
  }
  const fail = out.filter(o => o.pass === false).length;
  console.log(JSON.stringify({ mode: 'canon-mut', checks: out.length, fail, allPass: fail === 0, results: out }, null, 1));
}

// ---------------- mode: canon-validate66on65 (1009/1009 vs published) ----------------
function modeCanonValidate66on65(args) {
  const pi = args.indexOf('--published');
  if (pi < 0) throw new Error('--published <run66on65.jsonl> required');
  const rows = [];
  for (const line of fs.readFileSync(args[pi + 1], 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    rows.push(JSON.parse(t));
  }
  let n = 0, bad = 0, sumClosed = 0, sumCyc = 0, sumLeaves = 0;
  let pubClosed = 0;
  for (const r of rows) {
    const rc = runCaseCanon(65, 66, r.k, r.extras, DOM65, { recordCyclic: true });
    const ok = rc.closedMultSum === r.closed && rc.cyclic === r.cyclic;
    if (!ok) { bad++; console.error(' MISMATCH idx=' + r.idx + ' canonMultSum=' + rc.closedMultSum + ' pubClosed=' + r.closed + ' canonCyc=' + rc.cyclic + ' pubCyc=' + r.cyclic); }
    n++; sumClosed += rc.closedMultSum; sumCyc += rc.cyclic; sumLeaves += rc.leaves; pubClosed += r.closed;
    if (n % 100 === 0) console.error('  [canon-validate66on65 ' + n + '/' + rows.length + ' bad=' + bad + ']');
  }
  console.log(JSON.stringify({ mode: 'canon-validate66on65', rows: n, mismatches: bad, allMatch: bad === 0,
    sumClosedMultSum: sumClosed, publishedSumClosed: pubClosed, sumCyclic: sumCyc, sumCanonLeaves: sumLeaves }, null, 1));
}

// ---------------- orbit key for 65-on-65 assignment decomposition ----------------
function orbitKey6565(k, extras) {
  let best = null;
  for (let t = 0; t < 8; t++) {
    const g = D4G[t];
    const img = extras.map(e => { const r = g(e[1], e[2]); return [e[0], r[0], r[1]]; })
      .sort((p, q) => p[0] - q[0] || p[1] - q[1] || p[2] - q[2]);
    const s = img.map(v => v.join(',')).join('|');
    if (best === null || s < best) best = s;
  }
  return k + '|' + best;
}

// ---------------- mode: canon-plan65 (census -> D4 orbit decomposition) ----------------
function modeCanonPlan65(args) {
  const ci = args.indexOf('--census'); if (ci < 0) throw new Error('--census <census65on65.jsonl> required');
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  const census = new Map();
  let censusN = 0;
  for (const line of fs.readFileSync(args[ci + 1], 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    const r = JSON.parse(t); census.set(r.i, r); censusN++;
  }
  const orbits = new Map();
  let idx = 0;
  for (const k of [4, 3, 2]) {
    const w = B65[k] - PLO12[65];
    const st = tStructures(w, DOM65B, 12);
    const cases = casesFor(DOM65B, k, [[]].concat(st.map(x => x.items)));
    for (const c of cases) {
      const row = census.get(idx);
      if (!row) throw new Error('census missing idx ' + idx);
      if (row.k !== k) throw new Error('k mismatch at idx ' + idx);
      const key = orbitKey6565(k, c.extras);
      let o = orbits.get(key);
      if (!o) {
        o = { rep: idx, k, size: 0, h: pinStabilizerIdx(c.extras).length, e: BigInt(row.e), extras: c.extras, members: [] };
        orbits.set(key, o);
      } else {
        if (BigInt(row.e) !== o.e) throw new Error('e invariance violated: orbit rep ' + o.rep + ' member ' + idx + ' (' + row.e + ' vs ' + o.e + ')');
      }
      o.size++; o.members.push(idx);
      idx++;
    }
    console.error('  [plan65 k=' + k + ' done, cumulative assignments ' + idx + ']');
  }
  if (idx !== censusN) throw new Error('assignment count mismatch: iterated ' + idx + ' census ' + censusN);
  let sumAll = 0n;
  for (const r of census.values()) sumAll += BigInt(r.e);
  const TOTAL_E = 4218855878118032n;
  if (sumAll !== TOTAL_E) throw new Error('census totalE mismatch: ' + sumAll + ' vs published ' + TOTAL_E);
  const sizeHist = {}, hHist = {};
  let sumRepE = 0n;
  for (const o of orbits.values()) {
    if (o.h * o.size !== 8) throw new Error('orbit-stabilizer violation: rep ' + o.rep + ' h=' + o.h + ' size=' + o.size);
    sizeHist[o.size] = (sizeHist[o.size] || 0) + 1;
    hHist[o.h] = (hHist[o.h] || 0) + 1;
    sumRepE += o.e;
  }
  const reps = [...orbits.values()].sort((a, b) => (a.e < b.e ? -1 : a.e > b.e ? 1 : a.rep - b.rep));
  if (outf) {
    for (const o of reps) fs.appendFileSync(outf, JSON.stringify({ rep: o.rep, k: o.k, size: o.size, h: o.h, e: o.e.toString(), extras: o.extras, members: o.members }) + '\n');
  }
  console.log(JSON.stringify({ mode: 'canon-plan65', assignments: idx, orbits: reps.length,
    sizeHist, hHist, totalE: sumAll.toString(), sumRepE: sumRepE.toString(),
    eAscending: true, out: outf || '(stdout suppressed: rows only with --out)' }, null, 1));
}

// ---------------- mode: canon-run65 (grind reps from plan65, resumable) ----------------
function modeCanonRun65(args) {
  const pi = args.indexOf('--plan'); if (pi < 0) throw new Error('--plan <plan65.jsonl> required');
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  if (!outf) throw new Error('--out required (resume records)');
  const fi = args.indexOf('--from'); const from = fi >= 0 ? +args[fi + 1] : 0;
  const bi = args.indexOf('--to'); const to = bi >= 0 ? +args[bi + 1] : Infinity;
  const ei = args.indexOf('--emax'); const emax = ei >= 0 ? BigInt(args[ei + 1]) : null;
  const ri = args.indexOf('--rep'); const repSel = ri >= 0 ? +args[ri + 1] : -1;
  const pfi = args.indexOf('--prefix'); const prefixList = pfi >= 0 ? args[pfi + 1].split(',') : [''];
  const mi = args.indexOf('--maxnodes'); const maxNodes = mi >= 0 ? +args[mi + 1] : 2.5e9;
  const bgi = args.indexOf('--budget-ms'); const budgetMs = bgi >= 0 ? +args[bgi + 1] : 240000;
  const plan = [];
  for (const line of fs.readFileSync(args[pi + 1], 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    plan.push(JSON.parse(t));
  }
  const done = new Map();
  if (fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      const t = line.trim(); if (!t) continue;
      let r; try { r = JSON.parse(t); } catch (e) { continue; }
      if (r.complete) done.set(r.rep + '|' + (r.prefix || ''), r);
    }
  }
  let attempted = 0, completed = 0, budgetStop = false;
  const t0 = Date.now();
  for (const row of plan) {
    if (row.rep < from || row.rep >= to) continue;
    if (emax !== null && BigInt(row.e) > emax) break; // plan is e-ascending
    if (repSel >= 0 && row.rep !== repSel) continue;
    for (const pstr of prefixList) {
      const key = row.rep + '|' + pstr;
      if (done.has(key)) continue;
      if (Date.now() - t0 > budgetMs) { budgetStop = true; break; }
      attempted++;
      const prefix = pstr === '' ? [] : pstr.split('').map(Number);
      const r = runCaseCanon(65, 65, row.k, row.extras, DOM65B, { recordCyclic: true, forcePrefix: prefix, maxNodes });
      if (!r.complete) { console.error('  [run65 rep ' + row.rep + ' prefix ' + pstr + ' ABORTED at maxNodes=' + maxNodes + ' nodes=' + r.nodes + ']'); continue; }
      const rec = { rep: row.rep, k: row.k, extras: row.extras, h: row.h, e: row.e, prefix: pstr,
        leaves: r.leaves, closed: r.closed, closedMultSum: r.closedMultSum, cyclic: r.cyclic,
        nodes: r.nodes, complete: true };
      fs.appendFileSync(outf, JSON.stringify(rec) + '\n');
      completed++;
      done.set(key, rec);
      console.error('  [run65 rep ' + row.rep + ' h=' + row.h + ' e=' + row.e + ' prefix=' + (pstr === '' ? '-' : pstr) + ' leaves=' + r.leaves + ' closed=' + r.closed + ' multSum=' + r.closedMultSum + ' cyclic=' + r.cyclic + ']');
      if (r.cyclic > 0) console.error('  [CYCLIC rep ' + row.rep + ' prefix ' + pstr + ']');
    }
    if (budgetStop) break;
  }
  // summary over all complete records
  let reps = 0, totClosed = 0, totMult = 0, totCyc = 0, totLeaves = 0;
  const seenReps = new Set();
  if (fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      const t = line.trim(); if (!t) continue;
      let r; try { r = JSON.parse(t); } catch (e) { continue; }
      if (r.complete && r.prefix === '') {
        totClosed += r.closed; totMult += r.closedMultSum; totCyc += r.cyclic; totLeaves += r.leaves;
        if (!seenReps.has(r.rep)) { seenReps.add(r.rep); reps++; }
      }
    }
  }
  console.log(JSON.stringify({ mode: 'canon-run65', window: { attempted, completed, budgetStop },
    completeFullRuns: reps, totalClosed: totClosed, totalClosedMultSum: totMult, totalCyclic: totCyc, totalLeaves: totLeaves }, null, 1));
}

// ---------------- mode: canon-bench (canonical vs direct rate) ----------------
function modeCanonBench(args) {
  const ii = args.indexOf('--idx'); const idxList = ii >= 0 ? args[ii + 1].split(',').map(Number) : [421, 153, 0];
  const cases = campaign65Cases();
  const out = [];
  for (const idx of idxList) {
    const c = cases[idx];
    const t0 = Date.now();
    const rc = runCaseCanon(65, 66, c.k, c.extras, DOM65, { recordCyclic: true });
    const t1 = Date.now();
    const rd = runCasePruned(65, 66, c.k, c.extras, DOM65, { recordCyclic: true });
    const t2 = Date.now();
    const canonMs = Math.max(1, t1 - t0), directMs = Math.max(1, t2 - t1);
    const canonLps = rc.leaves / canonMs * 1000, directLps = rd.leaves / directMs * 1000;
    const leafRatio = rd.leaves / rc.leaves;
    const net = (rd.leaves / directLps) / (rc.leaves / canonLps);
    const agree = rc.closedMultSum === rd.closed && rc.cyclic === rd.cyclic;
    out.push({ idx, k: c.k, hSize: rc.hSize, canonLeaves: rc.leaves, directLeaves: rd.leaves,
      canonLps: Math.round(canonLps), directLps: Math.round(directLps), leafRatio: +leafRatio.toFixed(2),
      netSpeedup: +net.toFixed(2), closedAgree: agree });
    console.error('  [bench idx=' + idx + ' h=' + rc.hSize + ' canonLeaves=' + rc.leaves + ' directLeaves=' + rd.leaves + ' canonLps=' + Math.round(canonLps) + ' directLps=' + Math.round(directLps) + ' net=' + net.toFixed(2) + 'x agree=' + agree + ']');
  }
  const allAgree = out.every(o => o.closedAgree);
  console.log(JSON.stringify({ mode: 'canon-bench', cases: out, allClosedAgree: allAgree }, null, 1));
}

// ---------------- mode: canon-slice65 (DP-count-driven adaptive slicing, v2) ----------------
// For one plan rep: slice the canonical DFS by decision prefixes. The exact F-side
// DP count of a slice with prefix p (T takes, S skips, sF = flo sum of skips) is
//   c(p) = xr2Count(order[|p|..], need - S, Number(effBound) - sF)
// (all integer-exact in float64: values < 2^53). Splits satisfy c(p) = c(p0) + c(p1)
// exactly, which machine-checks the order/xr2 plumbing. Slices with c <= --thresh
// run to completion via runCaseCanon(forcePrefix); larger slices split on the next
// undecided position. c===0 slices are discarded without any DFS. Resumable via
// done/split records in --out.
function modeCanonSlice65(args) {
  const pi = args.indexOf('--plan'); if (pi < 0) throw new Error('--plan required');
  const ri = args.indexOf('--rep'); if (ri < 0) throw new Error('--rep required');
  const repId = +args[ri + 1];
  const oi = args.indexOf('--out'); const outf = oi >= 0 ? args[oi + 1] : null;
  if (!outf) throw new Error('--out required (resume records)');
  const ti = args.indexOf('--thresh'); const thresh = ti >= 0 ? BigInt(args[ti + 1]) : 1000000000n;
  const oi2 = args.indexOf('--only'); const onlyFile = oi2 >= 0 ? args[oi2 + 1] : null;
  const onlySet = onlyFile ? new Set(fs.readFileSync(onlyFile, 'utf8').split('\n').map(s => s.trim()).filter(s => s.length > 0)) : null;
  const mi = args.indexOf('--maxnodes'); const maxNodes = mi >= 0 ? +args[mi + 1] : 2.5e9;
  const bgi = args.indexOf('--budget-ms'); const budgetMs = bgi >= 0 ? +args[bgi + 1] : 240000;
  let row = null;
  for (const line of fs.readFileSync(args[pi + 1], 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    const r = JSON.parse(t);
    if (r.rep === repId) { row = r; break; }
  }
  if (!row) throw new Error('rep ' + repId + ' not found in plan');
  const k = row.k, extras = row.extras;
  const bound = boundK(k, 65, 12);
  const T = buildCaseTables(65, 65, k, extras, DOM65B, bound);
  const { order, fflo, nF, need, effBound } = T;
  function dpCount(pstr) {
    let skips = 0, sF = 0;
    for (let q = 0; q < pstr.length; q++) { if (pstr[q] === '0') { skips++; sF += fflo[q]; } }
    const L = pstr.length;
    const tailDom = [];
    for (let q = L; q < nF; q++) tailDom.push(DOM65B[order[q]]);
    return xr2Count(tailDom, floN, need - skips, Number(effBound) - sF);
  }
  const doneSet = new Set(), splitMap = new Map();
  let nDoneRec = 0;
  if (fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      const t = line.trim(); if (!t) continue;
      let r; try { r = JSON.parse(t); } catch (e) { continue; }
      if (r.rep !== repId) continue;
      if (r.type === 'done' && r.complete) { doneSet.add(r.slice); nDoneRec++; }
      else if (r.type === 'split') splitMap.set(r.slice, { c0: BigInt(r.c0), c1: BigInt(r.c1) });
    }
  }
  const worklist = [];
  function pushChildren(s, c0, c1) {
    if (c0 > 0n && !doneSet.has(s + '0') && !splitMap.has(s + '0')) worklist.push({ s: s + '0', c: c0 });
    if (c1 > 0n && !doneSet.has(s + '1') && !splitMap.has(s + '1')) worklist.push({ s: s + '1', c: c1 });
  }
  if (doneSet.size === 0 && splitMap.size === 0) {
    const c0 = dpCount('');
    if (c0 !== BigInt(row.e)) throw new Error('root DP count ' + c0 + ' != plan e ' + row.e + ' (order/effBound plumbing mismatch)');
    worklist.push({ s: '', c: c0 });
  } else {
    for (const [s, cc] of splitMap) pushChildren(s, cc.c0, cc.c1);
  }
  const t0 = Date.now();
  let nSplit = 0, nDone = 0, budgetStop = false;
  while (worklist.length) {
    if (Date.now() - t0 > budgetMs) { budgetStop = true; break; }
    const w = worklist.pop();
    if (doneSet.has(w.s) || splitMap.has(w.s)) continue;
    if (w.c <= thresh) {
      if (onlySet && !onlySet.has(w.s)) continue;
      const prefix = w.s === '' ? [] : w.s.split('').map(Number);
      const r = runCaseCanon(65, 65, k, extras, DOM65B, { recordCyclic: true, forcePrefix: prefix, maxNodes });
      if (r.complete) {
        fs.appendFileSync(outf, JSON.stringify({ type: 'done', rep: repId, slice: w.s,
          leaves: r.leaves, closed: r.closed, closedMultSum: r.closedMultSum, cyclic: r.cyclic,
          nodes: r.nodes, complete: true }) + '\n');
        doneSet.add(w.s); nDone++;
        console.error('  [slice65 done rep=' + repId + ' slice=' + (w.s === '' ? '-' : w.s) + ' c=' + w.c + ' leaves=' + r.leaves + ' closed=' + r.closed + ' multSum=' + r.closedMultSum + ' cyclic=' + r.cyclic + ' elapsed=' + (Date.now() - t0) + 'ms]');
        continue;
      }
      console.error('  [slice65 rep=' + repId + ' slice=' + w.s + ' ABORTED at maxNodes=' + maxNodes + ' -> splitting further]');
    }
    // split on the next undecided position
    const p0 = w.s + '0', p1 = w.s + '1';
    const c0 = dpCount(p0), c1 = dpCount(p1);
    if (c0 + c1 !== w.c) throw new Error('SPLIT INVARIANT VIOLATION rep=' + repId + ' slice=' + w.s + ' c=' + w.c + ' c0=' + c0 + ' c1=' + c1);
    fs.appendFileSync(outf, JSON.stringify({ type: 'split', rep: repId, slice: w.s, c0: c0.toString(), c1: c1.toString() }) + '\n');
    splitMap.set(w.s, { c0, c1 });
    nSplit++;
    if (c0 > 0n) worklist.push({ s: p0, c: c0 });
    if (c1 > 0n) worklist.push({ s: p1, c: c1 });
    if (nSplit % 50 === 0) console.error('  [slice65 rep=' + repId + ' splits=' + nSplit + ' done=' + nDone + ' pending=' + worklist.length + ' elapsed=' + (Date.now() - t0) + 'ms]');
  }
  // aggregate
  let complete = worklist.length === 0;
  let totLeaves = 0, totClosed = 0, totMult = 0, totCyc = 0, slices = 0;
  if (fs.existsSync(outf)) {
    for (const line of fs.readFileSync(outf, 'utf8').split('\n')) {
      const t = line.trim(); if (!t) continue;
      let r; try { r = JSON.parse(t); } catch (e) { continue; }
      if (r.rep !== repId || r.type !== 'done' || !r.complete) continue;
      totLeaves += r.leaves; totClosed += r.closed; totMult += r.closedMultSum; totCyc += r.cyclic; slices++;
    }
  }
  console.log(JSON.stringify({ mode: 'canon-slice65', rep: repId, k, h: row.h, e: row.e,
    complete, budgetStop, slicesDone: slices, splits: nSplit, pending: worklist.length,
    leaves: totLeaves, closed: totClosed, closedMultSum: totMult, cyclic: totCyc }, null, 1));
}

// ---------------- main ----------------
const mode = process.argv[2];
const args = process.argv.slice(3);
if (mode === 'derive') modeDerive();
else if (mode === 'validate') modeValidate(args);
else if (mode === 'controls') modeControls();
else if (mode === 'mut') modeMut();
else if (mode === 'run68') modeRun68();
else if (mode === 'workload67') modeWorkload67(args);
else if (mode === 'whale') modeWhale(args);
else if (mode === 'derive66') modeDerive66();
else if (mode === 'census66') modeCensus66(args);
else if (mode === 'run67on66') modeRun67on66(args);
else if (mode === 'census66on66') modeCensus66on66(args);
else if (mode === 'run66on66') modeRun66on66(args);
else if (mode === 'mut66') modeMut66();
else if (mode === 'derive65') modeDerive65();
else if (mode === 'census66on65') modeCensus66on65(args);
else if (mode === 'run66on65') modeRun66on65(args);
else if (mode === 'mut65') modeMut65();
else if (mode === 'derive6565') modeDerive6565();
else if (mode === 'census65on65') modeCensus65on65(args);
else if (mode === 'canon-selftest') modeCanonSelftest(args);
else if (mode === 'canon-mut') modeCanonMut(args);
else if (mode === 'canon-validate66on65') modeCanonValidate66on65(args);
else if (mode === 'canon-plan65') modeCanonPlan65(args);
else if (mode === 'canon-run65') modeCanonRun65(args);
else if (mode === 'canon-bench') modeCanonBench(args);
else if (mode === 'canon-slice65') modeCanonSlice65(args);
else { console.error('usage: canon65.js derive|validate|controls|mut|mut66|run68|workload67|whale|derive66|census66|run67on66|census66on66|run66on66|derive65|census66on65|run66on65|mut65|derive6565|census65on65|canon-selftest|canon-mut|canon-validate66on65|canon-plan65|canon-run65|canon-bench|canon-slice65'); process.exit(2); }
