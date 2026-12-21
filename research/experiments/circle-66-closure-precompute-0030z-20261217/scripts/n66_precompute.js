#!/usr/bin/env node
'use strict';
// n66_precompute.js — feasibility constants for the NEXT closures:
//   n=66: m=67 on board 66 (maxCircle(66) <= 66 candidate)
//   n=65: m=66 on board 65 (road ahead)
// Reuses the exact arithmetic of the published n67_closure.js (0030z kit):
//   boundK(k, board, E) = (4(board-1)*408 - 239k)/408   [CHOP lemma budget]
//   PLO12[m] = prefix minima of flo12 over PRIM (min-perimeter constants)
//   window_k = BUD_k(board) - P(m);  window < flo12(1)=1  => all-t=1 only.
// Deterministic; no clocks/randomness.

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function buildPrimitives(R) {
  const prim = [];
  for (let a = -R; a <= R; a++) for (let b = -R; b <= R; b++) {
    if (a === 0 && b === 0) continue;
    if (gcd(Math.abs(a), Math.abs(b)) === 1) prim.push([a, b, a * a + b * b]);
  }
  prim.sort((p, q) => p[2] - q[2] || p[0] - q[0] || p[1] - q[1]); // ASC (PLO12 = sum of m smallest flo12)
  return prim;
}
const PRIM = buildPrimitives(14); // covers len^2 <= 196
function isqrtBig(v2, E) {
  const target = BigInt(v2) * 10n ** BigInt(2 * E);
  let r = BigInt(Math.round(Math.sqrt(v2) * Math.pow(10, E)));
  while (r * r > target) r--;
  while ((r + 1n) * (r + 1n) <= target) r++;
  return r;
}
const FLO12 = PRIM.map(v => isqrtBig(v[2], 12));
const PLO12 = [0n]; { let s = 0n; for (let i = 0; i < PRIM.length; i++) { s += FLO12[i]; PLO12.push(s); } }
function boundK(k, board, E) { return (BigInt(4 * (board - 1) * 408 - 239 * k) * 10n ** BigInt(E)) / 408n; }
function domainUpto(l2max) { const cut = PRIM.findIndex(v => v[2] <= l2max); return PRIM.slice(0, cut === -1 ? PRIM.length : cut); }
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
  return [...seen];
}

// sanity anchors against the published 0030z derive output
const A = {
  P66: PLO12[66].toString(), P67: PLO12[67].toString(), P68: PLO12[68].toString(), P69: PLO12[69].toString(),
  bud2_67: boundK(2, 67, 12).toString(),
  lmaxA: (boundK(2, 67, 12) - PLO12[67]).toString(), // expect 6789226562738
  lmaxB: (boundK(2, 67, 12) - PLO12[66]).toString(), // expect 12620178457583
};
const okA = A.lmaxA === '6789226562738' && A.lmaxB === '12620178457583';

function closureConstants(board, m) {
  const out = { board, m };
  out.windows = {};
  for (const k of [4, 3, 2]) out.windows[k] = (boundK(k, board, 12) - PLO12[m]).toString();
  out.k4_infeasible = PLO12[m] > boundK(4, board, 12);
  const lmax = boundK(2, board, 12) - PLO12[m - 1];
  out.lmax = lmax.toString();
  // domain: all primitives with flo12(l2) <= lmax, from the SHORT side (ascending)
  const domAsc = [];
  { const asc = []; for (const v of PRIM) asc.push(v); asc.sort((p, q) => p[2] - q[2] || p[0] - q[0] || p[1] - q[1]);
    for (const v of asc) { if (isqrtBig(v[2], 12) <= lmax) domAsc.push(v); else break; } }
  out.domainSize = domAsc.length;
  out.domainL2max = domAsc.length ? domAsc[domAsc.length - 1][2] : 0;
  // boundary cleanliness: no primitive strictly between domainL2max and the next flo12 crossing
  let nextL2 = out.domainL2max + 1;
  while (nextL2 <= 196 && isqrtBig(nextL2, 12) <= lmax) nextL2++;
  out.boundaryClean = !PRIM.some(v => v[2] > out.domainL2max && v[2] < nextL2);
  out.nextL2 = nextL2;
  // m+1 exclusion margin (P(m+1) - BUD_2(board) > 0 => circles of m+1 points excluded)
  out.mPlusOne_margin = (PLO12[m + 1] - boundK(2, board, 12)).toString();
  // t-structure counts per k (only if window >= flo12(1))
  out.tStructures = {};
  for (const k of [4, 3, 2]) {
    const w = boundK(k, board, 12) - PLO12[m];
    if (w < isqrtBig(1, 12)) { out.tStructures[k] = { count: 0, list: [] }; continue; }
    const list = tStructures(w, domAsc, 12);
    out.tStructures[k] = { count: list.length, list };
  }
  return out;
}

const n66 = closureConstants(66, 67);
const n65 = closureConstants(65, 66);
console.log(JSON.stringify({ anchors: A, anchorOk: okA, n66, n65 }, null, 1));
