// partner_sweep.js — E2 quartet partner-equation complete sweep (s11 high-speed lane)
//
// For each center branch A1 (49 census neg branches from branches_110.txt [K1947
// repo master, sha256 e9935149...] + 2 pullback centers neg(548,325),
// neg(221425,141121) from K1953), enumerate ALL primitive partner solutions
// (n2,d2) of the quartet condition
//
//     Q:  a1*d2^2 - 9*b1*n2^2 = 72        (K1953 Theorem A, reduced (n,d) coords)
//
// with d2 <= BOUND, gcd(n2,d2)=1, d2 > 3*n2 >= 0, and verify the full quartet
// structure of every hit (on-branch points, shared h1, 5-point circle, equal
// spans, monomial pos images on Phi-images), per K1953 Theorem A items 1-5.
//
// Conventions (K1953): neg(p,q): g=gcd(|p-q|,p+q), (n,d)=(|p-q|/g,(p+q)/g),
// gcd(n,d)=1, d>3n>=0, tau=-n/d, a=d^2-9n^2, b=d^2-n^2, branch equation
// a*w^2 - b*r^2 = 8*d^2.  Points P1=(-d1*d2/3, d1*n2) in A1, P2=(-d1*d2/3, n1*d2)
// in A2.  t_i = n_i*(d_j - n_j) >= 0, h1=(r_i+w+t_i)/2 (shared), h2=h1-w,
// span = h2 - min(0,h1).  Phi-image raw triple: (9B, A, 9(A-B))/g' where (A,B,C)
// is the raw neg triple and g'=3^min(v3(A),2) (K1951 Psi/Phi lemma).
//
// Deterministic: no timestamps, fixed iteration order, BigInt arithmetic only.

'use strict';
const fs = require('fs');
const path = require('path');

const BOUND = parseInt(process.argv[2] || '10000000', 10);  // d2 bound
const CENTER_OVERRIDE = process.argv[3] || '';              // optional "p,q" restrict
const OUT = process.argv[4] || path.join(__dirname, '..', 'output', 'partner_sweep.log');

// ---------- exact helpers ----------
function isqrt(n) {
  if (n < 0n) throw new Error('isqrt neg');
  if (n < 2n) return n;
  let x = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
  while (true) {
    const y = (x + n / x) >> 1n;
    if (y >= x) break;
    x = y;
  }
  return x;
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function sha256hex(s) {
  const K = [
    0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
    0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
    0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
    0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
    0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
    0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
    0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
  function rotr(x, n) { return (x >>> n) | (x << (32 - n)); }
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

// ---------- branch model ----------
function negBranch(p, q) { // neg(p,q) -> {p,q,n,d,a,b}, all BigInt
  p = BigInt(p); q = BigInt(q);
  const diff = p - q >= 0n ? p - q : q - p;
  const g = gcd(diff, p + q);
  const n = diff / g, d = (p + q) / g;
  const a = d * d - 9n * n * n, b = d * d - n * n;
  if (gcd(n, d) !== 1n) throw new Error('reduced gcd: ' + p + ',' + q);
  if (!(d > 3n * n)) throw new Error('d<=3n: ' + p + ',' + q);
  return { p, q, n, d, a, b };
}
function rawTripleNeg(p, q) { // (A,B,C) = (9pq-2(p+q)^2, pq, 2(p+q)^2)
  const P = BigInt(p), Q = BigInt(q);
  return { A: 9n * P * Q - 2n * (P + Q) * (P + Q), B: P * Q, C: 2n * (P + Q) * (P + Q) };
}
function phiImageTriple(p, q) { // (9B, A, 9(A-B))/g'  with g'=3^min(v3(A),2)  [K1951]
  const { A, B } = rawTripleNeg(p, q);
  let v3 = 0n, x = A;
  while (x % 3n === 0n) { x /= 3n; v3++; }
  const gp = 3n ** (v3 < 2n ? v3 : 2n);
  return { A: 9n * B / gp, B: A / gp, C: 9n * (A - B) / gp };
}
function typeOf(n, d) { // OO / EO / OE by (n,d) parity; n=0 -> D0 (degenerate neg(1,1) class)
  if (n === 0n) return 'D0';
  const no = n % 2n === 1n, dodd = d % 2n === 1n;
  if (no && dodd) return 'OO';
  if (!no && dodd) return 'EO';
  return 'OE';
}
function partnerParams(n2, d2) { // canonical (p,q) of primitive neg branch with reduced (n2,d2)
  if ((n2 + d2) % 2n === 0n) return [(d2 + n2) / 2n, (d2 - n2) / 2n];
  return [d2 + n2, d2 - n2];
}
function circleDet(h1, h2, r) { // (0,0),(1,h1),(2,h2),(3,r) concyclic <=> det=0
  const c1 = -(1n + h1 * h1), c2 = -(4n + h2 * h2), c3 = -(9n + r * r);
  return 1n * (h2 * c3 - r * c2) - h1 * (2n * c3 - 3n * c2) + c1 * (2n * r - 3n * h2);
}

// ---------- main ----------
const lines = [];
let BAD = 0;
function log(s) { lines.push(s); }
function chk(cond, label) { if (!cond) { BAD++; log('  !! BAD: ' + label); } return cond; }

const tablePath = path.join(__dirname, 'branches_110.txt');
const tableText = fs.readFileSync(tablePath, 'utf8');
log('# partner_sweep.js  bound(d2)<=' + BOUND + (CENTER_OVERRIDE ? '  center=neg(' + CENTER_OVERRIDE + ')' : '  centers=49 census neg + 2 pullback'));
log('# input branches_110.txt sha256=' + sha256hex(tableText));
log('# input branches_110.txt fnv1a64=' + fnv1a64(tableText));
chk(sha256hex(tableText) === 'e9935149076205fe3ac390981f2d36e322cb132bd823133522a23b19808dcbc6', 'branches sha256 pin');
chk(fnv1a64(tableText) === 'aec548e3ef2e41a9', 'branches fnv pin');

const rows = [];
for (const line of tableText.split('\n')) {
  if (!line || line.startsWith('#')) continue;
  const m = line.match(/^(\d+) \| \((-?\d+),(-?\d+)\) \| (\d+):(\d+) \| (pos|neg)\((\d+),(\d+)\) \| (\d+)$/);
  if (!m) { chk(false, 'table parse: ' + line); continue; }
  rows.push({ span: parseInt(m[1]), w: m[2], r: m[3], kind: m[6], p: parseInt(m[7]), q: parseInt(m[8]), pts: parseInt(m[9]) });
}
chk(rows.length === 110, 'table rows=110, got ' + rows.length);
const negRows = rows.filter(r => r.kind === 'neg');
const posRows = rows.filter(r => r.kind === 'pos');
chk(negRows.length === 49, 'neg rows=49, got ' + negRows.length);
chk(posRows.length === 61, 'pos rows=61, got ' + posRows.length);
log('# table: 110 rows = 49 neg + 61 pos  OK');

const censusNeg = new Set(negRows.map(r => r.p + ',' + r.q));

// S1: min-point on-branch for all 49 neg rows
let s1ok = 0;
for (const row of negRows) {
  const br = negBranch(row.p, row.q);
  const w = BigInt(row.w), r = BigInt(row.r);
  chk(br.a * w * w - br.b * r * r === 8n * br.d * br.d, 'S1 min-point on-branch neg(' + row.p + ',' + row.q + ')');
  s1ok++;
}
log('S1 min-point on-branch check: ' + s1ok + '/49 neg rows OK (a*w^2-b*r^2=8d^2)');

// centers: 49 census neg + 2 pullback
const centers = negRows.map(r => ({ p: r.p, q: r.q, tag: 'census' }));
centers.push({ p: 548, q: 325, tag: 'pullback' });
centers.push({ p: 221425, q: 141121, tag: 'pullback' });
const centerList = centers.map(c => negBranch(c.p, c.q));
log('S2 centers: ' + centerList.length + ' (49 census neg + 2 pullback) constructed OK (gcd=1, d>3n verified)');

const N2MAX = Math.floor(BOUND / 3);
log('S3 sweep: n2 in [0,' + N2MAX + '], d2 <= ' + BOUND + ', per center (Q: a1*d2^2-9*b1*n2^2=72)');

const hits = [];
let totalIter = 0, modpass = 0, sqpass = 0, beyond = 0, nonprim = 0, invalid = 0;
const F53 = 9007199254740992n;
for (let ci = 0; ci < centerList.length; ci++) {
  const C = centerList[ci];
  if (CENTER_OVERRIDE && String(C.p) + ',' + String(C.q) !== CENTER_OVERRIDE) continue;
  const a1 = C.a, b1 = C.b;
  const c9 = (9n * b1) % a1;
  let centerHits = 0;
  for (let n2 = 0; n2 <= N2MAX; n2++) {
    totalIter++;
    const n2sq = n2 * n2; // exact: n2 <= 3.4e6 -> n2^2 < 1.2e13 < 2^53
    if ((c9 * BigInt(n2sq) + 72n) % a1 !== 0n) continue;
    modpass++;
    const d2sq = (9n * b1 * BigInt(n2sq) + 72n) / a1; // divisibility guaranteed by mod check
    let d2;
    if (d2sq < F53) { // exact Number perfect-square test
      const x = Number(d2sq), si = Math.round(Math.sqrt(x));
      if (si * si !== x) continue;
      d2 = BigInt(si);
    } else {
      const s = isqrt(d2sq);
      if (s * s !== d2sq) continue;
      d2 = s;
    }
    sqpass++;
    if (d2 > BigInt(BOUND)) { beyond++; continue; }
    if (n2 === 0) {
      if (d2 !== 1n) { invalid++; continue; } // only neg(1,1) has n=0
    } else {
      if (BigInt(3 * n2) >= d2) { invalid++; continue; } // provably unreachable for Q-solutions (b1>a1)
      if (gcd(BigInt(n2), d2) !== 1n) { nonprim++; continue; }
    }
    hits.push({ ci, n2: BigInt(n2), d2 });
    centerHits++;
  }
  log('  center ' + String(C.p) + ',' + String(C.q) + ' (' + centers[ci].tag + ') type=' + typeOf(C.n, C.d) + ' a1=' + a1 + ' b1=' + b1 + ' hits=' + centerHits);
}
log('S3 filters: iter=' + totalIter + ' modpass=' + modpass + ' sqpass=' + sqpass + ' beyond=' + beyond + ' nonprim=' + nonprim + ' invalid=' + invalid);
log('S3 hits: ' + hits.length);

// S4: full quartet verification per hit (K1953 Theorem A items 1-5)
log('S4 quartet structure verification:');
const hitRecords = [];
for (const h of hits) {
  const C = centerList[h.ci];
  const n1 = C.n, d1 = C.d, a1 = C.a, b1 = C.b;
  const n2 = h.n2, d2 = h.d2;
  const a2 = d2 * d2 - 9n * n2 * n2, b2 = d2 * d2 - n2 * n2;
  const [p2, q2] = partnerParams(n2, d2);
  const partner = n2 === 0n ? 'neg(1,1)' : 'neg(' + p2 + ',' + q2 + ')';
  const label = 'neg(' + C.p + ',' + C.q + ') x ' + partner;

  chk((d1 * d2) % 3n === 0n, 'L1 3|d1*d2 ' + label); // w integrality
  const w = -(d1 * d2) / 3n;
  const r1 = d1 * n2, r2 = n1 * d2;
  chk(a1 * w * w - b1 * r1 * r1 === 8n * d1 * d1, 'P1 on-branch ' + label);
  chk(a2 * w * w - b2 * r2 * r2 === 8n * d2 * d2, 'P2 on-branch ' + label);
  const t1 = n1 * (d2 - n2), t2 = n2 * (d1 - n1);
  chk(t1 >= 0n && t2 >= 0n, 't_i>=0 ' + label);
  const s1 = r1 + w + t1, s2 = r2 + w + t2;
  chk(s1 % 2n === 0n && s2 % 2n === 0n, 'h1 integrality ' + label);
  const h1 = s1 / 2n;
  chk(h1 === s2 / 2n, 'shared h1 ' + label);
  const h2 = h1 - w;
  chk(circleDet(h1, h2, r1) === 0n, 'circle r1 ' + label);
  chk(circleDet(h1, h2, r2) === 0n, 'circle r2 ' + label);
  const span = h2 - (h1 < 0n ? h1 : 0n);
  chk(span > 0n, 'span>0 ' + label);
  // monomial pos images on Phi-images + cross-span identities
  const R1x = n1 * n2, R1y = -n1 * d2, R2x = n1 * n2, R2y = -d1 * n2;
  const phi1 = phiImageTriple(C.p, C.q);
  const phi2 = n2 === 0n ? phiImageTriple(1, 1) : phiImageTriple(p2, q2);
  chk(phi1.A * R1x * R1x - phi1.B * R1y * R1y === phi1.C, 'R1 on Phi(A1) ' + label);
  chk(phi2.A * R2x * R2x - phi2.B * R2y * R2y === phi2.C, 'R2 on Phi(A2) ' + label);
  const abs = (x) => (x < 0n ? -x : x);
  chk(abs(R1y) === r2 && abs(R2y) === r1, 'crossspan ' + label);
  const revQ = a2 * d1 * d1 - 9n * b2 * n1 * n1;
  const symmetric = revQ === 72n;
  const inCensus = censusNeg.has(p2.toString() + ',' + q2.toString()) || n2 === 0n;
  const types = typeOf(n1, d1) + 'x' + typeOf(n2, d2);
  log('  HIT ' + label + ' | w=' + w + ' r1=' + r1 + ' r2=' + r2 + ' | h1=' + h1 + ' h2=' + h2 + ' span=' + span + ' | types=' + types + ' | revQ=' + (symmetric ? '72(SYM)' : revQ.toString()) + ' | in-census=' + inCensus);
  hitRecords.push({ center: 'neg(' + C.p + ',' + C.q + ')', partner, w, span, symmetric, inCensus, types, n2, d2 });
}
log('S4 verified hits: ' + hitRecords.length + '/' + hits.length + ' (structural BADs counted in TOTAL_BAD)');

// S4b: Q-symmetry machine check (algebraic identity: Q(A1,A2)=Q(A2,A1);
//      Q = d1^2*d2^2 - 9*(n1^2*d2^2 + d1^2*n2^2) + 9*n1^2*n2^2 is index-swap invariant)
log('S4b Q-symmetry check (Q(A1,A2)=Q(A2,A1), algebraic identity, machine-verified per hit):');
for (const r of hitRecords) {
  chk(r.symmetric === true, 'Q symmetric ' + r.center + ' x ' + r.partner);
}
log('  symmetric hits: ' + hitRecords.filter(r => r.symmetric).length + '/' + hitRecords.length);

// S5: known-pair rediscovery cross-check, bound-aware
// minBound = smallest BOUND at which the pair is testable from our center list
const knownPairs = [
  ['neg(1,1)', 'neg(5,4)', 9n, 'K1952 n=0 degenerate'],
  ['neg(5,4)', 'neg(25,13)', 19n, 'K1952 family n=1'],
  ['neg(5,4)', 'neg(949,493)', 721n, 'K1952 family n=2'],
  ['neg(5,4)', 'neg(36037,18721)', 27379n, 'K1952 family n=3'],
  ['neg(5,4)', 'neg(1368457,710905)', 1039681n, 'K1952 family n=4'],
  ['neg(53,41)', 'neg(33973,17876)', 51849n, 'Q1'],
  ['neg(65,41)', 'neg(46804,28013)', 74817n, 'Q2'],
  ['neg(548,325)', 'neg(221425,141121)', 181273n, 'K1953 pullback quartet'],
  ['neg(5,4)', 'neg(51965329,26995669)', 39480499n, 'K1952/K1953 box-external prediction family n=5'],
];
log('S5 known-pair rediscovery check (unordered, bound-aware):');
for (const [x, y, minB, note] of knownPairs) {
  const found = hitRecords.some(r => (r.center === x && r.partner === y) || (r.center === y && r.partner === x));
  const expect = BigInt(BOUND) >= minB;
  log('  ' + x + ' x ' + y + ' [' + note + '] minD2=' + minB + ' : ' + (found ? 'REDISCOVERED' : 'not found') + ' (expected ' + (expect ? 'FOUND' : 'below-bound') + ')');
  if (expect && !found && !CENTER_OVERRIDE) chk(false, 'known pair not rediscovered: ' + x + ' x ' + y);
  if (!expect && found) chk(false, 'pair found below its minD2?!: ' + x + ' x ' + y);
}

// S6: new species (partner outside census and outside pullback centers)
log('S6 new species (partner outside census 110 and outside pullback centers):');
let news = 0;
for (const r of hitRecords) {
  if (!r.inCensus && r.partner !== 'neg(548,325)' && r.partner !== 'neg(221425,141121)') {
    log('  NEW: center=' + r.center + ' partner=' + r.partner + ' (n2=' + r.n2 + ',d2=' + r.d2 + ') w=' + r.w + ' span=' + r.span + ' types=' + r.types + ' symmetric=' + r.symmetric);
    news++;
  }
}
log('S6 new species count: ' + news);

// S7: OO+OO quartet question (K1953 next issue 3)
const ooOO = hitRecords.filter(r => r.types === 'OOxOO');
log('S7 OO+OO quartets in sweep range: ' + ooOO.length + (ooOO.length ? ' -> ' + ooOO.map(r => r.center + 'x' + r.partner).join('; ') : ' (none at or below bound)'));
const ooCenters = centerList.filter(c => typeOf(c.n, c.d) === 'OO');
log('S7b OO centers among 51: ' + ooCenters.map(c => 'neg(' + c.p + ',' + c.q + ')').join(', '));
// S7c: 2-adic OO-filter (universal necessity, proved in item text):
//   OO center (8|a1, 8|b1) with OO partner forces  alpha*d2^2 - 9*beta*n2^2 = 9
//   (alpha=a1/8, beta=b1/8); mod 8 with odd squares = 1:  alpha - beta === 1 (mod 8).
//   So an OO center can have an OO partner only if (a1-b1)/8 === 1 (mod 8).
log('S7c 2-adic OO-filter on OO centers ((a1-b1)/8 mod 8, OO partner possible iff ===1):');
let ooPass = 0;
for (const c of ooCenters) {
  chk(c.a % 8n === 0n && c.b % 8n === 0n, 'S7c 8|a,b for OO center neg(' + c.p + ',' + c.q + ')');
  const ab = (c.a - c.b) / 8n;
  const pass = ((ab % 8n) + 8n) % 8n === 1n;
  if (pass) ooPass++;
  log('  neg(' + c.p + ',' + c.q + ') (a1-b1)/8 mod 8 = ' + ((ab % 8n) + 8n) % 8n + (pass ? '  -> OO partner 2-adically POSSIBLE' : '  -> OO partner IMPOSSIBLE (mod 8)'));
}
log('S7c OO centers passing 2-adic filter: ' + ooPass + '/' + ooCenters.length);
// S7d: EO centers admit OO partners 2-adically iff a1===b1 (mod 8) -- always true for EO (proof in item)
const eoCenters = centerList.filter(c => typeOf(c.n, c.d) === 'EO');
let eoOk = 0;
for (const c of eoCenters) { if (c.a % 8n === c.b % 8n) eoOk++; }
chk(eoOk === eoCenters.length, 'S7d EO centers a1===b1 mod 8 all');
log('S7d EO centers with a1===b1 (mod 8): ' + eoOk + '/' + eoCenters.length + ' (OO partner 2-adically unobstructed)');
// S7e: OE neg branches have b === 3 (mod 4) -> empty by K1951 T2 necessary structure; census has none
const oeCenters = centerList.filter(c => typeOf(c.n, c.d) === 'OE');
chk(oeCenters.length === 0, 'S7e no OE centers');
log('S7e OE centers among 51: ' + oeCenters.length + ' (OE neg branch: b=d^2-n^2 with n odd d even => b===3 mod 4 => empty by K1951 T2)');

// S8: neg(5,4) family completeness: partner equation reduces to Pell(10) d2^2-10*n2^2=1;
//     every hit for center neg(5,4) must be a Pell(10) solution (19+6*sqrt(10))^k, k=0,1,2,...
log('S8 neg(5,4) family completeness (partner eq reduces to Pell(10)):');
{
  if (CENTER_OVERRIDE && CENTER_OVERRIDE !== '5,4') { log('  (skipped: center override)'); }
  else {
  const c54 = centerList.find(c => c.p === 5n && c.q === 4n);
  chk(c54.a === 72n && c54.b === 80n, 'S8 neg(5,4) a1=72 b1=80');
  // Pell(10) orbit: (d,n)_{k+1} = (19 d_k + 60 n_k, 6 d_k + 19 n_k) from (1,0)
  const pell = [];
  let D = 1n, N = 0n;
  for (let k = 0; k < 40 && D <= BigInt(BOUND) * 1000n; k++) {
    pell.push(D.toString() + ',' + N.toString());
    const D2 = 19n * D + 60n * N, N2 = 6n * D + 19n * N;
    D = D2; N = N2;
  }
  const c54hits = hitRecords.filter(r => r.center === 'neg(5,4)');
  for (const r of c54hits) {
    chk(r.d2 * r.d2 - 10n * r.n2 * r.n2 === 1n, 'S8 Pell(10) ' + r.partner);
    const idx = pell.indexOf(r.d2.toString() + ',' + r.n2.toString());
    chk(idx >= 0, 'S8 closed-form index for ' + r.partner);
    log('  neg(5,4) x ' + r.partner + ' : Pell(10) OK, family index k=' + idx);
  }
  log('  Pell(10) orbit generated k=0..' + (pell.length - 1) + ' (up to d=' + pell[pell.length - 1].split(',')[0] + ')');
  }
}

log('TOTAL_BAD=' + BAD);
fs.mkdirSync(path.dirname(OUT), { recursive: true });
fs.writeFileSync(OUT, lines.join('\n') + '\n');
console.log(lines.join('\n'));
if (BAD > 0) process.exit(1);
