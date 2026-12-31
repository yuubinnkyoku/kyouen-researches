// pell46.js — {4,6}-pattern mult=17 spans are exactly the Pell-family members
//   s = 2x_k,  x_k + W_k*sqrt(2) = sqrt(2)*(3+2sqrt(2))^k,  k >= 1,
//   whose W_k has split part exactly p^2 * q^3 (two distinct 1-mod-8 primes,
//   exponents 2 and 3, no other 1-mod-8 prime factors).
//
// Reduction (proved in the kit README):
//   mult(s) = 17 with pattern {4,6}  ⟺  s^2+8 = 2^a p^4 q^6 u^2 (u inert-only).
//   a = v2(s^2+8) ∈ {0,2,3}: a=0 → s^2+8 = square → (m-s)(m+s) = 8, no s >= 3;
//   a=2 → (Y-x)(Y+x) = 2, no; a=3 → s = 2x, x^2 - 2W^2 = -2 with W = p^2 q^3 u.
//   All solutions of x^2 - 2W^2 = -2: x + W sqrt2 = sqrt(2) (3+2sqrt2)^k (k >= 0),
//   and every k >= 1 solution has x ≡ 0 (mod 4) (so s = 2x ≡ 0 mod 4, a = 3 ✓).
//   p^6 | s^2+8 ⟺ p^3 | W and q^4 | s^2+8 ⟺ q^2 | W, so the split part of W_k
//   must be exactly p^2 q^3 (exponents 2 and 3, distinct split primes).
//
// Modes:
//   check <K>    — factor W_k for k = 1..K, report split parts, flag any {2,3} hit
//   crossval     — validate the reduction against the direct ladder at 9e15:
//                  (i) every Pell member k with s_k <= 9e15 that satisfies the
//                  raw46 superset condition (split exp >= 3 and another >= 2)
//                  must appear in the ladder raw46 candidate list, and
//                  (ii) every ladder raw46 candidate whose s^2+8 = 8*square
//                  must be a Pell member.

'use strict';
const { multFromFac } = require('./first_occurrence.js');

// BigInt factorization (trial + Pollard rho + MR), for W up to ~1e50
function bigPowmod(b, e, m) { b = ((b % m) + m) % m; let r = 1n; while (e > 0n) { if (e & 1n) r = (r * b) % m; b = (b * b) % m; e >>= 1n; } return r; }
function isPrimeBig(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) { if (n % p === 0n) return n === p; }
  let d = n - 1n, r = 0n;
  while (d % 2n === 0n) { d /= 2n; r++; }
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    let x = bigPowmod(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 0n; i < r - 1n; i++) { x = (x * x) % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
function bigGcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a < 0n ? -a : a; }
function isqrtBig(n) { if (n < 2n) return n; let x = BigInt(Math.floor(Math.sqrt(Number(n)))); if (x < 1n) x = 1n; while (true) { const y = (x + n / x) >> 1n; if (y >= x) break; x = y; } while (x * x > n) x -= 1n; while ((x + 1n) * (x + 1n) <= n) x += 1n; return x; }
function isSquareBig(n) { if (n < 0n) return false; const r = isqrtBig(n); return r * r === n; }
function pollardRho(n) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  for (let c = 1n; c < 200n; c++) {
    let x = 2n, y = 2n, d = 1n;
    const f = (v) => ((v * v) % n + c) % n;
    let prod = 1n, count = 0;
    while (d === 1n) {
      for (let i = 0; i < 128; i++) {
        x = f(x); y = f(f(y));
        const diff = x > y ? x - y : y - x;
        if (diff === 0n) { d = bigGcd(prod, n); if (d === 1n) { c++; x = 2n; y = 2n; prod = 1n; count = 0; } break; }
        prod = (prod * diff) % n;
        if (++count === 64) { d = bigGcd(prod, n); prod = 1n; count = 0; }
      }
      if (d === 1n && count !== 0) { d = bigGcd(prod, n); prod = 1n; count = 0; }
    }
    if (d !== n) return d;
  }
  throw new Error('rho failed ' + n.toString());
}
function factorBig(m) {
  const out = [];
  const stack = [m];
  while (stack.length) {
    let v = stack.pop();
    if (v === 1n) continue;
    if (isPrimeBig(v)) { out.push(v); continue; }
    if (isSquareBig(v)) { const r = isqrtBig(v); stack.push(r, r); continue; }
    const d = pollardRho(v);
    stack.push(d, v / d);
  }
  return out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}
function factorWithTrial(m, trialBound) {
  // trial by small primes then rho; returns Map prime->exp
  const fac = new Map();
  let rem = m;
  for (let p = 2n; p < BigInt(trialBound); p++) {
    if (rem === 1n) break;
    if (rem % p === 0n) { let e = 0n; while (rem % p === 0n) { rem /= p; e++; } fac.set(p, Number(e)); }
  }
  if (rem > 1n) {
    for (const p of factorBig(rem)) {
      let e = 0; let r = rem;
      while (r % p === 0n) { r /= p; e++; }
      fac.set(p, e);
    }
  }
  return fac;
}

// Pell recurrence: (x + W sqrt2) *= (3 + 2 sqrt2)
function pellStep(x, W) { return [3n * x + 4n * W, 2n * x + 3n * W]; }

function splitPartOf(fac) {
  // fac: Map prime(BigInt) -> exp; returns {splitExps: [[p,e]...], inertExps, splitOK}
  const split = [], inert = [];
  for (const [p, e] of fac) {
    const m8 = ((p % 8n) + 8n) % 8n;
    if (m8 === 1n) split.push([p, e]);
    else if (m8 === 3n) inert.push([p, e]);
    else return null; // 5,7 mod 8 impossible in W (would make s^2+8 have odd... actually W's primes can be anything? W = p^2 q^3 u with u inert-only; but a general Pell W_k can have 5,7 mod 8 primes — then s^2+8 = 8W^2 has them to even power — but 5,7 mod 8 primes CANNOT divide s^2+8 at all! So Pell members with 5,7-mod-8 primes in W are automatically non-spans. Flag it.
  }
  return { split, inert };
}

function check(K, trialBound) {
  const t0 = Date.now();
  let x = 0n, W = 1n; // k=0
  const report = [];
  let hits = 0;
  for (let k = 1; k <= K; k++) {
    [x, W] = pellStep(x, W);
    const s = 2n * x;
    const fac = factorWithTrial(W, trialBound || 1000000);
    const sp = splitPartOf(fac);
    const splitExps = sp ? sp.split.map(([, e]) => e).sort((a, b) => a - b) : null;
    const is46 = sp && sp.split.length === 2 &&
      sp.split.some(([, e]) => e === 2) && sp.split.some(([, e]) => e === 3) &&
      splitExps[0] === 2 && splitExps[1] === 3;
    const has57 = sp === null;
    if (is46) { hits++; console.log(`MULT17-46 PELL HIT k=${k} s=${s} W split=${JSON.stringify(sp.split)}`); }
    report.push({ k, s: s.toString(), digits: s.toString().length, split: sp ? sp.split.map(([p, e]) => p.toString() + '^' + e) : ['IMPOSSIBLE-5,7mod8'], is46: !!is46, has57 });
    if (k <= 12 || is46) console.log(`k=${k} s=${s} split=[${report[report.length - 1].split.join(', ')}]${is46 ? '  <-- {2,3} HIT' : ''}`);
  }
  console.log(`pell46 check k=1..${K}: hits=${hits} (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  require('fs').writeFileSync('pell46_report.json', JSON.stringify(report, null, 1));
  return hits;
}

// cross-validate against the direct ladder at 9e15
function crossval() {
  // Pell members with s_k <= 9e15: k up to ~20
  let x = 0n, W = 1n;
  const pellMembers = [];
  for (let k = 1; ; k++) {
    [x, W] = pellStep(x, W);
    const s = 2n * x;
    if (s > 9000000000000000n) break;
    const fac = factorWithTrial(W, 1000000);
    const sp = splitPartOf(fac);
    pellMembers.push({ k, s, W, split: sp ? sp.split : null, has57: sp === null });
  }
  console.log(`Pell members <= 9e15: ${pellMembers.length}`);
  // raw46 superset condition for a Pell member: some split prime exp >= 3 AND another >= 2
  const qualifying = pellMembers.filter(m => {
    if (!m.split) return false;
    const exps = m.split.map(([, e]) => e);
    return exps.some(e => e >= 3) && exps.filter(e => e >= 2).length >= 2;
  });
  console.log(`Pell members satisfying raw46 superset (split exps include >=3 and >=2): ${qualifying.length}`);
  for (const m of qualifying) console.log(`  k=${m.k} s=${m.s} split=${JSON.stringify(m.split.map(([p, e]) => p.toString() + '^' + e))}`);
  // load ladder raw46 list (regenerate via enumerate at 9e15)
  const { enumerate } = require('./mult17_targeted.js');
  const e = enumerate(9000000000000000);
  const rawSet = new Set(e.rawList46.map(BigInt));
  // (i) qualifying members must be in rawSet
  let miss = 0;
  for (const m of qualifying) if (!rawSet.has(m.s)) { miss++; console.log(`  CROSSVAL FAIL: Pell member k=${m.k} s=${m.s} not in raw46 list`); }
  // (ii) raw46 candidates with s^2+8 = 8*square must be Pell members
  const pellSet = new Set(pellMembers.map(m => m.s));
  let miss2 = 0, sqCount = 0;
  for (const s of rawSet) {
    const n = s * s + 8n;
    if (n % 8n === 0n) {
      const w2 = n / 8n;
      if (isSquareBig(w2)) {
        sqCount++;
        if (!pellSet.has(s)) { miss2++; console.log(`  CROSSVAL FAIL: raw46 candidate s=${s} has s^2+8=8*square but is not a Pell member`); }
      }
    }
  }
  console.log(`crossval: qualifying-in-raw46 miss=${miss}; raw46-with-square-cofactor=${sqCount} (all Pell? miss=${miss2}) => ${miss + miss2 === 0 ? 'PASS' : 'FAIL'}`);
  return miss + miss2 === 0;
}

const mode = process.argv[2];
if (mode === 'check') check(parseInt(process.argv[3], 10), parseInt(process.argv[4] || '1000000', 10));
else if (mode === 'crossval') crossval();
else console.log('usage: check <K> [trialBound] | crossval');
