#!/usr/bin/env node
'use strict';
// n68_forward.js — FORWARD-side (canonical) enumeration for n=68, for
// cross-implementation checks against the complementary side
// (n68_closure.js). Direct port of the published K2542 script
// n69_closure.js (git blob ae1400cc, kit
// circle-69-direction-window-closure-2000z-20261216) with n=68 constants
// and the derived n=68 t-structures. Independent enumeration code path:
// ascending order + suffix-MIN pruning + chosen-stack (vs the complement
// side's descending order + suffix-MAX + excluded-bitmap).
//
// Usage: node n68_forward.js k4|k3|k2|t2unit|n69k4
//   k4/k3/k2   : the all-t=1 case for that k (n=68)
//   t2unit     : k=2, extras [[1,1,0]] (n=68)
//   n69k4      : regression: n=69 k=4 all-t=1 (published 1920600/3496/0)
const WHICH = process.argv[2] || 'k4';

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function buildPrimitives() {
  const prim = [];
  for (let a = -14; a <= 14; a++) for (let b = -14; b <= 14; b++) {
    if (a === 0 && b === 0) continue;
    if (gcd(Math.abs(a), Math.abs(b)) === 1) prim.push([a, b, a * a + b * b]);
  }
  return prim.sort((p, q) => p[2] - q[2] || p[0] - q[0] || p[1] - q[1]);
}
const PRIM = buildPrimitives();
function isqrtBig(v2, E) {
  const target = BigInt(v2) * 10n ** BigInt(2 * E);
  let r = BigInt(Math.round(Math.sqrt(v2) * Math.pow(10, E)));
  while (r * r > target) r--;
  while ((r + 1n) * (r + 1n) <= target) r++;
  return r;
}
const FLO = PRIM.map(v => isqrtBig(v[2], 12));
const PLO = [0n]; { let s = 0n; for (let i = 0; i < PRIM.length; i++) { s += FLO[i]; PLO.push(s); } }
function boundK(k, board) { return (BigInt(4 * (board - 1) * 408 - 239 * k) * 10n ** 12n) / 408n; }

// config
let BOARD, M, DOML2, EXTRA_K, EXTRA_CASES;
if (WHICH === 'n69k4') { BOARD = 69; M = 69; DOML2 = 80; EXTRA_K = 4; EXTRA_CASES = [[]]; }
else if (WHICH === 'k4' || WHICH === 'k3' || WHICH === 'k2') {
  BOARD = 68; M = 68; DOML2 = 116;
  EXTRA_K = Number(WHICH[1]); EXTRA_CASES = [[]];
} else if (WHICH === 't2unit') {
  BOARD = 68; M = 68; DOML2 = 116; EXTRA_K = 2;
  EXTRA_CASES = [[[1, 1, 0]]];
} else { console.error('unknown target ' + WHICH); process.exit(2); }

const CUT = PRIM.findIndex(v => v[2] > DOML2);
const DOM = PRIM.slice(0, CUT);
const DFLO = DOM.map(v => isqrtBig(v[2], 12));
const N_EL = DOM.length;

// angle machinery (published semantics)
function half(v) { return (v[1] > 0 || (v[1] === 0 && v[0] > 0)) ? 0 : 1; }
function angleCmp(p, q) {
  const hp = half(p), hq = half(q);
  if (hp !== hq) return hp - hq;
  const cr = p[0] * q[1] - p[1] * q[0];
  return cr > 0 ? -1 : (cr < 0 ? 1 : 0);
}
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
  const M30 = y1 * q2 - q1 * y2, M31 = x1 * q2 - q1 * x2, M32 = x1 * y2 - y1 * x2;
  for (let j = 0; j < n; j++) {
    if (j === 0 || j === j1 || j === j2) continue;
    const x = vx[j] - x0, y = vy[j] - y0;
    if (-x * M30 + y * M31 - (x * x + y * y) * M32 !== 0) return false;
  }
  return true;
}

function runCase(k, extras) {
  const bound = boundK(k, BOARD);
  let extraFlo = 0n, exX = 0, exY = 0;
  const pinned = new Set(extras.map(e => e[1] + ',' + e[2]));
  for (const [c, a, b] of extras) {
    const l2 = a * a + b * b;
    extraFlo += isqrtBig(l2, 12) + isqrtBig(c * c * l2, 12);
    exX += (c + 1) * a; exY += (c + 1) * b;
  }
  const effBound = bound - extraFlo;
  const freeIdx = [];
  for (let i = 0; i < N_EL; i++) if (!pinned.has(DOM[i][0] + ',' + DOM[i][1])) freeIdx.push(i);
  const nFree = freeIdx.length, need = M - extras.length;
  const fflo = freeIdx.map(i => Number(DFLO[i]));
  const fsuf = [];
  for (let i = 0; i <= nFree; i++) fsuf.push(new Float64Array(need + 2).fill(Infinity));
  for (let i = 0; i <= nFree; i++) fsuf[i][0] = 0;
  for (let i = nFree - 1; i >= 0; i--) {
    for (let c = 1; c <= need; c++) {
      const a = fsuf[i + 1][c - 1] === Infinity ? Infinity : fsuf[i + 1][c - 1] + fflo[i];
      const b = fsuf[i + 1][c];
      fsuf[i][c] = a < b ? a : b;
    }
  }
  // angle order over the whole domain (for polygon build)
  const angIdx = DOM.map((_, i) => i).sort((a, b) => angleCmp(DOM[a], DOM[b]));
  const angPin = new Map(); for (const [c, a, b] of extras) angPin.set(a + ',' + b, c);
  const pvx = new Int32Array(M + 2), pvy = new Int32Array(M + 2);
  const inF = new Uint8Array(N_EL);
  let enumerated = 0, closed = 0, cyc = 0;
  const t0 = Date.now();
  const chosen = [];
  function dfs(i, cnt, s, sx, sy) {
    if (cnt === need) {
      enumerated++;
      if (sx === 0 && sy === 0) {
        closed++;
        let x = 0, y = 0, nv = 0;
        for (const idx of angIdx) {
          let cx, cy;
          if (inF[idx]) { cx = DOM[idx][0]; cy = DOM[idx][1]; }
          else {
            const key = DOM[idx][0] + ',' + DOM[idx][1];
            if (angPin.has(key)) { const c = angPin.get(key); cx = (c + 1) * DOM[idx][0]; cy = (c + 1) * DOM[idx][1]; }
            else continue;
          }
          x += cx; y += cy; pvx[nv] = x; pvy[nv] = y; nv++;
        }
        if (x !== 0 || y !== 0) throw new Error('not closed');
        if (cyclicFast(pvx, pvy, nv)) cyc++;
      }
      return;
    }
    if (i >= nFree) return;
    const rem = need - cnt;
    if (s + fsuf[i][rem] > effBound) return;
    const fi = freeIdx[i];
    const ns = s + fflo[i];
    if (ns + fsuf[i + 1][rem - 1] <= effBound) {
      chosen.push(fi);
      inF[fi] = 1;
      dfs(i + 1, cnt + 1, ns, sx + DOM[fi][0], sy + DOM[fi][1]);
      inF[fi] = 0;
      chosen.pop();
    }
    dfs(i + 1, cnt, s, sx, sy);
  }
  dfs(0, 0, 0, exX, exY);
  return { k, extras, effBound: effBound.toString(), enumerated, closed, cyclic: cyc, ms: Date.now() - t0 };
}

console.log(`# n68_forward target=${WHICH} domain=${N_EL} M=${M} bound${EXTRA_K}=${boundK(EXTRA_K, BOARD)}`);
for (const extras of EXTRA_CASES) {
  const r = runCase(EXTRA_K, extras);
  console.log(`extras=${JSON.stringify(extras)} effBound=${r.effBound} enum=${r.enumerated} closed=${r.closed} cyclic=${r.cyclic} (${r.ms}ms)`);
}
