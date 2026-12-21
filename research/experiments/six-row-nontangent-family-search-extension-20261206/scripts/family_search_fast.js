// family_search_fast.js — fast complete search for non-tangent exactly-7 circle
// families on 6×m, by the two largest chords (t*, t') with row gap g in {1,2,3}
// (branch A, d* >= 9), plus an exhaustive small-d* pass (d* in [0,16], full
// k in [-8,8] window profile) that covers branch B, chord ties, and every family
// whose minimum-|d| occupied row has d* <= 16 (the only region where mirror-side
// rows d*+2k < 0 with |d*+2k| > d* can fall inside the 17-row profile window).
//
// Completeness (same reduction as K1726's family_search.js, restated):
//  - occupied board rows of a non-tangent 7-point circle are >= 4; for d* >= 9
//    all occupied board rows have distinct |d| on one side (a mirror row would
//    need 2(d*+2k) <= 10), the max chord t* sits at min |d| = d*, the 2nd chord
//    t' at |d*|+2g with g in {1,2,3} (proved: the two remaining occupied rows
//    lie at k in (g,5], so 2(g+2) <= 10), and further occupied rows at k<=5
//    with q(k) = t*^2 - 4k(d*+k) a positive perfect square.
//  - main pass: for t' < t* of the same parity, g=1 is always admissible
//    (same-parity squares differ by a multiple of 4), g=2 when 8 | t*^2-t'^2,
//    g=3 when 12 | t*^2-t'^2; branch A d* = (t*^2-t'^2)/(4g)-g.
//    A square at k in [1,g-1] contradicts t' being 2nd chord -> mislabeled
//    instance dropped (the family reappears under its true top-2 pair).
//  - hot path stays <= 4e10 (exact in IEEE doubles); accepted candidates are
//    promoted to BigInt for R and the exact-7 evaluation.
//
// NOTE (honest record): the first version used 32-bit shifts (diff>>2, diff>>3)
// which silently corrupt d* for diff >= 2^31 (t* > 46340); the published K1726
// fam4 crosscheck (R=505723158638933050, m0=98049) caught it. Fixed to /4, /8.
//
// usage: node family_search_fast.js Tstart Tend mList out.json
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
function extraSquares(tsq, d, g) {
  let c = 0;
  for (let k = g + 1; k <= 5; k++) {
    const q = tsq - 4 * k * (d + k);
    if (q < 1) continue;
    if (SQ64[q & 63] === 0) continue;
    if (isq(q) > 0) c++;
  }
  for (let k = 1; k < g; k++) {
    const q = tsq - 4 * k * (d + k);
    if (q < 1) continue;
    if (SQ64[q & 63] === 0) continue;
    if (isq(q) > 0) return -1;
  }
  return c;
}
function smallProfile(tsq, d) {
  const R = tsq + d * d, prof = [];
  for (let k = -8; k <= 8; k++) {
    const dd = d + 2 * k, q = R - dd * dd;
    if (q < 0) continue;
    const r = isq(q);
    if (r * r === q) prof.push({ k, t: r });
  }
  let any = false;
  for (let lo = -8; lo <= 3; lo++) {
    let occ = 0, tang = false;
    for (let k = lo; k < lo + 6; k++) {
      const p = prof.find((x) => x.k === k);
      if (p) { if (p.t === 0) tang = true; else occ++; }
    }
    if (occ >= 4 && !tang) any = true;
  }
  return any;
}
const a = parseInt(process.argv[2], 10), b = parseInt(process.argv[3], 10);
const mList = (process.argv[4] || '').split(',').filter(s => s).map(s => parseInt(s, 10));
const outPath = process.argv[5];
const t0 = Date.now();
const seen = new Set(), cands = [];
let pairs = 0, mainAdds = 0, hits = 0;
function record(ts, d) {
  const R = BigInt(ts) * BigInt(ts) + BigInt(d) * BigInt(d);
  for (let ys = 0; ys <= 5; ys++) for (const sgn of [1, -1]) {
    const bb = 2 * ys - sgn * d, key = R.toString() + ':' + bb;
    if (seen.has(key)) continue;
    seen.add(key);
    cands.push({ ts, d, R, b: bb });
  }
}
for (let ts = Math.max(3, a); ts <= b; ts++) {
  const tsq = ts * ts;
  for (let tp = ts - 2; tp >= 1; tp -= 2) {
    pairs++;
    const diff = tsq - tp * tp;
    let d = diff / 4 - 1;
    if (d >= 9) { mainAdds++; if (extraSquares(tsq, d, 1) >= 2) { hits++; record(ts, d); } }
    if (diff % 8 === 0) {
      d = diff / 8 - 2;
      if (d >= 9) { mainAdds++; if (extraSquares(tsq, d, 2) >= 2) { hits++; record(ts, d); } }
    }
    if (diff % 3 === 0) {
      d = diff / 12 - 3;
      if (d >= 9) { mainAdds++; if (extraSquares(tsq, d, 3) >= 2) { hits++; record(ts, d); } }
    }
  }
  for (let d = 0; d <= 16; d++) if (smallProfile(tsq, d)) { hits++; record(ts, d); }
}
// exact-7 evaluation. occ as Numbers (chords <= 2e5, always exact).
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
function countAt(occ, m) { // Number chords desc; occ may contain duplicates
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
  if (t1 !== t2) {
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
    if (firstM === null) {
      let keep = false; entry.spotCounts = {};
      for (const m of mList) { const cc = countAt(occ, m); entry.spotCounts[m] = cc; if (cc > 0) keep = true; }
      if (keep) out.push(entry);
    } else {
      entry.spotCounts = {};
      for (const m of mList) if (m >= m0) entry.spotCounts[m] = countAt(occ, m);
      out.push(entry);
    }
  } else {
    entry.tie = true; let firstM = null; const counts = {};
    for (let m = 11; m <= 64; m++) { const cc = countAt(occ, m); counts[m] = cc; if (cc > 0 && firstM === null) firstM = m; }
    if (firstM !== null) { entry.tieCounts = counts; entry.firstM = firstM; out.push(entry); }
  }
}
out.sort((x, y) => (x.R < y.R ? -1 : x.R > y.R ? 1 : x.b - y.b));
console.error(`t* in [${a},${b}] pairs=${pairs} mainAdds=${mainAdds} hits=${hits} cands=${cands.length} families=${out.length} time=${((Date.now() - t0) / 1000).toFixed(1)}s`);
if (outPath) require('fs').writeFileSync(outPath, JSON.stringify(out));
else console.log(JSON.stringify(out.map(f => [f.R, f.b, f.firstM ?? 'tie'])));
