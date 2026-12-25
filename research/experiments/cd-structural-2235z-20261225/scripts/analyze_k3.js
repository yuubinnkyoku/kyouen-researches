#!/usr/bin/env node
// analyze_k3.js — k=3 (6-point) c/d classes: exhaustiveness and closed forms.
//
// For a c/d class with exactly 3 mirror pairs (6 points, no fixed points):
// every 5-subset removes one point, so it is ALWAYS 2 full pairs + 1
// singleton. Hence:
//   (E1) ndiagMin(C) = ndPair(C)  (the 2-pair+singleton route is exhaustive)
//   (E2) ncut5 closed form:
//        type d (pairs (x_i, +-y_i)):   n-1 = max( X, Y + y2 ) where
//          X = range(x_1,x_2,x_3), Y = max(y_i), y2 = second-max(y_i)
//        type c (pairs (+-x_i, y_i)):  n-1 = max( X + x2, Yr ) where
//          X = max(x_i), x2 = second-max(x_i), Yr = range(y_1,y_2,y_3)
//        (the two are the same formula with x/y roles swapped)
// Both are checked against the census ncut5/ndiagMin on ALL k=3 c/d classes
// in the band. Deterministic. Usage: node analyze_k3.js odd|even
'use strict';
const fs = require('fs');

const MMAX = parseInt(process.env.MMAX || '4000000', 10);
const Q0MAX = parseInt(process.env.Q0MAX || '49', 10);
const MODE = process.argv[2] || 'odd';
const OUT = __dirname + '/../outputs';

function gcd3(a, b, c) {
  function g(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
  return g(g(a, b), c);
}
function buildBuckets(mmax) {
  const xs = [], ys = [], ss = [];
  const ymax = Math.floor(Math.sqrt(mmax));
  for (let x = 0; x <= ymax; x++) {
    const x2 = x * x;
    for (let y = x; y <= ymax; y++) {
      const s = x2 + y * y;
      if (s > mmax) break;
      xs.push(x); ys.push(y); ss.push(s);
    }
  }
  const N = ss.length;
  const cnt = new Int32Array(mmax + 1);
  for (let i = 0; i < N; i++) cnt[ss[i]]++;
  const start = new Int32Array(mmax + 2);
  for (let s = 0; s <= mmax; s++) start[s + 1] = start[s] + cnt[s];
  const pos = start.slice(0, mmax + 1);
  const bx = new Int32Array(N), by = new Int32Array(N);
  for (let i = 0; i < N; i++) { const s = ss[i]; const p = pos[s]++; bx[p] = xs[i]; by[p] = ys[i]; }
  return { start, bx, by, mmax };
}
function repsOf(B, M) {
  const out = [];
  for (let i = B.start[M]; i < B.start[M + 1]; i++) {
    const x = B.bx[i], y = B.by[i];
    if (x === 0) { out.push([0, y], [0, -y], [y, 0], [-y, 0]); }
    else if (y === 0) { out.push([x, 0], [-x, 0], [0, x], [0, -x]); }
    else if (x === y) { out.push([x, x], [x, -x], [-x, x], [-x, -x]); }
    else { out.push([x, y], [x, -y], [-x, y], [-x, -y], [y, x], [y, -x], [-y, x], [-y, -x]); }
  }
  return out;
}
function classesOf(reps, q0) {
  const map = new Map();
  for (const [x, y] of reps) {
    const kx = ((x % q0) + q0) % q0, ky = ((y % q0) + q0) % q0;
    const key = kx + ',' + ky;
    if (!map.has(key)) map.set(key, { rho: [kx, ky], reps: [] });
    map.get(key).reps.push([x, y]);
  }
  const res = [];
  for (const { rho, reps: rs } of map.values()) {
    if (gcd3(rho[0], rho[1], q0) !== 1) continue;
    const wx = (q0 - rho[0]) % q0, wy = (q0 - rho[1]) % q0;
    const pts = rs.map(([x, y]) => [(x + wx) / q0, (y + wy) / q0]);
    res.push({ rho, w0: [wx, wy], pts });
  }
  return res;
}
function spanOf(chosen) {
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (const p of chosen) { if (p[0] < minx) minx = p[0]; if (p[0] > maxx) maxx = p[0]; if (p[1] < miny) miny = p[1]; if (p[1] > maxy) maxy = p[1]; }
  return Math.max(maxx - minx, maxy - miny);
}
function warmSpan(pts) {
  let best = Infinity;
  const n = pts.length;
  for (const key of [0, 1]) {
    const s = pts.slice().sort((a, b) => a[key] - b[key]);
    for (let lo = 0; lo + 4 < n; lo++) {
      const w = spanOf(s.slice(lo, lo + 5));
      if (w < best) best = w;
    }
  }
  return best;
}
function ncut5(pts) {
  if (pts.length < 5) return Infinity;
  const n = pts.length;
  let best = warmSpan(pts) + 1;
  const byX = pts.slice().sort((a, b) => a[0] - b[0]);
  for (let lo = 0; lo < n; lo++) {
    if (n - lo < 5) break;
    let hi = lo;
    while (hi < n && byX[hi][0] - byX[lo][0] <= best - 1) hi++;
    const win = byX.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    const chosen = [];
    (function rec(start) {
      if (chosen.length === 5) { const s = spanOf(chosen) + 1; if (s < best) best = s; return; }
      if (m - start < 5 - chosen.length) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        if (chosen.length > 0) {
          const w = spanOf(chosen.concat([p]));
          if (w + 1 >= best) continue;
        }
        chosen.push(p); rec(i + 1); chosen.pop();
      }
    })(0);
  }
  return best;
}
function uvSpan(chosen) {
  let minu = Infinity, maxu = -Infinity, minv = Infinity, maxv = -Infinity;
  for (const p of chosen) { if (p[0] < minu) minu = p[0]; if (p[0] > maxu) maxu = p[0]; if (p[1] < minv) minv = p[1]; if (p[1] > maxv) maxv = p[1]; }
  return Math.max(maxu - minu, maxv - minv);
}
function warmNdiag(pts) {
  let best = Infinity;
  const uv = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  const n = uv.length;
  for (const key of [0, 1]) {
    const s = uv.slice().sort((a, b) => a[key] - b[key]);
    for (let lo = 0; lo + 4 < n; lo++) {
      const w = uvSpan(s.slice(lo, lo + 5));
      if (w < best) best = w;
    }
  }
  return best;
}
function ndiagMin(pts) {
  if (pts.length < 5) return Infinity;
  const n = pts.length;
  let best = warmNdiag(pts);
  const uv = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  const byU = uv.slice().sort((a, b) => a[0] - b[0]);
  for (let lo = 0; lo < n; lo++) {
    if (n - lo < 5) break;
    let hi = lo;
    while (hi < n && byU[hi][0] - byU[lo][0] <= best) hi++;
    const win = byU.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    const chosen = [];
    (function rec(start) {
      if (chosen.length === 5) { const s = uvSpan(chosen); if (s < best) best = s; return; }
      if (m - start < 5 - chosen.length) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        if (chosen.length > 0) {
          const w = uvSpan(chosen.concat([p]));
          if (w >= best) continue;
        }
        chosen.push(p); rec(i + 1); chosen.pop();
      }
    })(0);
  }
  return best;
}
function symTypes(w0, q0) {
  const t = [];
  if (((w0[0] + w0[1]) % q0 + q0) % q0 === 0) t.push('a');
  if (((w0[0] - w0[1]) % q0 + q0) % q0 === 0) t.push('b');
  if (w0[0] % q0 === 0) t.push('c');
  if (w0[1] % q0 === 0) t.push('d');
  return t;
}

function main() {
  const t0 = Date.now();
  const B = buildBuckets(MMAX);
  let k3 = 0, e1fail = 0, e2fail = 0, slackViol = 0;
  const failRec = [];
  for (let q0 = 3; q0 <= Q0MAX; q0 += 2) {
    for (let M = MODE === 'odd' ? 5 : 2; M <= MMAX; M += (MODE === 'odd' ? 4 : 2)) {
      const reps = repsOf(B, M);
      if (reps.length < 5) continue;
      for (const cl of classesOf(reps, q0)) {
        const types = symTypes(cl.w0, q0);
        const cd = types.filter(t => t === 'c' || t === 'd');
        if (!cd.length) continue;
        if (cl.pts.length !== 6) continue;
        let done = false;
        for (const type of cd) {
        const prs = [];
        let bad = false;
        for (const [x, y] of cl.pts) {
          if (type === 'c') { if (x === 0) { bad = true; break; } if (x > 0) prs.push([x, y]); }
          else { if (y === 0) { bad = true; break; } if (y > 0) prs.push([x, y]); }
        }
        if (bad || prs.length !== 3) continue;
        done = true;
        if (prs.length !== 3) { failRec.push({ M, q0, w0: cl.w0, type, what: 'paircount', prs }); continue; }
        const n = ncut5(cl.pts);
        const nd = ndiagMin(cl.pts);
        // (E2) closed form for n-1
        let predSpan;
        if (type === 'd') {
          const xs = prs.map(p => p[0]), ys = prs.map(p => p[1]);
          const X = Math.max(...xs) - Math.min(...xs);
          const Y = Math.max(...ys);
          const y2 = ys.slice().sort((a, b) => b - a)[1];
          predSpan = Math.max(X, Y + y2);
        } else {
          const xs = prs.map(p => p[0]), ys = prs.map(p => p[1]);
          const X = Math.max(...xs);
          const x2 = xs.slice().sort((a, b) => b - a)[1];
          const Yr = Math.max(...ys) - Math.min(...ys);
          predSpan = Math.max(X + x2, Yr);
        }
        if (predSpan + 1 !== n) { e2fail++; if (failRec.length < 20) failRec.push({ M, q0, w0: cl.w0, type, what: 'E2', n, pred: predSpan + 1 }); }
        // (E1) nd == ndPair (brute force over the 3 singleton choices)
        const iv = prs.map(p => {
          const [x, y] = p;
          let u1, u2;
          if (type === 'c') { u1 = x - y; u2 = -x - y; } else { u1 = x - y; u2 = x + y; }
          return [Math.min(u1, u2), Math.max(u1, u2)];
        });
        let ndPair = Infinity;
        for (let m = 0; m < 3; m++) {
          const [i, j] = [0, 1, 2].filter(t => t !== m);
          const A = [iv[i][0], iv[i][1], iv[j][0], iv[j][1]];
          const lo = Math.min(...A), hi = Math.max(...A);
          const a = iv[m][0], b = iv[m][1];
          const v1 = Math.max(hi, a) - Math.min(lo, a);
          const v2 = Math.max(hi, b) - Math.min(lo, b);
          const mx = Math.max(v1, v2);
          if (mx < ndPair) ndPair = mx;
        }
        if (ndPair !== nd) { e1fail++; if (failRec.length < 20) failRec.push({ M, q0, w0: cl.w0, type, what: 'E1', nd, ndPair }); }
        if (nd > 2 * n - 8) slackViol++;  // Lemma CD violation (should be 0)
        }
        if (!done) { if (failRec.length < 40) failRec.push({ M, q0, w0: cl.w0, types, what: 'notype' }); continue; }
        k3++;
      }
    }
  }
  const res = { mode: MODE, MMAX, Q0MAX, k3classes: k3, e1fail, e2fail, lemmaCDviol: slackViol, elapsedSec: ((Date.now() - t0) / 1000) | 0 };
  fs.writeFileSync(OUT + `/k3-summary-${MODE}.json`, JSON.stringify(res, null, 1));
  if (failRec.length) fs.writeFileSync(OUT + `/k3-fail-${MODE}.jsonl`, failRec.map(r => JSON.stringify(r)).join('\n') + '\n');
  console.log(JSON.stringify(res));
}
main();