'use strict'; // q012_hunt.js — failure hunt on the UNEXPLORED denominators q0 in {1,2},
// all types, M in (MMIN, MMAX]. Same enumeration and definitions as strict_two_hunt.js
// (published 0945z/0720z kits), extended with the witness-window criterion check
// (witness_window.js logic) and per-failure window structure recording.
// A class is (q0, M, w0): integer points p with |q0*p - w0|^2 = M, i.e. lattice points
// z on x^2+y^2=M with z === -w0 (mod q0), p = (z+w0)/q0. Requires >= 5 points.
// failure <=> ncut5 === ndiagMin + 1  <=>  W === D (K2615).
const fs = require('fs');
const path = require('path');

const MMIN = parseInt(process.env.MMIN || '0', 10);
const MMAX = parseInt(process.env.MMAX || '1000000', 10);
const Q0S = [1, 2];

const SPF = new Int32Array(MMAX + 1);
for (let i = 2; i <= MMAX; i++) { if (SPF[i] === 0) { for (let j = i; j <= MMAX; j += i) if (SPF[j] === 0) SPF[j] = i; } }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function gcd3(a, b, q) { return gcd(gcd(Math.abs(a), Math.abs(b)), q); }
function r2(M) {
  let m = M, prod = 1;
  while (m > 1) { const p = SPF[m]; let e = 0; while (m % p === 0) { m /= p; e++; }
    if (p % 4 === 3) { if (e % 2 === 1) return 0; } else if (p % 4 === 1) prod *= (e + 1); }
  return 4 * prod;
}
const ISQ = new Int32Array(MMAX + 1).fill(-1);
for (let i = 0; i * i <= MMAX; i++) ISQ[i * i] = i;
function repsOf(M) {
  const out = [];
  for (let x = 0; x * x <= M; x++) { const s = M - x * x; const y = ISQ[s]; if (y < 0) continue;
    if (x === 0) { if (y === 0) out.push([0, 0]); else out.push([0, y], [0, -y]); }
    else if (y === 0) out.push([x, 0], [-x, 0]);
    else if (x === y) out.push([x, x], [x, -x], [-x, x], [-x, -x]);
    else out.push([x, y], [x, -y], [-x, y], [-x, -y]); }
  return out;
}
const W0 = new Map();
function w0List(q0) {
  if (W0.has(q0)) return W0.get(q0);
  const byRes = Array.from({ length: q0 }, () => []);
  for (let a = 0; a < q0; a++) for (let b = 0; b < q0; b++)
    if (gcd3(a, b, q0) === 1) byRes[(a * a + b * b) % q0].push([a, b]);
  W0.set(q0, byRes); return byRes;
}
function modq(v, q) { return ((v % q) + q) % q; }
function typeOf(w0, q0) {
  const a = w0[0], b = w0[1]; const t = [];
  if ((a + b) % q0 === 0) t.push('a');
  if (a === b) t.push('b');
  if (a === 0) t.push('c');
  if (b === 0) t.push('d');
  return t.length ? t[0] : 'asym';
}
function minWindow5(pts) {
  const n = pts.length; if (n < 5) return null;
  const px = pts.slice().sort((p, r) => p[0] - r[0] || p[1] - r[1]);
  const xs = new Array(n); for (let i = 0; i < n; i++) xs[i] = px[i][0];
  let ymin = Infinity, ymax = -Infinity;
  for (const p of pts) { if (p[1] < ymin) ymin = p[1]; if (p[1] > ymax) ymax = p[1]; }
  let lo = 0, hi = Math.max(xs[n - 1] - xs[0], ymax - ymin);
  const ys = new Array(n);
  const check = (w) => {
    let j = 0;
    for (let i = 0; i < n; i++) {
      if (j < i) j = i;
      while (j + 1 < n && xs[j + 1] <= xs[i] + w) j++;
      const k = j - i + 1;
      if (k >= 5) {
        let m = 0;
        for (let t = i; t <= j; t++) ys[m++] = px[t][1];
        const s = ys.slice(0, m).sort((x, y) => x - y);
        for (let t = 0; t + 4 < m; t++) if (s[t + 4] - s[t] <= w) return true;
      }
    }
    return false;
  };
  while (lo < hi) { const mid = (lo + hi) >> 1; if (check(mid)) hi = mid; else lo = mid + 1; }
  return lo;
}
function ncut5Of(pts) { const w = minWindow5(pts); return w === null ? null : w + 1; }
function ndiagMinOf(pts) { return minWindow5(pts.map(p => [p[0] - p[1], p[0] + p[1]])); }
// witness chords (witness_window.js logic, integer-exact doubled window test)
function witnessChords(pts, W) {
  const n = pts.length, chords = [];
  const byY = new Map();
  for (let i = 0; i < n; i++) { const y = pts[i][1]; if (!byY.has(y)) byY.set(y, []); byY.get(y).push(i); }
  for (const [y, idxs] of byY) {
    for (let a = 0; a < idxs.length; a++) for (let b = a + 1; b < idxs.length; b++) {
      const i = idxs[a], j = idxs[b];
      const w2 = Math.abs(pts[i][0] - pts[j][0]);
      if (w2 === 0 || w2 !== W) continue;
      const sx = pts[i][0] + pts[j][0];
      const win = [];
      for (let k = 0; k < n; k++)
        if (Math.abs(2 * pts[k][0] - sx) + 2 * Math.abs(pts[k][1] - y) <= w2) win.push(pts[k]);
      if (win.length >= 5) chords.push({ orient: 'h', x1: pts[i][0], x2: pts[j][0], y, b: w2 / 2, cnt: win.length, win });
    }
  }
  const byX = new Map();
  for (let i = 0; i < n; i++) { const x = pts[i][0]; if (!byX.has(x)) byX.set(x, []); byX.get(x).push(i); }
  for (const [x, idxs] of byX) {
    for (let a = 0; a < idxs.length; a++) for (let b = a + 1; b < idxs.length; b++) {
      const i = idxs[a], j = idxs[b];
      const w2 = Math.abs(pts[i][1] - pts[j][1]);
      if (w2 === 0 || w2 !== W) continue;
      const sy = pts[i][1] + pts[j][1];
      const win = [];
      for (let k = 0; k < n; k++)
        if (2 * Math.abs(pts[k][0] - x) + Math.abs(2 * pts[k][1] - sy) <= w2) win.push(pts[k]);
      if (win.length >= 5) chords.push({ orient: 'v', x, y1: pts[i][1], y2: pts[j][1], b: w2 / 2, cnt: win.length, win });
    }
  }
  return chords;
}
// window structure: for a horizontal window with chord (x1,y),(x2,y), midpoint mx=(x1+x2)/2:
// classify window points: chord(2) + axisFixed (x === mx, i.e. on the mirror axis when class
// is x-mirror type c with mx=0... we record generic: points with x === mx) + pairs mirrored
// about x = mx. For vertical chords transpose.
function winStructure(chord, orient) {
  // returns {chord:2, axis:count, pairs:count, singles:count} relative to the chord's mirror axis
  const mx = orient === 'h' ? (chord.x1 + chord.x2) / 2 : chord.x;
  const my = orient === 'h' ? chord.y : (chord.y1 + chord.y2) / 2;
  const win = chord.win;
  let axis = 0; const seen = new Map();
  // count points on the axis (x === mx for h-chord: the perpendicular mirror axis through
  // the chord midpoint; for type c classes with chord centered, this is the class mirror axis)
  for (const p of win) {
    const onAxis = orient === 'h' ? (p[0] === mx) : (p[1] === my);
    if (onAxis) axis++;
  }
  // mirror pairs about the axis: (mx + d, y), (mx - d, y) for h
  const key = (p) => orient === 'h' ? (p[1] + ':' + Math.abs(p[0] - mx)) : (p[0] + ':' + Math.abs(p[1] - my));
  const cnt = new Map();
  for (const p of win) { const k = key(p); cnt.set(k, (cnt.get(k) || 0) + 1); }
  let pairs = 0, singles = 0;
  for (const [k, c] of cnt) {
    const onAxis = orient === 'h' ? k.startsWith(k.split(':')[0]) : false; // not used; recompute below
  }
  // recompute cleanly: group by (other-coordinate, |delta|); axis points have delta 0
  const grp = new Map();
  for (const p of win) {
    const d = orient === 'h' ? Math.abs(p[0] - mx) : Math.abs(p[1] - my);
    const o = orient === 'h' ? p[1] : p[0];
    const k = o + ':' + d;
    grp.set(k, (grp.get(k) || 0) + 1);
  }
  for (const [k, c] of grp) {
    const d = parseInt(k.split(':')[1], 10);
    if (d === 0) continue; // axis points counted separately
    if (c === 2) pairs++; else singles += c;
  }
  const chordPts = 2;
  return { total: win.length, chord: chordPts, axis, pairs, singles };
}

const t0 = Date.now();
let classes = 0, byType = {}, byQ0 = { 1: 0, 2: 0 }, skippedR2 = 0;
let fails = 0, critTrue = 0, mismatches = 0;
const mismatchList = [];
const failureList = [];
for (let M = MMIN + 1; M <= MMAX; M++) {
  if (M % 4 === 3) continue;
  const rr = r2(M);
  if (rr === 0) continue;
  if (rr < 8) { skippedR2++; continue; } // class size <= r2(M) < 5 impossible (r2 = 4 mod 8)
  const R = repsOf(M);
  for (const q0 of Q0S) {
    const res = M % q0;
    const byRes = w0List(q0)[res];
    if (byRes.length === 0) continue;
    const buckets = new Map();
    for (const z of R) { const key = modq(z[0], q0) * q0 + modq(z[1], q0); if (!buckets.has(key)) buckets.set(key, []); buckets.get(key).push(z); }
    for (const w0 of byRes) {
      const zs = buckets.get(modq(-w0[0], q0) * q0 + modq(-w0[1], q0));
      if (!zs || zs.length < 5) continue;
      const pts = zs.map(z => [(z[0] + w0[0]) / q0, (z[1] + w0[1]) / q0]);
      const n = ncut5Of(pts), d = ndiagMinOf(pts);
      classes++; byQ0[q0]++; const t = typeOf(w0, q0); byType[t] = (byType[t] || 0) + 1;
      const f = n === d + 1;
      if (f) fails++;
      const W = n - 1;
      const chords = witnessChords(pts, W);
      const crit = chords.length > 0;
      if (crit) critTrue++;
      if (crit !== f) { mismatches++; if (mismatchList.length < 50) mismatchList.push({ q0, M, w0, n, d, W }); }
      if (f) {
        const rec = { q0, M, w0: w0.slice(), size: pts.length, n, d, W, type: t,
          isSquare: ISQ[M] >= 0, m: ISQ[M] >= 0 ? ISQ[M] : null, r: d / (n - 1),
          chords: chords.map(c => { const s = winStructure(c, c.orient); 
            return { orient: c.orient, ...(c.orient === 'h' ? { x1: c.x1, x2: c.x2, y: c.y } : { x: c.x, y1: c.y1, y2: c.y2 }), b: c.b, cnt: c.cnt, struct: s, win: c.win }; }) };
        failureList.push(rec);
      }
    }
  }
}
const out = { meta: { script: 'q012_hunt.js', MMIN, MMAX, q0s: Q0S, elapsedMs: null },
  classes, byQ0, byType, skippedR2, failures: fails, criterionTrue: critTrue, mismatches, mismatchList,
  failureCount: failureList.length, failureList };
out.meta.elapsedMs = Date.now() - t0;
fs.writeFileSync(path.join(process.env.OUTDIR || __dirname, `outputs-q012-${MMIN}-${MMAX}.json`), JSON.stringify(out, null, 1));
console.log(`M in (${MMIN},${MMAX}] classes=${classes} q1=${byQ0[1]} q2=${byQ0[2]} failures=${fails} critTrue=${critTrue} mismatches=${mismatches} elapsed=${out.meta.elapsedMs}ms`);
