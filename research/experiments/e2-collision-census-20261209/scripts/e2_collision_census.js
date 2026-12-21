// e2_collision_census.js — complete same-w collision census over the K1947 668-point census.
// s11 lane, 2026-12-09. Extends K1953's necessity-direction check from the 6 min-row groups to
// ALL census points: every same-w multi-branch collision is enumerated and tested against
//   (i)  the quartet condition Q: a1*d2^2 - 9*b1*n2^2 = 72 (K1953 Thm A, reduced centers),
//   (ii) the pullback / Phi-image structure (K1953 pullback pair, K1948 Phi same-field pairs),
//   (iii) the 5-point-circle structure (same-(d1,d2) groups = two x=3 values of one circle).
// Inputs (byte-pinned in S0):
//   branches_110.txt      — K1947 branch table (49 neg + 61 pos rows, min rows, #pts)
//   e2_w_census_span16m.log — K1947 census: 668 lines "(d1,d2,r,span)".
//     w = d1 - d2; span = max(0,d1,d2,r) - min(0,d1,d2,r); each line is a 4-point circle
//     (0,0),(1,d1),(2,d2),(3,r) (Dfun(d1,d2,r) = 0), with exclusions d1=d2&r=0, d2=2d1&r=3d1.
//     W = 33,073,696, R = 44,000,000; span <= 16,536,848 complete (K1945 T9).
// Determinism: no timestamps, fixed iteration order, BigInt only. Run twice, byte-compare.
'use strict';
const fs = require('fs');
const path = require('path');
const B = BigInt;

// ---------- arithmetic helpers ----------
function isqrt(n) {
  if (n < 0n) throw new Error('isqrt of negative');
  if (n < 2n) return n;
  let x = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
  while (true) { const y = (x + n / x) >> 1n; if (y >= x) break; x = y; }
  return x;
}
function isSquare(n) { if (n < 0n) return null; const s = isqrt(n); return s * s === n ? s : null; }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function abs(x) { return x < 0n ? -x : x; }
function sign(x) { return x < 0n ? -1 : x > 0n ? 1 : 0; }

// sha256 / fnv1a-64 — verbatim from partner_sweep.js (cross-checked against coreutils sha256sum).
function rotr(x, n) { return (x >>> n) | (x << (32 - n)); }
const K = [
  0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
  0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
  0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
  0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
  0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
  0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
  0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
  0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
function sha256hex(s) {
  const H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
  const bytes = [];
  for (let i = 0; i < s.length; i++) {
    const c = s.charCodeAt(i);
    if (c < 0x80) bytes.push(c);
    else if (c < 0x800) { bytes.push(0xC0 | (c >> 6), 0x80 | (c & 63)); }
    else if (c < 0x10000) { bytes.push(0xE0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63)); }
    else { bytes.push(0xF0 | (c >> 18), 0x80 | ((c >> 12) & 63), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63)); }
  }
  const bitLen = bytes.length * 8;
  bytes.push(0x80);
  while (bytes.length % 64 !== 56) bytes.push(0);
  bytes.push(0, 0, 0, 0, (bitLen >>> 24) & 255, (bitLen >>> 16) & 255, (bitLen >>> 8) & 255, bitLen & 255);
  const w = new Array(64);
  for (let off = 0; off < bytes.length; off += 64) {
    for (let i = 0; i < 16; i++)
      w[i] = (bytes[off + 4 * i] << 24) | (bytes[off + 4 * i + 1] << 16) | (bytes[off + 4 * i + 2] << 8) | bytes[off + 4 * i + 3];
    for (let i = 16; i < 64; i++) {
      const s0 = rotr(w[i - 15], 7) ^ rotr(w[i - 15], 18) ^ (w[i - 15] >>> 3);
      const s1 = rotr(w[i - 2], 17) ^ rotr(w[i - 2], 19) ^ (w[i - 2] >>> 10);
      w[i] = (w[i - 16] + s0 + w[i - 7] + s1) | 0;
    }
    let a = H[0], b = H[1], c = H[2], d = H[3], e = H[4], f = H[5], g = H[6], h = H[7];
    for (let i = 0; i < 64; i++) {
      const S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
      const ch = (e & f) ^ (~e & g);
      const t1 = (h + S1 + ch + K[i] + w[i]) | 0;
      const S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
      const mj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + mj) | 0;
      h = g; g = f; f = e; e = (d + t1) | 0; d = c; c = b; b = a; a = (t1 + t2) | 0;
    }
    H[0] = (H[0] + a) | 0; H[1] = (H[1] + b) | 0; H[2] = (H[2] + c) | 0; H[3] = (H[3] + d) | 0;
    H[4] = (H[4] + e) | 0; H[5] = (H[5] + f) | 0; H[6] = (H[6] + g) | 0; H[7] = (H[7] + h) | 0;
  }
  return H.map(x => (x >>> 0).toString(16).padStart(8, '0')).join('');
}
function fnv1a64(s) {
  let h = 0xcbf29ce484222325n;
  for (let i = 0; i < s.length; i++) { h ^= BigInt(s.charCodeAt(i)); h = (h * 0x100000001b3n) & 0xffffffffffffffffn; }
  return h.toString(16).padStart(16, '0');
}
const sha256file = f => sha256hex(fs.readFileSync(f, 'utf8'));
const fnvfile = f => fnv1a64(fs.readFileSync(f, 'utf8'));

// ---------- branch algebra (K1947 / K1948 / K1951 / K1953 conventions) ----------
// neg branch: centers (p,q), reduced (n,d) = ((p-q)/g, (p+q)/g), d > 3n, a = d^2-9n^2, b = d^2-n^2,
//   equation a*w^2 - b*r^2 = 8*d^2.
function negBranch(p, q) {
  p = B(p); q = B(q);
  const diff = abs(p - q), g = gcd(diff, p + q) || 1n;
  const n = diff / g, d = (p + q) / g;
  if (gcd(n, d) !== 1n) throw new Error('negBranch gcd');
  if (!(d > 3n * n)) throw new Error('negBranch d<=3n for ' + p + ',' + q);
  return { p, q, n, d, a: d * d - 9n * n * n, b: d * d - n * n };
}
// pos branch raw triple (K1948): A w^2 - B r^2 = C, (A,B,C) = (9PQ+2(P-Q)^2, PQ, -2(P-Q)^2).
function rawTriplePos(P, Q) {
  P = B(P); Q = B(Q); const dd = P - Q;
  return { A: 9n * P * Q + 2n * dd * dd, B: P * Q, C: -2n * dd * dd };
}
// Phi image of a neg branch, K1951 triple form (A',B',C') with A'+C' = 9B', scale g' = 3^min(v3(A),2).
function phiImageTriple(p, q) {
  const P = B(p), Q = B(q);
  const A = 9n * P * Q - 2n * (P + Q) * (P + Q), Bc = P * Q;
  let v3 = 0n, x = A;
  while (x % 3n === 0n) { x /= 3n; v3++; }
  const gp = 3n ** (v3 < 2n ? v3 : 2n);
  return { A: 9n * Bc / gp, B: A / gp, C: 9n * (A - Bc) / gp };
}
function prop3(t, u) { // exact signed proportionality of triples
  const tz = [t.A === 0n, t.B === 0n, t.C === 0n], uz = [u.A === 0n, u.B === 0n, u.C === 0n];
  for (let i = 0; i < 3; i++) if (tz[i] !== uz[i]) return false;
  if (t.A !== 0n) return t.A * u.B === u.A * t.B && t.A * u.C === u.A * t.C;
  return t.B * u.C === u.B * t.C;
}
// Phi preimage of pos(P,Q): reduced neg center (n,d) or null (K1953 pullback derivation).
// s^2/t^2 = 9(A-B)/(A-9B) with s ~ p+q, t ~ p-q; n/d = t/s = sqrt(den)/sqrt(num) after reduction.
function phiPreimage(P, Q) {
  const rt = rawTriplePos(P, Q);
  let num = 9n * (rt.A - rt.B), den = rt.A - 9n * rt.B;
  if (den === 0n) return null;               // pos(P,P): r = +-3w exclusion line
  if ((num > 0n) !== (den > 0n)) return null; // t^2 < 0: no rational preimage
  num = abs(num); den = abs(den);
  const g = gcd(num, den); num /= g; den /= g;
  const sq = isSquare(num), st = isSquare(den);
  if (sq === null || st === null) return null;
  let n = st, d = sq; const g2 = gcd(n, d) || 1n; n /= g2; d /= g2;
  if (!(d > 3n * n)) return null;
  return { n, d };
}
// Dfun: 4-point concyclicity determinant for (0,0),(1,a),(2,b),(3,c).
function Dfun(a, b, c) {
  return (a * a + 1n) * (2n * c - 3n * b) + (b * b + 4n) * (3n * a - c) + (c * c + 9n) * (b - 2n * a);
}
// M:N classification (analyze_census16m.js convention).
function classify(w, r) {
  const disc = (r * r - 9n * w * w) * (r * r - w * w + 8n);
  const s = isSquare(disc); if (s === null) return null;
  let M = r * r - 5n * w * w + 4n - s, N = r * r - 5n * w * w + 4n + s;
  const sgn = M < 0n ? -1 : 1;
  let aM = abs(M), aN = abs(N);
  if (aM < aN) { const t = aM; aM = aN; aN = t; }
  const g = gcd(aM, aN) || 1n;
  const p = isSquare(aM / g), q = isSquare(aN / g);
  if (p === null || q === null) return null;
  return { sgn, p, q };
}
function fmt(x) { return x.toString(); }
function spanOf(d1, d2, r) {
  const mx = max0(d1, d2, r), mn = min0(d1, d2, r);
  return mx - mn;
}
function max0(...xs) { let m = 0n; for (const x of xs) if (x > m) m = x; return m; }
function min0(...xs) { let m = 0n; for (const x of xs) if (x < m) m = x; return m; }

// ---------- main ----------
function main() {
  const SCRIPT = 'e2_collision_census.js';
  const here = __dirname;
  const branchesFile = path.join(here, 'branches_110.txt');
  const censusFile = path.join(here, 'e2_w_census_span16m.log');
  const out = [];
  const L = s => out.push(s);
  const W = 33073696n, R = 44000000n, SPANMAX = 16536848n;
  let BAD = 0;
  const bad = msg => { BAD++; L('BAD: ' + msg); };

  // ===== S0: provenance =====
  L('=== S0: provenance ===');
  const shaB = sha256file(branchesFile), fnvB = fnvfile(branchesFile);
  const shaC = sha256file(censusFile), fnvC = fnvfile(censusFile);
  L('branches_110.txt sha256=' + shaB + ' fnv1a64=' + fnvB);
  L('e2_w_census_span16m.log sha256=' + shaC + ' fnv1a64=' + fnvC);
  if (shaC !== 'ef6249ba1dbf8349ff06eaa9295cb0baab75e5ad1a9d6173df26c00702f84b57')
    bad('census log sha256 mismatch: ' + shaC);
  L('census pin ef6249ba...: ' + (shaC === 'ef6249ba1dbf8349ff06eaa9295cb0baab75e5ad1a9d6173df26c00702f84b57' ? 'OK' : 'FAIL'));

  // ===== S1: parse and validate =====
  L('');
  L('=== S1: parse and validate ===');
  const btext = fs.readFileSync(branchesFile, 'utf8');
  const rows = [];
  for (const line of btext.split('\n')) {
    if (line.startsWith('#') || line.trim() === '') continue;
    const m = line.match(/^(\d+) \| \((-?\d+),(-?\d+)\) \| (\d+):(\d+) \| (neg|pos)\((\d+),(\d+)\) \| (\d+)$/);
    if (m) rows.push({ span: B(m[1]), minw: B(m[2]), minr: B(m[3]), kind: m[6], p: B(m[7]), q: B(m[8]), npts: +m[9] });
    else bad('unparsed branch row: ' + line);
  }
  if (rows.length !== 110) bad('branch rows parsed: ' + rows.length + ' (expect 110)');
  const negRows = rows.filter(r => r.kind === 'neg'), posRows = rows.filter(r => r.kind === 'pos');
  L('rows: ' + rows.length + ' = ' + negRows.length + ' neg + ' + posRows.length + ' pos');
  const sumPts = rows.reduce((s, r) => s + r.npts, 0);
  L('sum #pts = ' + sumPts + ' (expect 668)'); if (sumPts !== 668) bad('sum #pts != 668');

  // branch objects with equation checks
  const branches = new Map(); // name -> {name, kind, p, q, ..., eq(w,r)}
  for (const r of rows) {
    let br;
    if (r.kind === 'neg') {
      const nb = negBranch(r.p, r.q);
      br = { name: 'neg(' + r.p + ',' + r.q + ')', kind: 'neg', p: r.p, q: r.q, n: nb.n, d: nb.d, a: nb.a, b: nb.b,
        row: r,
        eq: (w, rr) => nb.a * w * w - nb.b * rr * rr === 8n * nb.d * nb.d };
    } else {
      const rt = rawTriplePos(r.p, r.q);
      br = { name: 'pos(' + r.p + ',' + r.q + ')', kind: 'pos', p: r.p, q: r.q, A: rt.A, Bv: rt.B, C: rt.C,
        row: r,
        eq: (w, rr) => rt.A * w * w - rt.B * rr * rr === rt.C };
    }
    if (!br.eq(r.minw, r.minr)) bad('min row not on own branch: ' + br.name);
    if (branches.has(br.name)) bad('duplicate branch name ' + br.name);
    branches.set(br.name, br);
  }
  const branchNames = [...branches.keys()]; // table order
  const negNames = branchNames.filter(n => branches.get(n).kind === 'neg');
  const posNames = branchNames.filter(n => branches.get(n).kind === 'pos');
  L('branch min rows all satisfy own equation: ' + (BAD === 0 ? 'OK' : 'see BAD'));

  // census lines
  const ctext = fs.readFileSync(censusFile, 'utf8');
  const pts = [];
  for (const line of ctext.split('\n')) {
    if (line.startsWith('#') || line.trim() === '') continue;
    const m = line.match(/^\((\-?\d+),(\-?\d+),(\-?\d+),(\d+)\)$/);
    if (!m) { bad('unparsed census line: ' + line); continue; }
    const d1 = B(m[1]), d2 = B(m[2]), r = B(m[3]), span = B(m[4]);
    pts.push({ i: pts.length, d1, d2, r, span });
  }
  L('census lines parsed: ' + pts.length + ' (expect 668)');
  if (pts.length !== 668) bad('census line count != 668');

  for (const P of pts) {
    const w = P.d1 - P.d2;
    P.w = w;
    // span recompute
    const sp = spanOf(P.d1, P.d2, P.r);
    if (sp !== P.span) bad('span mismatch line ' + P.i + ': log ' + P.span + ' recompute ' + sp);
    // T9 box
    if (!(abs(w) <= 2n * P.span && abs(P.r) <= P.span)) bad('T9 fail line ' + P.i);
    if (!(abs(w) <= W && abs(P.r) <= R)) bad('box fail line ' + P.i);
    // circle validity
    if (Dfun(P.d1, P.d2, P.r) !== 0n) bad('Dfun != 0 line ' + P.i);
    // exclusions
    if (P.d1 === P.d2 && P.r === 0n) bad('excluded line (d1=d2,r=0) at ' + P.i);
    if (P.d2 === 2n * P.d1 && P.r === 3n * P.d1) bad('excluded line (d2=2d1,r=3d1) at ' + P.i);
    // classification
    const cls = classify(w, P.r);
    if (cls === null) { bad('classify null line ' + P.i); continue; }
    P.cls = cls;
    // match branch by equation (expect unique)
    const hits = branchNames.filter(nm => branches.get(nm).eq(w, P.r));
    if (hits.length !== 1) { bad('branch match count ' + hits.length + ' at line ' + P.i + ' w=' + w + ' r=' + P.r); continue; }
    P.branch = branches.get(hits[0]);
    P.branchName = hits[0];
    // classification consistency: reduced (n,d) for neg, (p,q) up to swap for pos
    const br = P.branch;
    if (br.kind === 'neg') {
      const nb = negBranch(cls.p, cls.q);
      if (!(nb.n === br.n && nb.d === br.d)) bad('cls/branch center mismatch line ' + P.i + ': ' + br.name);
    } else {
      if (!((cls.p === br.p && cls.q === br.q) || (cls.p === br.q && cls.q === br.p)))
        bad('cls/branch (p,q) mismatch line ' + P.i + ': ' + br.name + ' cls ' + cls.p + ',' + cls.q);
    }
    // t reconstruction: t = r + w - 2 d1 = r - w - 2 d2 ; t = +- tau (r + 3w)
    const t = P.r + w - 2n * P.d1;
    if (P.r - w - 2n * P.d2 !== t) bad('t inconsistency line ' + P.i);
    P.t = t;
    const arg = P.r + 3n * w;
    let tauOk = false;
    if (br.kind === 'neg') {
      tauOk = (t * br.d === br.n * arg) || (t * br.d === -br.n * arg);
    } else {
      const den = br.p - br.q, num = br.p + br.q;
      tauOk = (t * den === num * arg) || (t * den === -num * arg);
    }
    if (!tauOk) bad('tau check fail line ' + P.i + ' ' + br.name);
    const h1 = (P.r + w + t), h2 = (P.r - w + t);
    if (h1 % 2n !== 0n || h2 % 2n !== 0n) bad('h1/h2 parity fail line ' + P.i);
    P.h1 = h1 / 2n; P.h2 = h2 / 2n;
    P.hspan = P.h2 - (P.h1 < 0n ? P.h1 : 0n);
    // h1 = (r+w+t)/2 must reproduce d1: (r+w-t)/2 = d1
    if ((P.r + w - t) % 2n !== 0n || (P.r + w - t) / 2n !== P.d1) bad('d1 reconstruction fail line ' + P.i);
  }
  L('per-line validation complete (span, T9 box, Dfun circle, exclusions, classification, unique branch match, t/tau, h1/h2)');

  // per-branch counts vs #pts; min row presence
  const byBranch = new Map();
  for (const P of pts) { if (!byBranch.has(P.branchName)) byBranch.set(P.branchName, []); byBranch.get(P.branchName).push(P); }
  for (const nm of branchNames) {
    const list = byBranch.get(nm) || [];
    const row = branches.get(nm).row;
    if (list.length !== row.npts) bad('branch ' + nm + ' #pts ' + list.length + ' != table ' + row.npts);
    // min row presence: a line with (w,r) = min row, span = min span
    const found = list.some(P => P.w === row.minw && P.r === row.minr && P.span === row.span);
    if (!found) bad('branch ' + nm + ' min row (' + row.minw + ',' + row.minr + ') span ' + row.span + ' not present');
  }
  L('per-branch line counts match table #pts; all 110 min rows present with matching span');

  // Phi images of neg branches -> census pos branches; preimages of pos branches
  L('');
  L('--- Phi structure (K1948 same-field / K1953 pullback) ---');
  const phiPairs = []; // {neg, pos}
  for (const nm of negNames) {
    const br = branches.get(nm);
    const im = phiImageTriple(br.p, br.q);
    const m = posNames.filter(pn => prop3(im, { A: branches.get(pn).A, B: branches.get(pn).Bv, C: branches.get(pn).C }));
    if (m.length > 1) bad('Phi image of ' + nm + ' matches multiple pos branches');
    if (m.length === 1) phiPairs.push({ neg: nm, pos: m[0] });
  }
  L('neg branches with Phi image among census pos branches: ' + phiPairs.length + ' (K1948: expect 14)');
  if (phiPairs.length !== 14) bad('Phi pair count ' + phiPairs.length + ' != 14');
  for (const pp of phiPairs) L('  Phi(' + pp.neg + ') = ' + pp.pos);
  // preimages of all pos branches
  const preimage = new Map();
  let preNull = 0;
  for (const pn of posNames) {
    const br = branches.get(pn);
    const pre = phiPreimage(br.p, br.q);
    if (pre === null) { preNull++; preimage.set(pn, null); }
    else preimage.set(pn, pre);
  }
  L('pos branches with rational neg preimage: ' + (posNames.length - preNull) + ' / ' + posNames.length + ' (null: ' + preNull + ')');
  // cross-check: preimage of Phi(neg) == the neg center
  for (const pp of phiPairs) {
    const pre = preimage.get(pp.pos);
    const nb = branches.get(pp.neg);
    if (pre === null || !(pre.n === nb.n && pre.d === nb.d))
      bad('preimage(' + pp.pos + ') != ' + pp.neg + ' center');
  }
  L('preimage(Phi(neg)) == neg center for all ' + phiPairs.length + ' same-field pairs: OK');

  // ===== S2: same-w groups =====
  L('');
  L('=== S2: same-w groups ===');
  const byW = new Map();
  for (const P of pts) { const k = fmt(P.w); if (!byW.has(k)) byW.set(k, []); byW.get(k).push(P); }
  let singleW = 0, multiSame = 0, multiColl = 0;
  const collisionGroups = [];
  for (const [k, list] of [...byW.entries()].sort((a, b) => (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0))) {
    if (list.length === 1) { singleW++; continue; }
    const bset = new Set(list.map(P => P.branchName));
    // verify |r| unique per (branch, w)
    const seen = new Map();
    for (const P of list) {
      const kk = P.branchName;
      if (!seen.has(kk)) seen.set(kk, abs(P.r));
      else if (seen.get(kk) !== abs(P.r)) bad('|r| not unique per (branch,w): ' + kk + ' w=' + k);
    }
    if (bset.size === 1) { multiSame++; continue; }
    multiColl++;
    collisionGroups.push({ w: B(k), list, branches: [...bset] });
  }
  L('distinct w values: ' + byW.size + ' = ' + singleW + ' single + ' + multiSame + ' multi-same-branch + ' + multiColl + ' multi-branch collisions');
  L('multi-same-branch groups (r-flip / twin structure): ' + multiSame);

  // ===== S3: collision pair analysis =====
  L('');
  L('=== S3: collision pair analysis (all multi-branch groups) ===');
  const pairReports = [];
  for (const g of collisionGroups) {
    L('');
    L('--- collision group w=' + g.w + ' branches=' + g.branches.join(' | ') + ' lines=' + g.list.length);
    for (const P of g.list)
      L('  ' + P.branchName + ' (d1,d2,r,span)=(' + P.d1 + ',' + P.d2 + ',' + P.r + ',' + P.span + ')' +
        ' t=' + P.t + ' h1=' + P.h1 + ' h2=' + P.h2 + ' hspan=' + P.hspan);
    for (let i = 0; i < g.branches.length; i++)
      for (let j = i + 1; j < g.branches.length; j++) {
        const A = branches.get(g.branches[i]), Bb = branches.get(g.branches[j]);
        const rep = { w: g.w, A: g.branches[i], B: g.branches[j], kind: A.kind + '-' + Bb.kind };
        L('  pair ' + g.branches[i] + ' x ' + g.branches[j] + ' (' + rep.kind + ')');
        if (A.kind === 'neg' && Bb.kind === 'neg') {
          const Q = A.a * Bb.d * Bb.d - 9n * A.b * Bb.n * Bb.n;
          rep.Q = Q;
          const quartet = Q === 72n;
          rep.quartet = quartet;
          L('    Q = a1*d2^2 - 9*b1*n2^2 = ' + Q + (quartet ? '  == 72  QUARTET' : '  != 72'));
          if (quartet) {
            const prod = A.d * Bb.d;
            const div3 = prod % 3n === 0n;
            L('    3|d1*d2: ' + div3 + (div3 ? ' (d1*d2/3=' + (prod / 3n) + ')' : ''));
            if (div3) L('    w == +-d1*d2/3: ' + (g.w === prod / 3n || g.w === -prod / 3n));
            // r pattern: lines of A have |r| = d_A n_B; lines of B: d_B n_A
            const rA = A.d * Bb.n, rB = Bb.d * A.n;
            const okA = g.list.filter(P => P.branchName === g.branches[i]).every(P => abs(P.r) === rA);
            const okB = g.list.filter(P => P.branchName === g.branches[j]).every(P => abs(P.r) === rB);
            L('    |r| pattern dA*nB=' + rA + ' (A lines OK=' + okA + '), dB*nA=' + rB + ' (B lines OK=' + okB + ')');
            rep.rPattern = okA && okB;
            rep.rA = rA; rep.rB = rB;
            // span patterns across the pair
            const sA = g.list.filter(P => P.branchName === g.branches[i]).map(P => P.span);
            const sB = g.list.filter(P => P.branchName === g.branches[j]).map(P => P.span);
            L('    spans A=' + sA.join(',') + ' B=' + sB.join(','));
            rep.spansEqual = sA.length === sB.length && sA.every((v, idx) => v === sB[idx]);
            const hA = g.list.filter(P => P.branchName === g.branches[i]).map(P => P.hspan);
            const hB = g.list.filter(P => P.branchName === g.branches[j]).map(P => P.hspan);
            L('    hspans A=' + hA.join(',') + ' B=' + hB.join(','));
            // shared h1 among primary (+t) lines
            const primA = g.list.filter(P => P.branchName === g.branches[i] && P.t === tauPrimary(P, A));
            const primB = g.list.filter(P => P.branchName === g.branches[j] && P.t === tauPrimary(P, Bb));
            if (primA.length === 1 && primB.length === 1)
              L('    primary h1: A=' + primA[0].h1 + ' B=' + primB[0].h1 + (primA[0].h1 === primB[0].h1 ? ' (shared)' : ' (NOT shared)'));
          }
        } else if (A.kind === 'pos' && Bb.kind === 'pos') {
          const pre1 = preimage.get(g.branches[i]), pre2 = preimage.get(g.branches[j]);
          if (pre1 === null || pre2 === null) {
            L('    preimage null: ' + (pre1 === null ? g.branches[i] : '') + (pre2 === null ? ' ' + g.branches[j] : ''));
            rep.preimageNull = true;
          } else {
            // Q with centers (n1,d1),(n2,d2): a1 d2^2 - 9 b1 n2^2
            const a1 = pre1.d * pre1.d - 9n * pre1.n * pre1.n, b1 = pre1.d * pre1.d - pre1.n * pre1.n;
            const Q = a1 * pre2.d * pre2.d - 9n * b1 * pre2.n * pre2.n;
            rep.Q = Q; rep.quartet = Q === 72n;
            L('    preimages: ' + g.branches[i] + ' -> (n,d)=(' + pre1.n + ',' + pre1.d + '), ' +
              g.branches[j] + ' -> (n,d)=(' + pre2.n + ',' + pre2.d + ')');
            L('    Q(preimages) = ' + Q + (Q === 72n ? '  == 72  PULLBACK-QUARTET' : '  != 72'));
            if (Q === 72n) {
              const wq = pre1.n * pre2.n;
              L('    w == +-n1*n2: ' + (g.w === wq || g.w === -wq) + ' (n1*n2=' + wq + ')');
              const rA = pre1.n * pre2.d, rB = pre1.d * pre2.n;
              const okA = g.list.filter(P => P.branchName === g.branches[i]).every(P => abs(P.r) === rA);
              const okB = g.list.filter(P => P.branchName === g.branches[j]).every(P => abs(P.r) === rB);
              L('    |r| pattern n1*d2=' + rA + ' (OK=' + okA + '), d1*n2=' + rB + ' (OK=' + okB + ')');
              rep.rPattern = okA && okB;
            }
          }
        } else { // neg-pos
          const negName = A.kind === 'neg' ? g.branches[i] : g.branches[j];
          const posName = A.kind === 'neg' ? g.branches[j] : g.branches[i];
          const NB = branches.get(negName), PB = branches.get(posName);
          const pre = preimage.get(posName);
          if (pre !== null && pre.n === NB.n && pre.d === NB.d) {
            L('    SAME-FIELD: preimage(' + posName + ') == ' + negName + ' center');
            rep.sameField = true;
          } else {
            L('    preimage(' + posName + ') = ' + (pre === null ? 'null' : '(' + pre.n + ',' + pre.d + ')') +
              ' vs ' + negName + ' center (' + NB.n + ',' + NB.d + ') — not same-field');
            rep.sameField = false;
            if (pre !== null) {
              // quartet-style: does pos = Phi(A2) with A2 a Q=72 partner of A?
              const a1 = NB.a, b1 = NB.b;
              const Q = a1 * pre.d * pre.d - 9n * b1 * pre.n * pre.n;
              rep.Q = Q;
              L('    Q(neg center, preimage center) = ' + Q + (Q === 72n ? '  == 72  QUARTET-Phi-IMAGE' : '  != 72'));
              if (Q === 72n) {
                const wq = NB.n * pre.n;
                L('    w == +-n1*n2: ' + (g.w === wq || g.w === -wq) + ' (n1*n2=' + wq + ')');
                const rNeg = NB.n * pre.d; // R on Phi(A1): r = -n1*d2
                const rPos = pre.n * NB.d;
                const okNeg = g.list.filter(P => P.branchName === negName).every(P => abs(P.r) === rNeg);
                const okPos = g.list.filter(P => P.branchName === posName).every(P => abs(P.r) === rPos);
                L('    |r| pattern: neg-side n1*d2=' + rNeg + ' (OK=' + okNeg + '), pos-side d1*n2=' + rPos + ' (OK=' + okPos + ')');
                rep.rPattern = okNeg && okPos;
              }
            }
          }
        }
        pairReports.push(rep);
      }
  }
  function tauPrimary(P, br) {
    const arg = P.r + 3n * P.w;
    if (br.kind === 'neg') return br.n === 0n ? 0n : (br.n * arg / br.d) * (br.n * arg % br.d === 0n ? 1n : 1n);
    return (br.p + br.q) * arg / (br.p - br.q);
  }

  // ===== S4: quartet instance enumeration =====
  L('');
  L('=== S4: quartet instances (constructed points vs census membership) ===');
  // (a) all Q=72 pairs among census neg branches
  const q72pairs = [];
  for (let i = 0; i < negNames.length; i++)
    for (let j = i + 1; j < negNames.length; j++) {
      const A = branches.get(negNames[i]), Bb = branches.get(negNames[j]);
      if (A.a * Bb.d * Bb.d - 9n * A.b * Bb.n * Bb.n === 72n)
        q72pairs.push([negNames[i], negNames[j]]);
    }
  const expected7 = ['neg(1,1)|neg(5,4)', 'neg(5,4)|neg(25,13)', 'neg(5,4)|neg(949,493)',
    'neg(5,4)|neg(36037,18721)', 'neg(5,4)|neg(1368457,710905)', 'neg(53,41)|neg(33973,17876)',
    'neg(65,41)|neg(46804,28013)'];
  const canon = s => s.split('|').sort().join('|');
  const got = q72pairs.map(pr => canon(pr[0] + '|' + pr[1])).sort().join(';');
  L('Q=72 pairs among 49 census neg branches (1176 scanned): ' + q72pairs.length + ' (K1953: expect 7)');
  if (got !== expected7.map(canon).sort().join(';')) bad('Q=72 pair set mismatch vs K1953: ' + got);
  for (const pr of q72pairs) L('  ' + pr[0] + ' x ' + pr[1]);

  const quartetLines = new Set();
  function memberCheck(branchName, w, rex, tag) {
    const list = (byBranch.get(branchName) || []).filter(P => P.w === w && abs(P.r) === rex);
    if (list.length === 0) {
      L('  ' + tag + ': NO census line (' + branchName + ', w=' + w + ', |r|=' + rex + ')');
      return null;
    }
    for (const P of list) { quartetLines.add(P.i); L('  ' + tag + ': ' + branchName + ' (d1,d2,r,span)=(' + P.d1 + ',' + P.d2 + ',' + P.r + ',' + P.span + ') t=' + P.t); }
    return list;
  }
  function quartetInstance(brA, brB, note) {
    L('');
    L('--- quartet ' + brA.name + ' x ' + brB.name + (note ? '  [' + note + ']' : ''));
    const prod = brA.d * brB.d;
    if (prod % 3n !== 0n) { L('  3 does not divide d1*d2 — construction fails'); return; }
    const wq = prod / 3n;
    for (const sg of [-1n, 1n]) {
      const w = sg * wq;
      const inBox = abs(w) <= W;
      L('  neg side w=' + w + (inBox ? '' : '  (|w| > W=33073696: out of box)'));
      if (inBox) {
        memberCheck(brA.name, w, brA.d * brB.n, '  P1@' + brA.name);
        memberCheck(brB.name, w, brB.d * brA.n, '  P2@' + brB.name);
      }
    }
    // pos side: Phi(A1), Phi(A2) -> census pos branches; R1=(n1n2, -n1 d2) on Phi(A1), R2=(n1n2, -d1 n2)
    const wpos = brA.n * brB.n;
    for (const [br, rExp] of [[brA, brA.n * brB.d], [brB, brB.n * brA.d]]) {
      const im = phiImageTriple(br.p, br.q);
      const m = posNames.filter(pn => prop3(im, { A: branches.get(pn).A, B: branches.get(pn).Bv, C: branches.get(pn).C }));
      if (m.length === 0) { L('  Phi(' + br.name + ') not a census pos branch; pos-side R on it would be w=' + wpos + (abs(wpos) <= W ? '' : ' (|w|>W: out of box)')); continue; }
      for (const sg of [-1n, 1n]) {
        const w = sg * wpos;
        if (abs(w) > W) { L('  pos side w=' + w + ' (out of box)'); continue; }
        memberCheck(m[0], w, rExp, '  R@' + m[0]);
      }
    }
  }
  for (const pr of q72pairs) quartetInstance(branches.get(pr[0]), branches.get(pr[1]));
  // (b) pullback pair (K1953): non-census centers neg(548,325) x neg(221425,141121)
  {
    const pa = negBranch(548n, 325n), pb = negBranch(221425n, 141121n);
    quartetInstance({ name: 'neg(548,325)', kind: 'neg', p: pa.p, q: pa.q, n: pa.n, d: pa.d, a: pa.a, b: pa.b },
                   { name: 'neg(221425,141121)', kind: 'neg', p: pb.p, q: pb.q, n: pb.n, d: pb.d, a: pb.a, b: pb.b },
                   'K1953 pullback pair, non-census centers');
  }
  // (c) family k=5: neg(5,4) x Pell(10) k=5 partner (n2,d2) = (12498330, 39480499) — non-census center
  {
    const A = branches.get('neg(5,4)');
    const n2 = 12498330n, d2 = 39480499n;
    L('');
    L('--- family quartet k=5: neg(5,4) x (n,d)=(' + n2 + ',' + d2 + ')  [Pell(10) k=5 partner, non-census center]');
    const wq = A.d * d2 / 3n;
    L('  neg side w=' + (-wq) + ' (|w| > W=33073696: out of box)');
    const wpos = A.n * n2;
    L('  pos side w=' + wpos + ' (in box: |w| <= W)');
    // R1 = (n1 n2, -n1 d2) on Phi(neg(5,4)) = pos(2,1)
    const im = phiImageTriple(A.p, A.q);
    const m = posNames.filter(pn => prop3(im, { A: branches.get(pn).A, B: branches.get(pn).Bv, C: branches.get(pn).C }));
    L('  Phi(neg(5,4)) = ' + (m.length ? m[0] : 'NOT CENSUS'));
    if (m.length) {
      const rExp = A.n * d2;
      L('  expected R1 = (w,r)=(' + wpos + ',-' + rExp + ') on ' + m[0] + ' (r^2 = 10w^2+1: Pell(10) k=5: in box)');
      memberCheck(m[0], wpos, rExp, '  R1');
      memberCheck(m[0], -wpos, rExp, '  R1 mirror');
    }
    const rExp2 = A.d * n2;
    L('  R2 = (w,r)=(' + wpos + ',-' + rExp2 + ') on Phi(k=5 partner) — |r| > R=44000000: out of box');
    L('  family k=6: pos w = n1*n6 = 474094764 > W: out of box (recorded, not checked)');
  }
  L('');
  L('distinct census lines that are quartet members (neg or pos side): ' + quartetLines.size + ' / 668');

  // ===== S5: same-(d1,d2) groups (5-point circles) =====
  L('');
  L('=== S5: same-(d1,d2) groups (two x=3 values of one circle) ===');
  const byDD = new Map();
  for (const P of pts) { const k = fmt(P.d1) + ',' + fmt(P.d2); if (!byDD.has(k)) byDD.set(k, []); byDD.get(k).push(P); }
  let ddSingle = 0, ddPairs = 0, ddSameBranch = 0, ddCrossQuartet = 0, ddCrossOther = 0;
  const crossOtherList = [];
  for (const [k, list] of byDD) {
    if (list.length === 1) { ddSingle++; continue; }
    if (list.length !== 2) bad('(d1,d2) group size ' + list.length + ' > 2 at ' + k);
    ddPairs++;
    if (list[0].branchName === list[1].branchName) { ddSameBranch++; continue; }
    const A = branches.get(list[0].branchName), Bb = branches.get(list[1].branchName);
    let qv = null;
    if (A.kind === 'neg' && Bb.kind === 'neg') qv = A.a * Bb.d * Bb.d - 9n * A.b * Bb.n * Bb.n;
    else if (A.kind === 'pos' && Bb.kind === 'pos') {
      const p1 = preimage.get(list[0].branchName), p2 = preimage.get(list[1].branchName);
      if (p1 !== null && p2 !== null) {
        const a1 = p1.d * p1.d - 9n * p1.n * p1.n, b1 = p1.d * p1.d - p1.n * p1.n;
        qv = a1 * p2.d * p2.d - 9n * b1 * p2.n * p2.n;
      }
    }
    if (qv === 72n) ddCrossQuartet++;
    else { ddCrossOther++; crossOtherList.push({ k, b1: list[0].branchName, b2: list[1].branchName, qv }); }
    L('  cross-branch 5-point circle (d1,d2)=(' + k + '): ' + list[0].branchName +
      ' r=' + list[0].r + '  x  ' + list[1].branchName + ' r=' + list[1].r +
      '  Q=' + (qv === null ? 'n/a' : qv) + (qv === 72n ? '  [quartet]' : ''));
  }
  L('same-(d1,d2) groups: ' + ddPairs + ' pairs (' + ddSameBranch + ' same-branch [twin], ' +
    ddCrossQuartet + ' cross-branch Q=72, ' + ddCrossOther + ' cross-branch other)');
  if (ddCrossOther > 0) L('CROSS-BRANCH NON-QUARTET 5-POINT CIRCLES EXIST: ' + ddCrossOther);

  // ===== S5b: twin involution lemma =====
  // T(d1,d2,r) = (r-d2, r-w-d2, r) with w = d1-d2. Claims:
  //   (i)  Dfun(T(P)) = Dfun(P) as a polynomial identity in (d2,w,r) [coefficient expansion],
  //   (ii) T is an involution on census lines; fixed points are exactly the t=0 lines,
  //   (iii) the census is T-closed: every line's twin is a census line (or the line itself),
  //   (iv) twin-excluded => original-excluded (so closure needs no exclusion exceptions).
  L('');
  L('=== S5b: twin involution T(d1,d2,r) = (r-d2, r-w-d2, r) ===');
  {
    // mini polynomial engine over Z in vars (b,w,r) = (d2,w,r), exponent-keyed
    const P = {
      zero: () => new Map(),
      add: (p, q) => { const m = new Map(p); for (const [k, v] of q) m.set(k, (m.get(k) || 0) + v); return m; },
      mul: (p, q) => { const m = new Map(); for (const [k1, v1] of p) for (const [k2, v2] of q) { const e = k1.split(',').map(Number), f = k2.split(',').map(Number); const key = [e[0]+f[0], e[1]+f[1], e[2]+f[2]].join(','); m.set(key, (m.get(key) || 0) + v1 * v2); } return m; },
      scale: (p, s) => { const m = new Map(); for (const [k, v] of p) m.set(k, v * s); return m; },
      mono: (i, j, k) => new Map([[i + ',' + j + ',' + k, 1]]),
      clean: p => { const m = new Map(); for (const [k, v] of p) if (v !== 0) m.set(k, v); return m; },
      eq: (p, q) => { if (p.size !== q.size) return false; for (const [k, v] of p) if (q.get(k) !== v) return false; return true; }
    };
    const b = P.mono(1, 0, 0), w = P.mono(0, 1, 0), r = P.mono(0, 0, 1), one = P.mono(0, 0, 0);
    const add = (...ps) => ps.reduce(P.add, P.zero());
    const add3 = add;
    // Dfun(a,b,c) = (a^2+1)(2c-3b) + (b^2+4)(3a-c) + (c^2+9)(b-2a) as polynomials in (b,w,r)
    const dfun = (a, bb, c) => add3(
      P.mul(add(P.mul(a, a), one), add(P.scale(c, 2), P.scale(bb, -3))),
      P.mul(add(P.mul(bb, bb), P.scale(one, 4)), add3(P.scale(a, 3), P.scale(c, -1))),
      P.mul(add(P.mul(c, c), P.scale(one, 9)), add(bb, P.scale(a, -2)))
    );
    const D1 = P.clean(dfun(add(b, w), b, r));            // original: (d1,d2,r) = (b+w, b, r)
    const D2 = P.clean(dfun(add(r, P.scale(b, -1)),       // twin: d1' = r-b
                             add3(r, P.scale(w, -1), P.scale(b, -1)), r)); // d2' = r-w-b
    L('polynomial identity Dfun(T(P)) == Dfun(P) in Z[b,w,r]: ' + (P.eq(D1, D2) ? 'PROVED (coefficient-exact, ' + D1.size + ' monomials)' : 'FAILED'));
    if (!P.eq(D1, D2)) { BAD++; for (const [k, v] of D1) if (D2.get(k) !== v) L('  coeff diff at ' + k + ': ' + v + ' vs ' + (D2.get(k) || 0)); }
    // involution + closure on the census
    const lineSet = new Set(pts.map(Q => fmt(Q.d1) + ',' + fmt(Q.d2) + ',' + fmt(Q.r)));
    let fixed = 0, paired = 0, missing = 0, fixedIsT0 = true, t0IsFixed = true;
    for (const Q of pts) {
      const td1 = Q.r - Q.d2, td2 = Q.r - Q.w - Q.d2;
      const key = fmt(td1) + ',' + fmt(td2) + ',' + fmt(Q.r);
      const self = (td1 === Q.d1 && td2 === Q.d2);
      if (self) { fixed++; if (Q.t !== 0n) fixedIsT0 = false; }
      else {
        if (lineSet.has(key)) paired++; else { missing++; L('  twin MISSING from census: (' + td1 + ',' + td2 + ',' + Q.r + ') of line ' + Q.i); }
      }
      if (Q.t === 0n && !self) t0IsFixed = false;
    }
    L('t=0 lines are exactly the self-twin (fixed) lines: ' + (fixedIsT0 && t0IsFixed ? 'YES' : 'NO'));
    L('census T-closure: ' + fixed + ' fixed (t=0) + ' + paired + ' paired, missing = ' + missing +
      (missing === 0 ? '  [CLOSED — explains 0 single-w groups]' : '  [NOT CLOSED]'));
    if (missing > 0 || !fixedIsT0 || !t0IsFixed) BAD++;
    L('twin pairs: ' + paired + ' (i.e. ' + (paired / 2) + ' pairs); fixed: ' + fixed + '; total ' + (fixed + paired) + ' / 668');
  }

  // ===== S6: summary =====
  L('');
  L('=== S6: summary ===');
  const kinds = {};
  for (const rep of pairReports) kinds[rep.kind] = (kinds[rep.kind] || 0) + 1;
  L('collision groups: ' + collisionGroups.length + '; branch pairs analyzed: ' + pairReports.length +
    ' (' + Object.entries(kinds).map(([k, v]) => k + ':' + v).join(', ') + ')');
  const negNeg = pairReports.filter(r => r.kind === 'neg-neg');
  const negNegQuartet = negNeg.filter(r => r.quartet).length;
  L('neg-neg pairs: ' + negNeg.length + ', of which Q=72 quartet: ' + negNegQuartet +
    (negNeg.length === negNegQuartet ? '  [ALL EXPLAINED BY QUARTET]' : '  [UNEXPLAINED COLLISIONS EXIST]'));
  const posPos = pairReports.filter(r => r.kind === 'pos-pos');
  const posPosPull = posPos.filter(r => r.quartet).length;
  L('pos-pos pairs: ' + posPos.length + ', of which preimage-Q=72 pullback-quartet: ' + posPosPull +
    (posPos.length === posPosPull ? '  [ALL EXPLAINED BY PULLBACK]' : '  [UNEXPLAINED EXIST]'));
  const negPos = pairReports.filter(r => r.kind === 'neg-pos');
  L('neg-pos pairs: ' + negPos.length + ', same-field: ' + negPos.filter(r => r.sameField).length +
    ', Q=72 phi-image: ' + negPos.filter(r => r.quartet).length);
  L('quartet member lines: ' + quartetLines.size + ' / 668');
  L('TOTAL_BAD = ' + BAD + (BAD === 0 ? '  [ALL CHECKS PASSED]' : ''));

  const outFile = path.join(here, '..', 'output', 'e2_collision_census_run.log');
  fs.writeFileSync(outFile, out.join('\n') + '\n');
  console.log('wrote ' + outFile + '  TOTAL_BAD=' + BAD);
}

main();
