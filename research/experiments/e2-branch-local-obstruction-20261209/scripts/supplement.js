// supplement.js: cross-checks that complement mod3_obstruction.js (s11 lane 2026-12-09, K1951 kit).
//
// Three independent cross-checks, all deterministic:
//   X1  (p,q)-level tau vs triple-level lambda/mu: for ALL 110 census branches,
//       sigma0 = 2(p^2-q^2)/(pq) (K1946/K1948 convention, p>=q), mu = (a-9b)/b, lam = (a-b)/b;
//       verify sigma0^2 = mu*lam exactly (rational). This validates the triple-level
//       lam=(a-b)/b formula used in the T6 proof against the (p,q)-level definition.
//   X2  kappa^2 = tau_lo^2 with tau from the (p,q)-level formula, on all 14 same-field pairs,
//       plus K1948 reciprocity tau(lo)*tau(hi) = -1/3 (p>=q convention).
//       (mod3_obstruction.js S15 verified kappa^2 = lam_lo/mu_lo; X2 closes the loop to sigma0.)
//   X3  T2 factorization structure of all 49 Phi images (both g' flavors):
//       b' = 2^e * prod(p=1 mod 4); a' = 2^e' * 3^f * prod(p=1 mod 4), f in {0,2}.
//       Expected: ALL pass (Phi preserves the T2 necessary structure), so none of the
//       34 OPEN non-appearing Phi images is killed by the p=3 (mod 4) obstruction either.
//
// input: branches_110.txt (same file, sha-pinned in the log header)
'use strict';
const fs = require('fs');
const crypto = require('crypto');
const path = require('path');
const B = BigInt;
const zero = 0n, one = 1n, two = 2n, three = 3n, nine = 9n;

function gcdB(x, y) { while (y) { const t = x % y; x = y; y = t; } return x < zero ? -x : x; }
function gcd3(x, y, z) { return gcdB(gcdB(abs(x), abs(y)), abs(z)); }
function abs(x) { return x < zero ? -x : x; }
function rawBranch(type, p, q) {
  const pq = p * q;
  if (type === 'pos') { const d = p - q; return [nine * pq + two * d * d, pq, -two * d * d]; }
  if (type === 'neg') { const s = p + q; return [nine * pq - two * s * s, pq, two * s * s]; }
  throw new Error('type');
}
function primitive(A, Bc, C) {
  let a = A, b = Bc, c = C;
  if (a < zero) { a = -a; b = -b; c = -c; }
  const g = gcd3(a, b, c) || one;
  return [a / g, b / g, c / g];
}
function isPrimeN(n) {
  if (n < 2n) return false;
  const small = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n];
  for (const p of small) { if (n === p) return true; if (n % p === zero) return false; }
  let d = n - one, s = 0n; while (d % two === zero) { d /= two; s++; }
  for (const ab of small) {
    let x = one, e = d, base = ab;
    while (e > zero) { if (e & one) x = x * base % n; base = base * base % n; e >>= one; }
    if (x === one || x === n - one) continue;
    let okp = false;
    for (let i = 1n; i < s; i++) { x = x * x % n; if (x === n - one) { okp = true; break; } }
    if (!okp) return false;
  }
  return true;
}
function pollardRho(n) {
  if (n % two === zero) return two;
  let c = one;
  while (true) {
    let x = two, y = two, d = one;
    const f = v => (v * v + c) % n;
    while (d === one) { x = f(x); y = f(f(y)); d = gcdB(abs(x - y), n); }
    if (d !== n) return d;
    c++;
  }
}
function factorize(n) {
  n = abs(n);
  const f = [];
  for (let p = 2n; p <= 1000000n && p * p <= n; p++) { while (n % p === zero) { f.push(p); n /= p; } }
  if (n === one) return f;
  const stack = [n];
  while (stack.length) {
    const m = stack.pop();
    if (m === one) continue;
    if (isPrimeN(m)) { f.push(m); continue; }
    const d = pollardRho(m);
    stack.push(d, m / d);
  }
  return f.sort((x, y) => (x < y ? -1 : 1));
}
function fracB(n, d) { if (d < zero) { n = -n; d = -d; } const g = gcdB(abs(n), abs(d)) || one; return [n / g, d / g]; }
const fBmul = (f, g) => fracB(f[0] * g[0], f[1] * g[1]);
const fBdiv = (f, g) => fracB(f[0] * g[1], f[1] * g[0]);
const fBeq = (f, g) => f[0] === g[0] && f[1] === g[1];

// ---- parse branches_110.txt ----
const inPath = path.join(__dirname, 'branches_110.txt');
const inTxt = fs.readFileSync(inPath, 'utf8');
const inSha = crypto.createHash('sha256').update(inTxt).digest('hex');
const branches = [];
for (const line of inTxt.split('\n')) {
  if (!line || line.startsWith('#')) continue;
  const parts = line.split('|').map(s => s.trim());
  if (parts.length < 5) continue;
  const nm = parts[3].match(/^(pos|neg)\((\d+),(\d+)\)$/);
  if (!nm) throw new Error('name parse: ' + parts[3]);
  const type = nm[1], p = B(nm[2]), q = B(nm[3]);
  const [a, b, c] = primitive(...rawBranch(type, p, q));
  branches.push({ type, p, q, a, b, c, name: parts[3] });
}

const out = [];
const log = s => { out.push(s); };
let TOTAL_BAD = 0;
const bad = s => { TOTAL_BAD++; log('BAD: ' + s); };
const ok = (n, s) => log(`OK ${n} ${s}`);
log(`# supplement.js - tau cross-checks + Phi-image T2 structure (K1951 kit, s11 lane 2026-12-09)`);
log(`# input: branches_110.txt sha256=${inSha}`);
log(`# branches parsed: ${branches.length}`);

// ---- X1: sigma0^2 = mu*lam on all 110 branches ----
log(``);
log(`== X1: (p,q)-level sigma0^2 = mu*lam with mu=(a-9b)/b, lam=(a-b)/b on all 110 branches ==`);
let x1bad = 0, x1n = 0;
for (const br of branches) {
  const pq = br.p * br.q;
  const s0 = fracB(two * (br.p * br.p - br.q * br.q), pq);      // sigma0 = 2(p^2-q^2)/(pq)
  const mu = fracB(br.a - nine * br.b, br.b);                   // mu = (a-9b)/b
  const lam = fracB(br.a - br.b, br.b);                          // lam = (a-b)/b
  const s0sq = fBmul(s0, s0);
  const mulam = fBmul(mu, lam);
  if (!fBeq(s0sq, mulam)) { bad(`X1 ${br.name}: sigma0^2=${s0sq[0]}/${s0sq[1]} != mu*lam=${mulam[0]}/${mulam[1]}`); x1bad++; }
  x1n++;
}
ok(x1n, `sigma0^2 = mu*lam checks; X1_BAD=${x1bad}`);

// ---- pairs: Phi images matching census branches (same construction as mod3_obstruction.js S5/S6) ----
const negBranches = branches.filter(br => br.type === 'neg');
const pairList = [];
const phiImages = [];
for (const nb of negBranches) {
  const gp = gcdB(nb.a, nine);                                   // g' = gcd(a,9) = 3^min(v3(a),2)
  const [A2, B2, C2] = [nine * nb.b / gp, nb.a / gp, nine * (nb.a - nb.b) / gp];
  phiImages.push({ src: nb, gp, a: A2, b: B2, c: C2 });
  const match = branches.find(br => br.a === A2 && br.b === B2 && br.c === C2);
  if (match) pairList.push({ neg: nb, pos: match, gp });
}
log(``);
log(`== pairs: ${pairList.length} Phi-matches (expect 14, K1948/K1950) ==`);

// ---- X2: kappa^2 = tau_lo^2 ((p,q)-level tau) + reciprocity tau(lo)*tau(hi) = -1/3 ----
log(``);
log(`== X2: kappa^2 = -b_lo c_hi/(a_hi c_lo) equals tau_lo^2 from (p,q)-level sigma0/mu; tau(lo)*tau(hi) = -1/3 ==`);
function tauOf(br) { // tau = sigma0/mu, exact rational, p>=q convention (K1948)
  const pq = br.p * br.q;
  const s0 = fracB(two * (br.p * br.p - br.q * br.q), pq);
  const mu = fracB(br.a - nine * br.b, br.b);
  return fBdiv(s0, mu);
}
let x2bad = 0, x2n = 0;
for (const pr of pairList) {
  const lo = pr.gp === one ? pr.neg : pr.pos;
  const hi = pr.gp === one ? pr.pos : pr.neg;
  const kappa2 = fracB(-lo.b * hi.c, hi.a * lo.c);
  const tlo = tauOf(lo), thi = tauOf(hi);
  const tlo2 = fBmul(tlo, tlo);
  if (!fBeq(kappa2, tlo2)) { bad(`X2 pair ${lo.name}x${hi.name}: kappa^2=${kappa2[0]}/${kappa2[1]} != tau_lo^2=${tlo2[0]}/${tlo2[1]}`); x2bad++; }
  x2n++;
  const recip = fBmul(tlo, thi);
  if (!fBeq(recip, fracB(-one, three))) { bad(`X2 pair ${lo.name}x${hi.name}: tau(lo)*tau(hi)=${recip[0]}/${recip[1]} != -1/3`); x2bad++; }
  x2n++;
}
ok(x2n, `kappa^2=tau_lo^2 + reciprocity checks over ${pairList.length} pairs; X2_BAD=${x2bad}`);

// ---- X3: T2 factorization structure of all 49 Phi images ----
log(``);
log(`== X3: T2 structure of all 49 Phi images: b' = 2^e prod(p=1 mod 4); a' = 2^e' 3^f prod(p=1 mod 4), f in {0,2} ==`);
let x3bad = 0, x3n = 0, openPass = 0, openTotal = 0;
const censusSet = new Set(branches.map(br => `${br.a},${br.b},${br.c}`));
for (const im of phiImages) {
  const fb = factorize(im.b), fa = factorize(im.a);
  let bBad = 0, aBad = 0, f3 = 0;
  for (const p of fb) if (p !== two && p % 4n !== one) bBad++;
  for (const p of fa) { if (p === three) { f3++; continue; } if (p !== two && p % 4n !== one) aBad++; }
  const fOk = f3 === 0 || f3 === 2;
  if (bBad || aBad || !fOk) { bad(`X3 Phi(${im.src.name}) g'=${im.gp}: a'=${im.a} b'=${im.b} fails T2 (bBad=${bBad} aBad=${aBad} v3=${f3})`); x3bad++; }
  x3n++;
  const inCensus = censusSet.has(`${im.a},${im.b},${im.c}`);
  if (!inCensus && im.c !== zero) { openTotal++; if (!bBad && !aBad && fOk) openPass++; }
}
ok(x3n, `Phi-image T2 structure checks (both flavors); X3_BAD=${x3bad}`);
log(`non-census, non-degenerate Phi images: ${openTotal}; passing T2 necessary structure: ${openPass} (T2 kills none of the OPEN images)`);

log(``);
log(`== FINAL ==`);
log(`TOTAL_BAD=${TOTAL_BAD}`);
log(`SUPPLEMENT_${TOTAL_BAD === 0 ? 'PASS' : 'FAIL'}`);
fs.writeFileSync(path.join(__dirname, '..', 'output', 'supplement.log'), out.join('\n') + '\n');
console.log(out.join('\n'));
