// e2_split_flip.js — E2 branch split theorem + flip characterization (s11 fast lane, 2026-12-09).
//
// THEORY proved on paper (see K-items); this kit machine-verifies and extends:
//   T1 (exact identity):  for every integer point (w,r) on a primitive branch,
//        pq*(r^2 - 9w^2) = sigma * 2 * C^2 * (w^2+1),
//        sigma=+1 pos / -1 neg, C = |p-q| (pos) / p+q (neg).
//        i.e. (r+3w)(r-3w) = sigma * 2*C^2*(w^2+1)/(pq)   [exact rational = integer].
//   T2 (odd covering):  for every odd prime power l^k || C:  l^k | (r+3w) or l^k | (r-3w)
//        (fully; because v_l((r+3w)(r-3w)) = 2k + v_l(w^2+1) >= 2k).
//   T3 (2-part):  v_2((r+3w)(r-3w)) = 1 + 2t + v_2(w^2+1) - v_2(pq), 2^t || C;
//        if 8 -| pq then 2^t covers one side as well.
//   T4 (neither obstruction): neither-side (C !| r+3w AND C !| r-3w) requires at least two
//        covering units split across the two sides, or 8|pq breaking 2-covering.
//        Corollaries: C odd prime power => neither impossible; C = 2^t with 8-|pq => impossible;
//        C = 1 => every point both-valid.
//   T5 (diagonality / orbit invariance): under the branch automorphism (label form)
//        w' = u*w + pq*v*r,  r' = (9pq + sigma*2C^2)*v*w + u*r   (u^2 - aL*bL*v^2 = 1),
//        s+ := r+3w and s- := r-3w transform as
//        s+' = (u + 3pqv) * s+  (mod C),   s-' = (u - 3pqv) * s-  (mod C),
//        with (u+3pqv)(u-3pqv) = 1 -+ 2pq*C^2*v^2 == 1 (mod C): both are units mod C.
//        Hence main-validity, flip-validity and neither-ness are ORBIT-INVARIANT
//        (K1946's UNIFORM observation explained; holds for all 110 branches since
//        aL = 9pq - 2C^2 > 0 automatically for any neg branch with points).
//   F  (flip characterization): for a main-valid point, flip-valid  <=>  C | 6w  <=>  C0 | w,
//        C0 = prod_{l^k || C} l^max(k - v_l(6), 0).  Moreover Q = {C0|w and C0|r} is
//        orbit-closed, so both-valid (quartet/family) orbits stay both-valid forever.
//
// Inputs (pinned): branches_110.txt (K1947 110-branch table), e2_w_census_span16m.log
// (K1947 668-row census), sweep_branches.log (K1946 orbit sweep: units + ghost orbits).
//
// Deterministic: no Date, no randomness (fixed MR bases, fixed rho ladder), BigInt only.
'use strict';
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const B = BigInt;
const zero = 0n, one = 1n, two = 2n, six = 6n;

const sha256file = f => crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const out = [];
const log = s => { out.push(s); console.log(s); };
let TOTAL_BAD = 0;
let TOTAL_OK = 0;
const bad = m => { TOTAL_BAD++; log('!!! BAD: ' + m); };
const ok = (cond, m) => { if (!cond) bad(m); else TOTAL_OK++; return cond; };

// ---------- BigInt helpers ----------
function isqrt(n) {
  if (n < two) return n;
  const bits = BigInt(n.toString(2).length);
  let x = one << (bits / two + one);
  let y = (x + n / x) >> one;
  while (y < x) { x = y; y = (x + n / x) >> one; }
  if (x * x > n) throw new Error('isqrt bug');
  return x;
}
const isSq = n => { if (n < zero) return null; const s = isqrt(n); return s * s === n ? s : null; };
const abs = x => (x < zero ? -x : x);
const gcdB = (x, y) => { x = abs(x); y = abs(y); while (y) { const t = x % y; x = y; y = t; } return x; };
function invMod(a, m) { // m > 1, gcd(a,m)=1
  a = ((a % m) + m) % m;
  let [r0, r1] = [m, a], [s0, s1] = [zero, one];
  while (r1 !== zero) { const q = r0 / r1; [r0, r1] = [r1, r0 - q * r1]; [s0, s1] = [s1, s0 - q * s1]; }
  if (r0 !== one) throw new Error('invMod: gcd != 1');
  return ((s0 % m) + m) % m;
}
function powMod(b, e, m) { b = ((b % m) + m) % m; let r = one % m; while (e > zero) { if (e & one) r = r * b % m; b = b * b % m; e >>= one; } return r; }

// ---------- factorization (Number domain, n <= 1e13 < 2^53) ----------
const SIEVE_LIMIT = 3500000;
const SIEVE = (() => {
  const lim = SIEVE_LIMIT, composite = new Uint8Array(lim + 1);
  for (let i = 2; i * i <= lim; i++) if (!composite[i]) for (let j = i * i; j <= lim; j += i) composite[j] = 1;
  const primes = []; for (let i = 2; i <= lim; i++) if (!composite[i]) primes.push(i);
  return primes;
})();
function factorNum(n) { // n: positive Number <= 1e13; returns Map Number->exp
  const f = new Map();
  for (const p of SIEVE) {
    if (p * p > n) break;
    while (n % p === 0) { f.set(p, (f.get(p) || 0) + 1); n /= p; }
  }
  if (n > 1) { if (n > SIEVE_LIMIT * SIEVE_LIMIT) throw new Error('factorNum: residual too big ' + n); f.set(n, (f.get(n) || 0) + 1); }
  return f;
}
function factorBig(n) { // positive BigInt <= 1e13
  return factorNum(Number(n));
}
function vOf(f, l) { return f.get(l) || 0; }

// ---------- quadratic congruence classes: solve x^2 = k (mod m), m >= 1 ----------
function tonelli(a, p) { // sqrt of a mod odd prime p (BigInt), or null
  a = ((a % p) + p) % p;
  if (a === zero) return zero;
  if (powMod(a, (p - one) / two, p) !== one) return null;
  if ((p % 4n) === 3n) return powMod(a, (p + one) / 4n, p);
  let q = p - one, s = 0n;
  while ((q & one) === zero) { q >>= one; s++; }
  let z = two;
  while (powMod(z, (p - one) / two, p) !== p - one) z++;
  let c = powMod(z, q, p), t = powMod(a, q, p), r = powMod(a, (q + one) / two, p), m = s;
  while (m > 0n) {
    let t2 = t, i = 0n;
    while (i < m && t2 !== one) { t2 = t2 * t2 % p; i++; }
    if (i === m) throw new Error('tonelli');
    const b = powMod(c, one << (m - i - one), p);
    m = i; c = b * b % p; t = t * c % p; r = r * b % p;
  }
  if ((r * r - a) % p !== zero) throw new Error('tonelli check');
  return r;
}
function sqrtModOddPow(l, e, k) { // x^2 = k mod l^e, l odd prime, k in [0, l^e); residues mod l^e or null
  const E = B(e);
  const mod = l ** E;
  k = ((k % mod) + mod) % mod;
  if (mod === one) return [zero];
  let v = 0, kk = k;
  while (kk % l === 0n && v < e) { kk /= l; v++; }
  if (v >= e) { // k = 0: x with v_l(x) >= ceil(e/2)
    const h = Math.ceil(e / 2), res = [];
    for (let j = 0; j < Number(l ** B(e - h)); j++) res.push(B(j) * l ** B(h));
    return res;
  }
  if (v % 2 === 1) return null;
  const h = v / 2, f = e - v, modf = l ** B(f), kf = ((k / l ** B(v)) % modf + modf) % modf;
  // y^2 = kf (mod l^f), kf unit
  let y0 = tonelli(kf, l);
  if (y0 === null) return null;
  const seeds = [y0, l - y0];
  let sols = seeds.map(y => ((y % l) + l) % l); // solutions mod l
  for (let j = 1; j < f; j++) { // Hensel lift mod l^j -> l^{j+1}
    const mj = l ** B(j), mk = l ** B(j + 1);
    const next = [];
    for (const y of sols) {
      const s = (y * y - kf) / mj; // integer
      const t = (((-s) % l + l) % l) * invMod((2n * y) % l, l) % l;
      next.push((y + t * mj) % mk);
    }
    sols = next;
  }
  return sols.map(y => (y * l ** B(h)) % mod);
}
function sqrtMod2Pow(e, k) { // x^2 = k mod 2^e, k in [0, 2^e); residues or null
  const mod = 2n ** B(e);
  k = ((k % mod) + mod) % mod;
  if (e === 0) return [zero];
  let v = 0, kk = k;
  while ((kk & one) === zero && v < e) { kk >>= one; v++; }
  if (v >= e) { const h = Math.ceil(e / 2), res = []; for (let j = 0; j < 2 ** (e - h); j++) res.push(B(j) * (2n ** B(h))); return res; }
  if (v % 2 === 1) return null;
  const h = v / 2, f = e - v, kf = (k >> B(v)) % (2n ** B(f)); // unit
  let sols;
  if (f === 1) sols = [one];
  else if (f === 2) { if (kf % 4n !== one) return null; sols = [one, 3n]; }
  else {
    if (kf % 8n !== one) return null;
    sols = [1n, 3n, 5n, 7n]; // mod 8
    for (let j = 3; j < f; j++) {
      const mj = 2n ** B(j), mk = 2n ** B(j + 1), next = [];
      for (const x of sols) {
        const s = (x * x - kf) / mj;
        if ((s & one) === zero) { next.push(x % mk, (x + mj) % mk); }
      }
      sols = next;
      if (sols.length === 0) return null;
    }
  }
  const modf = 2n ** B(f);
  return sols.map(y => ((y * (2n ** B(h))) % mod));
}
function solveQuadClasses(k, m) { // x^2 = k (mod m), m >= 1 BigInt <= 1e13; sorted residues, null if none, 'TOOMANY' if > 512
  m = abs(m);
  if (m === one) return [zero];
  k = ((k % m) + m) % m;
  const fm = factorBig(m);
  let combos = [[]];
  for (const [l, e] of fm) {
    let res;
    if (l === 2) res = sqrtMod2Pow(e, k % (2n ** B(e)));
    else res = sqrtModOddPow(B(l), e, k);
    if (res === null) return null;
    const modp = B(l) ** B(e);
    const nc = [];
    for (const c of combos) for (const r of res) nc.push([...c, r % modp]);
    combos = nc;
    if (combos.length > 512) return 'TOOMANY';
  }
  const mods = [...fm].map(([l, e]) => B(l) ** B(e));
  const M = mods.reduce((a, b) => a * b, one);
  if (M !== m) throw new Error('CRT mod mismatch');
  const residues = combos.map(cs => {
    let x = zero;
    for (let i = 0; i < cs.length; i++) {
      const Mi = M / mods[i];
      x += cs[i] * Mi % M * invMod(Mi, mods[i]);
    }
    return x % M;
  });
  residues.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
  const uniq = [...new Set(residues.map(x => x.toString()))].map(B);
  uniq.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
  return uniq;
}
function solveQuad(k, m) {
  return solveQuadClasses(k, m);
}

// ---------- parse inputs ----------
const DIR = __dirname;
const PIN = {
  'branches_110.txt': 'e9935149076205fe3ac390981f2d36e322cb132bd823133522a23b19808dcbc6',
  'e2_w_census_span16m.log': 'ef6249ba1dbf8349ff06eaa9295cb0baab75e5ad1a9d6173df26c00702f84b57',
  'sweep_branches.log': '60fd160110932be3043ab38068922ef4fe99e5dacd19e836c2e4b76fe807bcad',
};
log('== S0: inputs ==');
for (const [f, h] of Object.entries(PIN)) {
  const got = sha256file(path.join(DIR, f));
  ok(got === h, `pin ${f}: ${got}`);
  log(`pin ${f}: sha256 OK (${h.slice(0, 16)}...)`);
}
const branchLines = fs.readFileSync(path.join(DIR, 'branches_110.txt'), 'utf8').split('\n').filter(l => l && !l.startsWith('#'));
const BR = [];
for (const line of branchLines) {
  const m = line.match(/^(\d+) \| \((-?\d+),(-?\d+)\) \| (\d+):(\d+) \| (pos|neg)\((\d+),(\d+)\) \| (\d+)$/);
  if (!m) { bad('branch line parse: ' + line); continue; }
  BR.push({ span: B(m[1]), w: B(m[2]), r: B(m[3]), type: m[6], p: B(m[7]), q: B(m[8]), pts: Number(m[9]) });
}
log(`branches parsed: ${BR.length}`);
const censusLines = fs.readFileSync(path.join(DIR, 'e2_w_census_span16m.log'), 'utf8').split('\n').filter(l => l.startsWith('('));
const CEN = [];
for (const line of censusLines) {
  const m = line.match(/^\((-?\d+),(-?\d+),(-?\d+),(\d+)\)$/);
  if (!m) { bad('census line parse: ' + line); continue; }
  CEN.push({ d1: B(m[1]), d2: B(m[2]), r: B(m[3]), span: B(m[4]) });
}
log(`census rows parsed: ${CEN.length}`);
ok(BR.length === 110, 'branch count 110');
ok(CEN.length === 668, 'census count 668');

// ---------- branch constants ----------
for (const b of BR) {
  const { type, p, q } = b;
  b.pq = p * q;
  b.C = type === 'pos' ? abs(p - q) : p + q;
  const C2 = b.C * b.C;
  b.aL = type === 'pos' ? 9n * b.pq + 2n * C2 : 9n * b.pq - 2n * C2;
  b.bL = b.pq;
  b.cL = type === 'pos' ? -2n * C2 : 2n * C2;
  b.sigma = type === 'pos' ? one : -one;
  ok(b.aL + b.cL === 9n * b.bL, `${b.type}(${b.p},${b.q}): a+c != 9b`);
  if (type === 'neg') ok(b.aL > zero, `neg(${p},${q}): aL <= 0`);
  b.factC = b.C === one ? new Map() : factorBig(b.C);
  // C0 = prod l^max(k - v_l(6), 0)
  b.C0 = one;
  for (const [l, k] of b.factC) {
    const v6 = (l === 2 || l === 3) ? 1 : 0;
    b.C0 *= B(l) ** B(Math.max(k - v6, 0));
  }
  b.units = b.factC.size; // distinct prime factors of C (covering units; 2 counts iff t>=1)
  b.v2pq = 0; { let x = b.pq; while ((x & one) === zero) { x >>= one; b.v2pq++; } }
}
const posCount = BR.filter(b => b.type === 'pos').length;
log(`branch types: pos ${posCount}, neg ${BR.length - posCount}`);

// ---------- S1: min rows on-branch + census matching ----------
log('== S1: branch equations + census matching ==');
for (const b of BR) {
  ok(b.aL * b.w * b.w - b.bL * b.r * b.r === b.cL, `${b.type}(${b.p},${b.q}) min row off-branch`);
}
const rowBranch = new Array(CEN.length).fill(null);
for (let i = 0; i < CEN.length; i++) {
  const c = CEN[i];
  const w = c.d1 - c.d2;
  c.w = w;
  let hits = [];
  for (let j = 0; j < BR.length; j++) {
    const b = BR[j];
    if (b.aL * w * w - b.bL * c.r * c.r === b.cL) hits.push(j);
  }
  if (!ok(hits.length === 1, `census row ${i}: match count ${hits.length}`)) continue;
  rowBranch[i] = hits[0];
}
for (const b of BR) {
  const n = rowBranch.filter(j => j !== null && BR[j] === b).length;
  ok(n === b.pts, `${b.type}(${b.p},${b.q}): rows ${n} != #pts ${b.pts}`);
}
log(`census rows matched uniquely; #pts agree on all branches (total ${rowBranch.filter(x => x !== null).length})`);

// ---------- S2: exact identity ----------
log('== S2: exact identity pq*(r^2-9w^2) = sigma*2*C^2*(w^2+1) ==');
let s2n = 0;
for (let i = 0; i < CEN.length; i++) {
  const c = CEN[i], b = BR[rowBranch[i]];
  if (!b) continue;
  const lhs = b.pq * (c.r * c.r - 9n * c.w * c.w);
  const rhs = b.sigma * 2n * b.C * b.C * (c.w * c.w + one);
  ok(lhs === rhs, `identity fails at row ${i} (${c.d1},${c.d2},${c.r})`);
  s2n++;
}
log(`exact identity verified on ${s2n}/668 census rows`);

// ---------- S3: unified criterion + closed-form d2 ----------
log('== S3: unified criterion C|(r+3w) + closed-form d2 ==');
let s3n = 0;
for (let i = 0; i < CEN.length; i++) {
  const c = CEN[i], b = BR[rowBranch[i]];
  if (!b) continue;
  ok((c.r + 3n * c.w) % b.C === zero, `criterion fails at row ${i}`);
  // closed form d2
  const { p, q, type } = b;
  let d2a, d2b;
  if (type === 'pos') {
    d2a = (p * c.r + c.w * (p + 2n * q)) / (p - q);
    d2b = -(q * c.r + c.w * (2n * p + q)) / (p - q);
  } else {
    d2a = (q * c.r + c.w * (q - 2n * p)) / (p + q);
    d2b = (p * c.r + c.w * (p - 2n * q)) / (p + q);
  }
  ok(c.d2 === d2a || c.d2 === d2b, `closed-form d2 fails at row ${i}`);
  ok(c.d1 === c.w + c.d2, `d1 != w + d2 at row ${i}`);
  s3n++;
}
log(`criterion + closed form verified on ${s3n}/668 rows`);

// ---------- S4: flip characterization ----------
log('== S4: flip <=> C|6w <=> C0|w (main-valid rows) ==');
let s4n = 0, s4flip = 0;
for (let i = 0; i < CEN.length; i++) {
  const c = CEN[i], b = BR[rowBranch[i]];
  if (!b) continue;
  const flip = (c.r - 3n * c.w) % b.C === zero;
  const c6w = (6n * c.w) % b.C === zero;
  const c0w = c.w % b.C0 === zero;
  ok(flip === c6w && flip === c0w, `S4 mismatch at row ${i} (${c.w},${c.r})`);
  if (flip) s4flip++;
  s4n++;
}
log(`flip <=> C|6w <=> C0|w verified on ${s4n}/668 rows (flip-valid rows: ${s4flip})`);

// ---------- S5: flip dichotomy + the 19 ----------
log('== S5: flip dichotomy table ==');
const FAMILY = new Set(['pos(2,1)', 'neg(5,4)', 'pos(37,1)', 'pos(1405,37)', 'pos(53353,1405)']);
const QUARTET = new Set(['neg(53,41)', 'pos(65,29)', 'neg(33973,17876)', 'pos(16690,593)', 'neg(65,41)', 'pos(89,17)', 'neg(46804,28013)', 'pos(21865,3074)', 'neg(548,325)', 'neg(221425,141121)', 'neg(51965329,26995669)']);
const allValid = [], noneValid = [], mixed = [];
for (const b of BR) {
  const rows = CEN.filter((c, i) => rowBranch[i] !== null && BR[rowBranch[i]] === b);
  b.rows = rows;
  b.flipRows = rows.filter(c => (c.r - 3n * c.w) % b.C === zero);
  if (b.flipRows.length === rows.length) allValid.push(b);
  else if (b.flipRows.length === 0) noneValid.push(b);
  else mixed.push(b);
}
log(`dichotomy: all-flip ${allValid.length}, none-flip ${noneValid.length}, mixed ${mixed.length}`);
for (const b of mixed) log(`  mixed: ${b.type}(${b.p},${b.q}) flip ${b.flipRows.length}/${b.rows.length}  C=${b.C} C0=${b.C0}`);
const anchor = (name, n, d) => {
  const b = BR.find(x => `${x.type}(${x.p},${x.q})` === name);
  if (!ok(b, 'anchor missing ' + name)) return;
  ok(b.rows.length === n && b.flipRows.length === d, `anchor ${name}: ${b.rows.length}/${b.flipRows.length} != ${n}/${d}`);
  log(`  anchor ${name}: ${b.flipRows.length}/${b.rows.length} OK`);
};
anchor('pos(2,1)', 44, 44); anchor('neg(53,41)', 8, 8); anchor('neg(52,29)', 12, 0);
anchor('neg(5,4)', 76, 36); anchor('pos(37,1)', 12, 8);
log(`tau anchors: pos(2,1)=3/1, pos(37,1)=19/18, neg(53,41)=-6/47, neg(25,13)=-6/19 (K1946/K1974)`);
log('all-flip branches (19 expected):');
for (const b of allValid) {
  const pts = b.rows.map(c => [c.w, c.r]);
  const gcdw = pts.map(x => abs(x[0])).reduce((a, x) => gcdB(a, x), zero);
  const gcdr = pts.map(x => abs(x[1])).reduce((a, x) => gcdB(a, x), zero);
  const allC0w = pts.every(x => x[0] % b.C0 === zero);
  const allC0r = pts.every(x => x[1] % b.C0 === zero);
  const name = `${b.type}(${b.p},${b.q})`;
  const tags = [FAMILY.has(name) ? 'family' : '', QUARTET.has(name) ? 'quartet' : ''].filter(Boolean).join(',') || '-';
  const { p, q, type } = b;
  let tau;
  if (type === 'pos') { const g = gcdB(p + q, p - q) || one; tau = `${(p + q) / g}/${abs((p - q) / g)}`; }
  else { const g = gcdB(p - q, p + q) || one; tau = `-${(p - q) / g}/${(p + q) / g}`; }
  log(`  ${name}  C=${b.C}  C0=${b.C0}  tau=${tau}  allC0|w=${allC0w} allC0|r=${allC0r}  gcd|w|=${gcdw} gcd|r|=${gcdr}  [${tags}]`);
}

// ---------- S6: odd covering + 2-part identity ----------
log('== S6: odd covering (T2) + 2-part valuation (T3) ==');
let s6rows = 0, s6pp = 0;
for (let i = 0; i < CEN.length; i++) {
  const c = CEN[i], b = BR[rowBranch[i]];
  if (!b) continue;
  const sp = c.r + 3n * c.w, sm = c.r - 3n * c.w;
  const prod = sp * sm;
  for (const [l, k] of b.factC) {
    if (l === 2) continue;
    const lk = B(l) ** B(k);
    ok(prod % lk === zero, `T2 valuation: l^k !| s+s- at row ${i}`);
    ok(sp % lk === zero || sm % lk === zero, `T2 covering fails at row ${i}, l^k=${lk}`);
    s6pp++;
  }
  // 2-part exact valuation
  const t = vOf(b.factC, 2);
  let v2w2p1 = 0; { let x = c.w * c.w + one; while ((x & one) === zero) { x >>= one; v2w2p1++; } }
  let v2prod = 0; { let x = prod; while ((x & one) === zero && x !== zero) { x >>= one; v2prod++; } }
  ok(v2prod === 1 + 2 * t + v2w2p1 - b.v2pq, `T3 2-part valuation at row ${i}: ${v2prod} != ${1 + 2 * t + v2w2p1 - b.v2pq}`);
  s6rows++;
}
log(`T2 odd covering verified: ${s6rows} rows x all odd prime powers (${s6pp} checks); T3 exact 2-part valuation ${s6rows} rows`);

// ---------- S7: neither classification (T4) ----------
log('== S7: neither-side classification of 110 branches ==');
let nImp = 0, nPoss = 0;
const possList = [];
for (const b of BR) {
  const oddPrimes = [...b.factC].filter(([l]) => l !== 2).length;
  const isOddPP = b.C !== one && oddPrimes === 1 && !b.factC.has(2);
  const isPure2 = b.C !== one && oddPrimes === 0 && b.factC.has(2);
  let impossible = false, why = '';
  if (b.C === one) { impossible = true; why = 'C=1 (all both-valid)'; }
  else if (isOddPP) { impossible = true; why = 'C odd prime power'; }
  else if (isPure2 && b.v2pq <= 2) { impossible = true; why = 'C=2^t, 8-|pq'; }
  b.neitherImpossible = impossible;
  if (impossible) nImp++; else { nPoss++; possList.push(`${b.type}(${b.p},${b.q}) C=${b.C}`); }
}
log(`neither impossible by theory: ${nImp} branches; possible in principle: ${nPoss} branches`);
log(`possible-in-principle (C has >=2 covering units or 8|pq): ${possList.length} branches`);
for (const s of possList) log(`  POSSIBLE: ${s}`);

// ---------- S8: sweep units, label units, orbit invariance (T5) ----------
log('== S8: orbit invariance (T5) on the 19 K1946-swept branches ==');
const sweepText = fs.readFileSync(path.join(DIR, 'sweep_branches.log'), 'utf8');
const headerRe = /^===== (pos|neg)\((\d+),(\d+)\): (\d+)w\^2 - (\d+)r\^2 = (-?\d+) =====$/gm;
const headers = [...sweepText.matchAll(headerRe)];
const sweepBlocks = headers.map((m, i) => sweepText.slice(m.index, i + 1 < headers.length ? headers[i + 1].index : sweepText.length));
const sweepData = [];
for (const blk of sweepBlocks) {
  const hm = blk.match(/^===== (pos|neg)\((\d+),(\d+)\): (\d+)w\^2 - (\d+)r\^2 = (-?\d+) =====/);
  if (!hm) { bad('sweep block header: ' + blk.slice(0, 40)); continue; }
  const d = { type: hm[1], p: B(hm[2]), q: B(hm[3]), aR: B(hm[4]), bR: B(hm[5]), cR: B(hm[6]), ghosts: [], orbits: 0, reps: [] };
  const um = blk.match(/unit u=(\d+) v=(\d+)/);
  if (um) { d.u = B(um[1]); d.v = B(um[2]); }
  const tm = blk.match(/TOTAL: (\d+) orbits/);
  if (tm) d.orbits = Number(tm[1]);
  for (const om of blk.matchAll(/orbit \((-?\d+),(-?\d+)\): \d+ window members, reconstructing 0 \(none\)/g)) d.ghosts.push([B(om[1]), B(om[2])]);
  const rm = blk.match(/reconstructing orbit reps: (.*)/);
  if (rm) d.reps = rm[1].split('|').map(s => s.trim().split(',').map(B));
  sweepData.push(d);
}
log(`sweep blocks parsed: ${sweepData.length} (expect 19)`);
ok(sweepData.length === 19, 'sweep block count');
const labelUnitOf = b => {
  const d = sweepData.find(s => s.type === b.type && ((s.p === b.p && s.q === b.q) || (s.p === b.q && s.q === b.p)));
  if (!d || !d.u) return null;
  const g = b.aL / d.aR;
  if (d.bR * g !== b.bL || d.cR * g !== b.cL) { bad(`reduced/label scale mismatch ${b.type}(${b.p},${b.q})`); return null; }
  let u = d.u, v = d.v, DR = d.aR * d.bR;
  let guard = 0;
  while (v % g !== zero) {
    const u2 = u * u + DR * v * v, v2 = two * u * v;
    u = u2; v = v2;
    if (++guard > 6) { bad(`unit scaling did not converge ${b.type}(${b.p},${b.q})`); return null; }
  }
  v = v / g;
  if (u * u - b.aL * b.bL * v * v !== one) { bad(`label unit check fails ${b.type}(${b.p},${b.q})`); return null; }
  return [u, v];
};
const classify = (b, w, r) => {
  const main = (r + 3n * w) % b.C === zero, flip = (r - 3n * w) % b.C === zero;
  return main && flip ? 'both' : main ? 'main' : flip ? 'flip' : 'neither';
};
let s8walks = 0, s8orbits = 0;
for (const d of sweepData) {
  const b = BR.find(x => x.type === d.type && ((x.p === d.p && x.q === d.q) || (x.p === d.q && x.q === d.p)));
  if (!ok(b, `sweep branch ${d.type}(${d.p},${d.q}) not in table`)) continue;
  const lu = labelUnitOf(b);
  if (!lu) continue;
  const [u, v] = lu;
  b.unit = lu;
  const lp = u + 3n * b.pq * v, lm = u - 3n * b.pq * v;
  ok(gcdB(lp, b.C) === one && gcdB(lm, b.C) === one, `lambda not unit mod C: ${b.type}(${b.p},${b.q})`);
  ok((((lp * lm - one) % b.C) === zero), `lambda+ * lambda- != 1 mod C: ${b.type}(${b.p},${b.q})`);
  const act = (w, r) => [u * w + b.bL * v * r, b.aL * v * w + u * r];
  const actInv = (w, r) => [u * w - b.bL * v * r, u * r - b.aL * v * w];
  const seeds = [];
  const seenPt = new Set();
  for (const c of b.rows) { const k = `${c.w},${c.r}`; if (!seenPt.has(k)) { seenPt.add(k); seeds.push([c.w, c.r, 'census']); } }
  for (const [w, r] of d.ghosts) seeds.push([w, r, 'ghost']);
  for (const [w0, r0, kind] of seeds) {
    let cls = null;
    const sp0 = (((r0 + 3n * w0) % b.C) + b.C) % b.C, sm0 = (((r0 - 3n * w0) % b.C) + b.C) % b.C;
    for (let k = -6; k <= 6; k++) {
      let w = w0, r = r0;
      const f = k >= 0 ? act : actInv;
      for (let s = 0; s < Math.abs(k); s++) { const nx = f(w, r); w = nx[0]; r = nx[1]; }
      ok(b.aL * w * w - b.bL * r * r === b.cL, `walked point off-branch ${b.type}(${b.p},${b.q}) k=${k}`);
      const c2 = classify(b, w, r);
      if (cls === null) cls = c2; else ok(c2 === cls, `validity not orbit-constant ${b.type}(${b.p},${b.q}) seed (${w0},${r0}) k=${k}: ${cls} vs ${c2}`);
      // diagonal congruence
      const spp = (((r + 3n * w) % b.C) + b.C) % b.C, smp = (((r - 3n * w) % b.C) + b.C) % b.C;
      const lpp = powMod(lp, B(abs(k)), b.C === one ? one : b.C), lmp = powMod(lm, B(abs(k)), b.C === one ? one : b.C);
      const expectP = k >= 0 ? (sp0 * lpp) % (b.C === one ? one : b.C) : (sp0 * invMod(lpp, b.C === one ? one : b.C)) % (b.C === one ? one : b.C);
      const expectM = k >= 0 ? (sm0 * lmp) % (b.C === one ? one : b.C) : (sm0 * invMod(lmp, b.C === one ? one : b.C)) % (b.C === one ? one : b.C);
      ok(spp === ((expectP % b.C) + b.C) % b.C, `diagonal s+ congruence fails ${b.type}(${b.p},${b.q}) k=${k}`);
      ok(smp === ((expectM % b.C) + b.C) % b.C, `diagonal s- congruence fails ${b.type}(${b.p},${b.q}) k=${k}`);
      s8walks++;
    }
    s8orbits++;
    if (kind === 'ghost') {
      ok(cls !== 'main', `ghost seed (${w0},${r0}) is main-valid?!`);
      if (cls === 'neither') {
        // T4: neither requires >= 2 covering units in C (or 8|pq); forbidden on single-unit C
        ok(b.units >= 2 || b.v2pq >= 3, `ghost NEITHER on single-unit-C branch ${b.type}(${b.p},${b.q}) (T4 violation)`);
        log(`  ghost orbit ${b.type}(${b.p},${b.q}) seed (${w0},${r0}): class=neither (T4 multi-unit C=${b.C})`);
      } else {
        log(`  ghost orbit ${b.type}(${b.p},${b.q}) seed (${w0},${r0}): class=${cls} (T2 prediction: flip)`);
      }
    }
  }
}
log(`T5 orbit walks: ${s8walks} point-checks over ${s8orbits} seed-orbits (19 branches); validity orbit-constant, diagonal congruences exact`);

// ---------- S9: ghost-orbit neither census on the 6 fully-swept branches ----------
log('== S9: complete neither census on fully-swept branches ==');
for (const d of sweepData) {
  if (d.orbits === 0) continue;
  const b = BR.find(x => x.type === d.type && ((x.p === d.p && x.q === d.q) || (x.p === d.q && x.q === d.p)));
  if (!b) continue;
  const ghostClasses = d.ghosts.map(([w, r]) => classify(b, w, r));
  for (let gi = 0; gi < ghostClasses.length; gi++) {
    if (ghostClasses[gi] === 'neither')
      ok(b.units >= 2 || b.v2pq >= 3, `swept branch ${b.type}(${b.p},${b.q}) ghost neither on single-unit C (T4 violation)`);
  }
  log(`  ${b.type}(${b.p},${b.q}): ${d.orbits} orbits total (complete window sweep), ghost orbits: ${d.ghosts.length} -> classes {${[...new Set(ghostClasses)].join(',')}}`);
}

// ---------- S10: in-box full enumeration (classes) + neither search ----------
log('== S10: in-box full branch-point enumeration (107 via classes + 3 special) ==');
const W = B(33073696), R = B(44000000);
let s10branches = 0, s10neither = 0, s10main = 0, s10fliponly = 0, s10both = 0;
const neitherFound = [];
for (const b of BR) {
  const name = `${b.type}(${b.p},${b.q})`;
  let points = null;
  if (name === 'neg(1,1)') {
    // finite branch w^2 - r^2 = 8: divisor pairs (w-r)(w+r) = 8, both factors same parity
    points = [];
    const N = b.cL; // 8
    for (let d = 1n; d * d <= abs(N); d++) {
      if (N % d !== zero) continue;
      for (const [a, e] of [[d, N / d], [N / d, d], [-d, -N / d], [-N / d, -d]]) {
        if ((a + e) % two !== zero) continue;
        points.push([(a + e) / two, (e - a) / two]);
      }
    }
  } else if (b.unit) {
    // unit-walk enumeration (pos(2,1), neg(5,4) and other swept branches could use it; we use it
    // only for the two high-cost branches; completeness borrows K1946 full window sweeps)
    if (name === 'pos(2,1)' || name === 'neg(5,4)') {
      const [u, v] = b.unit;
      const act = (w, r) => [u * w + b.bL * v * r, b.aL * v * w + u * r];
      const actInv = (w, r) => [u * w - b.bL * v * r, u * r - b.aL * v * w];
      const seeds = name === 'pos(2,1)' ? [[0n, 1n]] : [[3n, 0n], [7n, 6n], [7n, -6n]];
      points = [];
      for (const [w0, r0] of seeds) {
        for (const f of [act, actInv]) {
          let w = w0, r = r0;
          for (let k = 0; k < 40; k++) {
            if (abs(w) <= W && abs(r) <= R) points.push([w, r]);
            const nx = f(w, r); w = nx[0]; r = nx[1];
            if (abs(w) > W * 100n && abs(r) > R * 100n) break;
          }
        }
      }
      points.push(...points.map(([w, r]) => [-w, -r]));
    }
  }
  if (!points) {
    // class-based enumeration
    const g0 = gcdB(b.aL, b.bL);
    if (!ok(b.cL % g0 === zero, `${name}: g0 !| cL`)) continue;
    const m = b.bL / g0, A = b.aL / g0, Cc = b.cL / g0;
    let classes;
    if (m === one) classes = [zero];
    else {
      if (A % m === zero) { bad(`${name}: gcd(A,m) != 1 (A divisible by m)`); continue; }
      const k = (Cc * invMod(A, m)) % m;
      classes = solveQuad(k, m);
      if (classes === 'TOOMANY') { log(`  ${name}: classes >512, SKIPPED`); continue; }
      if (classes === null) { bad(`${name}: no classes but branch has census points`); continue; }
    }
    // w bound: aL w^2 - cL = bL r^2 <= bL R^2  =>  |w| <= isqrt((bL R^2 + cL)/aL), also |w| <= W
    let wmax = W;
    const num = b.bL * R * R + b.cL;
    if (num > zero) { const wm = isqrt(num / b.aL); if (wm < wmax) wmax = wm; }
    const cost = Number((2n * wmax * B(classes.length)) / m);
    if (cost > 30000000) { log(`  ${name}: cost ${cost} > cap, SKIPPED`); continue; }
    points = [];
    for (const c of classes) {
      // enumerate w = c + j*m with |w| <= wmax
      const jmin = -((wmax + c) / m) - one;
      const jmax = (wmax - c) / m + one;
      for (let j = jmin; j <= jmax; j++) {
        const w = c + j * m;
        if (w > wmax || w < -wmax) continue;
        const X = b.aL * w * w - b.cL;
        if (X < zero) continue;
        if (X % b.bL !== zero) { bad(`${name}: class candidate fails divisibility`); continue; }
        const r2 = X / b.bL;
        const s = isSq(r2);
        if (s === null) continue;
        if (s > R) continue;
        points.push([w, s]);
        if (s !== zero) points.push([w, -s]);
      }
    }
  }
  // dedupe
  const ptSet = new Set(points.map(([w, r]) => `${w},${r}`));
  const pts = [...ptSet].map(s => s.split(',').map(B));
  // verify all on-branch + in-box
  for (const [w, r] of pts) {
    ok(b.aL * w * w - b.bL * r * r === b.cL, `${name}: enumerated point off-branch`);
    ok(abs(w) <= W && abs(r) <= R, `${name}: enumerated point out of box`);
  }
  // classify
  let nMain = 0, nFlip = 0, nBoth = 0, nNeither = 0, nFlipOnly = 0;
  for (const [w, r] of pts) {
    const cl = classify(b, w, r);
    if (cl === 'both') { nBoth++; s10both++; }
    else if (cl === 'main') { nMain++; s10main++; }
    else if (cl === 'flip') { nFlipOnly++; s10fliponly++; }
    else { nNeither++; s10neither++; neitherFound.push({ b, w, r }); }
  }
  // set equality: main-valid points == census points of branch
  const censusPts = new Set(b.rows.map(c => `${c.w},${c.r}`));
  const mainPts = new Set(pts.filter(([w, r]) => (r + 3n * w) % b.C === zero).map(([w, r]) => `${w},${r}`));
  const eq = censusPts.size === mainPts.size && [...censusPts].every(x => mainPts.has(x));
  ok(eq, `${name}: census point set != enumerated main-valid set (${censusPts.size} vs ${mainPts.size})`);
  // flip-only set == flips of census main-only points
  const mainOnlyCensus = b.rows.filter(c => (c.r - 3n * c.w) % b.C !== zero).map(c => `${c.w},${-c.r}`);
  const flipSet = new Set(pts.filter(([w, r]) => (r + 3n * w) % b.C !== zero && (r - 3n * w) % b.C === zero).map(([w, r]) => `${w},${r}`));
  const eqf = mainOnlyCensus.every(x => flipSet.has(x));
  ok(eqf, `${name}: flip-only set != flips of census main-only rows`);
  s10branches++;
  log(`  ${name}: pts=${pts.length} main-only=${nMain} flip-only=${nFlipOnly} both=${nBoth} neither=${nNeither}${eq ? '' : ' SET-MISMATCH'}`);
}
log(`in-box enumeration complete on ${s10branches}/110 branches; totals: main-only ${s10main}, flip-only ${s10fliponly}, both ${s10both}, NEITHER ${s10neither}`);
if (neitherFound.length) {
  log('NEITHER POINTS FOUND (first-ever; T4 multi-unit mechanism):');
  for (const { b, w, r } of neitherFound) log(`  ${b.type}(${b.p},${b.q}) (${w},${r})  C=${b.C}  s+=${r + 3n * w}  s-=${r - 3n * w}`);
} else log('no in-box neither-side points on any enumerated branch');

// ---------- S10b: orbit-constancy of neither points (T5 on a neither orbit) ----------
log('== S10b: neither-orbit walks (T5) ==');
for (const { b, w, r } of neitherFound) {
  if (!b.unit) { log(`  ${b.type}(${b.p},${b.q}) (${w},${r}): no unit available (sweep branch only), walk skipped`); continue; }
  const [u, v] = b.unit;
  const lp = u + 3n * b.pq * v, lm = u - 3n * b.pq * v;
  const act = (x, y) => [u * x + b.bL * v * y, b.aL * v * x + u * y];
  const actInv = (x, y) => [u * x - b.bL * v * y, u * y - b.aL * v * x];
  const sp0 = (((r + 3n * w) % b.C) + b.C) % b.C, sm0 = (((r - 3n * w) % b.C) + b.C) % b.C;
  let allNeither = true;
  for (let k = -6; k <= 6; k++) {
    let x = w, y = r;
    const f = k >= 0 ? act : actInv;
    for (let s = 0; s < Math.abs(k); s++) { const nx = f(x, y); x = nx[0]; y = nx[1]; }
    ok(b.aL * x * x - b.bL * y * y === b.cL, `neither-walked point off-branch ${b.type}(${b.p},${b.q}) k=${k}`);
    const c2 = classify(b, x, y);
    if (c2 !== 'neither') allNeither = false;
    const spp = (((y + 3n * x) % b.C) + b.C) % b.C, smp = (((y - 3n * x) % b.C) + b.C) % b.C;
    const lpp = powMod(lp, B(Math.abs(k)), b.C), lmp = powMod(lm, B(Math.abs(k)), b.C);
    const eP = k >= 0 ? sp0 * lpp : sp0 * invMod(lpp, b.C);
    const eM = k >= 0 ? sm0 * lmp : sm0 * invMod(lmp, b.C);
    ok(spp === ((eP % b.C) + b.C) % b.C, `neither diagonal s+ fails k=${k}`);
    ok(smp === ((eM % b.C) + b.C) % b.C, `neither diagonal s- fails k=${k}`);
  }
  ok(allNeither, `neither orbit not constant on ${b.type}(${b.p},${b.q})`);
  if (allNeither) log(`  ${b.type}(${b.p},${b.q}) (${w},${r}): orbit neither-constant over k in [-6,6], diagonal congruences exact (T5)`);
}

// ---------- S11: neg sign structure ----------
log('== S11: neg branch label structure ==');
let s11ok = 0;
for (const b of BR) if (b.type === 'neg') {
  const hi = b.p > b.q ? b.p : b.q, lo = b.p > b.q ? b.q : b.p;
  ok(hi < 2n * lo, `neg(${b.p},${b.q}): p/q >= 2 (aL<=0 would give no points)`);
  s11ok++;
}
log(`all ${s11ok} neg branches have p/q in (1/2, 2): 9pq - 2(p+q)^2 > 0 (T5 applies to all 110)`);

// ---------- summary ----------
log('== SUMMARY ==');
log(`assertions passed: ${TOTAL_OK}, failed: ${TOTAL_BAD}`);
log(`TOTAL_BAD = ${TOTAL_BAD}`);
log(TOTAL_BAD === 0 ? 'ALL CHECKS PASS' : 'FAILURES PRESENT');
if (process.argv[2] === '--write') {
  fs.writeFileSync(path.join(__dirname, '..', 'output', process.argv[3] || 'run.log'), out.join('\n') + '\n');
}
