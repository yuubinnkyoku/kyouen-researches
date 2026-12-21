// family_search_relaxed.js — INDEPENDENT complete family search for
// non-tangent exactly-7 circles on 6×m that does NOT use the g<=3 lemma, the
// "second chord" labelling, or the branch-A restriction:
//  - for every same-parity chord pair (ts >= tp, tp >= 1) and every row gap
//    g in {1..8} (a board's d-span is 10, so any two occupied rows are within
//    k <= 5; g <= 8 is a complete relaxation), branch A (d = h-g, h = diff/4g),
//    branch B (d = g-h, 0 < h <= g) and the tie (d = g) are all enumerated;
//  - the full 17-row profile (k in [-8,8], spanning more than the board's
//    d-range 10) is tested with the reference window rule (>= 4 positive
//    chord rows inside some 6-row window, no tangent row in it);
//  - duplicates by (R,b) are removed, and the same BigInt exact-7 evaluation
//    as family_search_fast.js produces the family list.
// All hot-path values stay <= ~4e10 (exact doubles).
// usage: node family_search_relaxed.js T out.json
'use strict';
const SQ64 = new Uint8Array(64);
for (let i = 0; i < 64; i++) SQ64[(i * i) & 63] = 1;
function isq(n) {
  if (n < 0) return -1;
  let r = Math.round(Math.sqrt(n));
  while (r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r * r === n ? r : -1;
}
function bisqrt(n) {
  if (n < 0n) throw new Error('neg');
  if (n < 2n) return n;
  let x = BigInt(Math.floor(Math.sqrt(Number(n)))) + 1n;
  let y = (x + n / x) >> 1n;
  while (y < x) { x = y; y = (x + n / x) >> 1n; }
  return x;
}
const CH = new Int32Array(17); // chord at k = idx-8, -1 if not a (nonneg-square) row
function profileOK(tsq, d) {
  for (let i = 0; i < 17; i++) CH[i] = -1;
  for (let k = -8; k <= 8; k++) {
    const q = tsq - 4 * k * (d + k);
    if (q < 0) continue;
    if (SQ64[q & 63] === 0) continue;
    const r = isq(q);
    if (r >= 0) CH[k + 8] = r;
  }
  for (let lo = 0; lo <= 11; lo++) {
    let occ = 0, tang = false;
    for (let i = lo; i < lo + 6; i++) {
      const t = CH[i];
      if (t >= 0) { if (t === 0) tang = true; else occ++; }
    }
    if (occ >= 4 && !tang) return true;
  }
  return false;
}
const T = parseInt(process.argv[2], 10);
const TS0 = process.argv[4] ? parseInt(process.argv[4], 10) : 3;
const outPath = process.argv[3];
const t0 = Date.now();
const seen = new Set(), cands = [];
let pairs = 0, adds = 0;
function record(ts, d) {
  const R = BigInt(ts) * BigInt(ts) + BigInt(d) * BigInt(d);
  for (let ys = 0; ys <= 5; ys++) for (const sgn of [1, -1]) {
    const bb = 2 * ys - sgn * d, key = R.toString() + ':' + bb;
    if (seen.has(key)) continue;
    seen.add(key);
    cands.push({ ts, d, R, b: bb });
  }
}
for (let ts = TS0; ts <= T; ts++) {
  const tsq = ts * ts;
  for (let tp = ts; tp >= 1; tp -= 2) {
    pairs++;
    const diff = tsq - tp * tp;
    if (diff === 0) { for (let g = 1; g <= 8; g++) { adds++; if (profileOK(tsq, g)) record(ts, g); } continue; }
    for (let g = 1; g <= 8; g++) {
      const q4g = 4 * g;
      if (diff % q4g !== 0) continue;
      const h = diff / q4g;
      if (h >= g) { adds++; const d = h - g; if (profileOK(tsq, d)) record(ts, d); }
      if (h > 0 && h <= g) { adds++; const d = g - h; if (profileOK(tsq, d)) record(ts, d); }
    }
  }
}
function evalFamily(R, b) {
  const t = new Array(6).fill(null); let tangent = false;
  for (let y = 0; y < 6; y++) {
    const dd = BigInt(2 * y - b), q = R - dd * dd;
    if (q >= 0n) { const r = bisqrt(q); if (r * r === q) { t[y] = Number(r); if (r === 0n) tangent = true; } }
  }
  if (tangent) return null;
  const occ = [];
  for (let y = 0; y < 6; y++) if (t[y] !== null && t[y] > 0) occ.push(t[y]);
  if (occ.length < 4) return null;
  occ.sort((x, y) => y - x);
  return occ;
}
function countAt(occ, m) {
  const S = 2 * (m - 1), n = occ.length; let c = 0;
  for (let s = 0; s <= S; s++) {
    let N = 0; const sp = s & 1;
    for (let i = 0; i < n; i++) {
      const tt = occ[i];
      if ((tt & 1) === sp) { if (tt <= s) N++; if (tt <= S - s) N++; }
    }
    if (N === 7) c++;
  }
  return c;
}
const out = [];
for (const c of cands) {
  const occ = evalFamily(c.R, c.b);
  if (!occ) continue;
  const entry = { R: c.R.toString(), b: c.b, tstar: c.ts, dstar: c.d, occ };
  const t1 = occ[0], t2 = occ[1];
  if (t1 === t2) {
    let firstM = null;
    for (let m = 11; m <= 64; m++) if (countAt(occ, m) > 0) { firstM = m; break; }
    if (firstM !== null) { entry.tie = true; entry.firstM = firstM; out.push(entry); }
    continue;
  }
  const w = (t1 - t2) / 2, m0 = (t1 + t2) / 2 + 1;
  entry.t1 = t1; entry.t2 = t2; entry.w = w; entry.m0 = m0;
  const ms = [m0 - 1, m0, m0 + w - 1, m0 + w, m0 + w + 1];
  const counts = {}; let firstM = null;
  for (const m of ms) {
    if (m < 11) continue;
    const cc = countAt(occ, m);
    counts[m] = cc;
    if (cc > 0 && firstM === null) firstM = m;
  }
  entry.formulaCounts = counts; entry.firstM = firstM;
  if (firstM !== null) out.push(entry);
}
out.sort((x, y) => (x.R < y.R ? -1 : x.R > y.R ? 1 : x.b - y.b));
console.error(`T=${T} pairs=${pairs} adds=${adds} cands=${cands.length} families=${out.length} time=${((Date.now() - t0) / 1000).toFixed(1)}s`);
require('fs').writeFileSync(outPath, JSON.stringify(out));
