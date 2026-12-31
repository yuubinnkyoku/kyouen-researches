// cg_closed_form.js — scope (e) part 1: exact constants for the mod-8
// divisor-sum G(s) = prod_{p=1(8)} (1+p^-s)/(1-p^-s) = P1(s)^2/P1(2s),
// where P1(s) = prod_{p=1(8)} (1-p^-s)^-1.
//
// Proved (see K8271 item / kit README section 9):
//   (I)  4-way identity (Re s > 1):
//        zeta(s)L(s,chi4)L(s,chi8)L(s,chi4chi8)
//          = (1-2^-s)^-1 * P1(s)^4 * [zeta(2s)(1-2^-2s)]^2 / P1(2s)^2,
//        chi4 = (-4/.), chi8 = (8/.), chi1chi8 = (-2/.).
//   (II) G closed form: G(s) = sqrt[(1-2^-s) zeta L4 L8 L48] / [zeta(2s)(1-2^-2s)].
//   (III) C_G := lim_{s->1+} sqrt(s-1) G(s) = sqrt(2*asinh(1))/pi
//        (via L(1,chi4)=pi/4, L(1,chi8)=asinh(1)/sqrt(2), L(1,chi1chi8)=pi/(2*sqrt(2))).
//   (IV) Mertens form (requires the AP Mertens constant, NOT a plain s->1
//        substitution): prod_{p<=X, p=1(8)} (1+p^-1)/(1-p^-1)
//          ~ C_M * sqrt(log X),
//        log C_M = C3 + (1/2)[B1 - 1/2 + log(pi^2*asinh(1)/16)
//                              - K(chi4) - K(chi8) - K(chi4chi8)],
//        B1 = Meissel-Mertens constant, K(chi) = sum_p sum_{k>=2} chi(p)^k/(k p^k),
//        C3 = sum_{p=1(8)} [log((1+1/p)/(1-1/p)) - 2/p].
//        (The naive residue-like constant 9*sqrt(asinh 1)/(8 sqrt(2) pi)
//        = (9/16) C_G is NOT the Mertens constant; see K8271 item.)
//   (V)  Selberg-Delange average order: with g(n) = 2^Omega(n) if every
//        prime factor of n is 1 mod 8 (else 0), so that sum g(n) n^-s = G(s),
//        sum_{n<=x} g(n) ~ C_G * x / sqrt(pi log x).
// This script verifies (I)-(V) numerically.
'use strict';
const fs = require('fs');

const asinh1 = Math.log(1 + Math.SQRT2);
const CG = Math.sqrt(2 * asinh1) / Math.PI;          // (III)
const CGM = 9 * Math.sqrt(asinh1) / (8 * Math.SQRT2 * Math.PI); // (IV) = (9/16)*CG

const lines = [];
const log = (t) => { lines.push(t); console.log(t); };

log('cg_closed_form.js — scope (e) exact constants, 2026-12-31 0200z fast lane');
log(`asinh(1) = ${asinh1.toFixed(15)}`);
log(`C_G = sqrt(2*asinh(1))/pi = ${CG.toFixed(15)}`);
log(`C_G^Mertens = 9*sqrt(asinh(1))/(8*sqrt(2)*pi) = ${CGM.toFixed(15)}  (= (9/16)*C_G: ${(CGM / CG).toFixed(12)})`);

// ---------------- part A: primes to 3e7, Euler products ----------------
const LIMIT = 30000000;
log(`\n[A] sieving primes to ${LIMIT} ...`);
let t0 = Date.now();
const comp = new Uint8Array(LIMIT + 1);
const primes = [];
for (let i = 2; i <= LIMIT; i++) {
  if (!comp[i]) { primes.push(i); for (let j = i * i; j <= LIMIT; j += i) comp[j] = 1; }
}
log(`    ${primes.length} primes in ${((Date.now() - t0) / 1000).toFixed(1)}s`);

const chi4 = (p) => (p === 2 ? 0 : (p % 4 === 1 ? 1 : -1));
const chi8 = (p) => (p === 2 ? 0 : ((p % 8 === 1 || p % 8 === 7) ? 1 : -1));
const chi48 = (p) => (p === 2 ? 0 : ((p % 8 === 1 || p % 8 === 3) ? 1 : -1));

function logZeta(s) { let a = 0; for (let k = 0; k < primes.length; k++) a -= Math.log(1 - Math.pow(primes[k], -s)); return a; }
function logP1(s) { let a = 0; for (let k = 0; k < primes.length; k++) { const p = primes[k]; if (p % 8 === 1) a -= Math.log(1 - Math.pow(p, -s)); } return a; }
function logL(s, chi) { let a = 0; for (let k = 0; k < primes.length; k++) { const p = primes[k]; const c = chi(p); if (c !== 0) a -= Math.log(1 - c * Math.pow(p, -s)); } return a; }

// (I) 4-way identity check. Both sides truncated at the same prime set;
// expected residual = difference of truncation tails (~4e-9 at s=2, ~5e-5 at s=1.5).
log('\n[I] 4-way identity: log[zeta L4 L8 L48](s) vs -log(1-2^-s) + 4logP1(s) + 2log[zeta(2s)(1-2^-2s)] - 2logP1(2s)');
for (const s of [1.5, 2, 3]) {
  const lhs = logZeta(s) + logL(s, chi4) + logL(s, chi8) + logL(s, chi48);
  const rhs = -Math.log(1 - Math.pow(2, -s)) + 4 * logP1(s) + 2 * (logZeta(2 * s) + Math.log(1 - Math.pow(2, -2 * s))) - 2 * logP1(2 * s);
  log(`    s=${s}: logLHS=${lhs.toFixed(12)} logRHS=${rhs.toFixed(12)} diff=${(lhs - rhs).toExponential(3)}`);
}

// (II) G closed form check at s=1.5,2,3.
log('\n[II] G(s): direct product vs closed form sqrt[(1-2^-s)zeta L4 L8 L48]/[zeta(2s)(1-2^-2s)]');
for (const s of [1.5, 2, 3]) {
  const lgDirect = 2 * logP1(s) - logP1(2 * s);
  const lgClosed = 0.5 * (Math.log(1 - Math.pow(2, -s)) + logZeta(s) + logL(s, chi4) + logL(s, chi8) + logL(s, chi48)) - logZeta(2 * s) - Math.log(1 - Math.pow(2, -2 * s));
  log(`    s=${s}: G_direct=${Math.exp(lgDirect).toPrecision(16)} G_closed=${Math.exp(lgClosed).toPrecision(16)} reldiff=${((Math.exp(lgDirect) - Math.exp(lgClosed)) / Math.exp(lgClosed)).toExponential(3)}`);
}

// (IV) Mertens constant: correct AP-Mertens computation.
log('\n[IV] Mertens: prod_{p<=X, p=1(8)}(1+p^-1)/(1-p^-1) vs C_M * sqrt(log X)');
const B1 = 0.2614972128476427; // Meissel-Mertens constant
function Kchi(chi) {
  let a = 0;
  for (let k = 0; k < primes.length; k++) {
    const p = primes[k]; const c = chi(p); if (c === 0) continue;
    const x = 1 / p; let term = 0;
    let xk = x * x; // x^k, k >= 2
    for (let kk = 2; kk <= 9; kk++) { term += Math.pow(c, kk) * xk / kk; xk *= x; }
    a += term;
  }
  return a;
}
let C3 = 0;
for (let k = 0; k < primes.length; k++) { const p = primes[k]; if (p % 8 === 1) C3 += Math.log((1 + 1 / p) / (1 - 1 / p)) - 2 / p; }
const K4 = Kchi(chi4), K8 = Kchi(chi8), K48 = Kchi(chi48);
const M18 = 0.25 * (B1 - 0.5 + Math.log(Math.PI * Math.PI * asinh1 / 16) - K4 - K8 - K48);
const logCM = 2 * M18 + C3;
const CM = Math.exp(logCM);
log(`    K(chi4)=${K4.toFixed(12)} K(chi8)=${K8.toFixed(12)} K(chi48)=${K48.toFixed(12)}`);
log(`    C3=${C3.toFixed(12)}`);
log(`    M(1,8) = ${M18.toFixed(12)}  (AP Mertens constant for p=1 mod 8)`);
log(`    C_M = exp(2 M(1,8) + C3) = ${CM.toFixed(12)}`);
// direct check of M(1,8)
log('    direct: sum_{p<=X, p=1(8)} 1/p - (1/4) log log X  vs  M(1,8):');
for (const X of [1000000, 3000000, 10000000, 30000000]) {
  let a = 0;
  for (let k = 0; k < primes.length; k++) { const p = primes[k]; if (p > X) break; if (p % 8 === 1) a += 1 / p; }
  const d = a - 0.25 * Math.log(Math.log(X));
  log(`      X=${X}: direct=${d.toFixed(9)} formula=${M18.toFixed(9)} diff=${(d - M18).toExponential(2)}`);
}
for (const X of [1000000, 3000000, 10000000, 30000000]) {
  let lg = 0;
  for (let k = 0; k < primes.length; k++) { const p = primes[k]; if (p > X) break; if (p % 8 === 1) lg += Math.log((1 + 1 / p) / (1 - 1 / p)); }
  const prod = Math.exp(lg);
  const pred = CM * Math.sqrt(Math.log(X));
  log(`    X=${X}: prod=${prod.toFixed(10)} pred=${pred.toFixed(10)} ratio=${(prod / pred).toFixed(6)}`);
}
log(`    (E[D] heuristic constant: E[D](S) ~ C_M * sqrt(2 log S), C_M above;`);
log(`     the naive constant C_G^M = 9 sqrt(asinh 1)/(8 sqrt(2) pi) = ${CGM.toFixed(9)} = (9/16) C_G is NOT it)`);
fs.writeFileSync(__dirname + '/../output/cg_mertens_constant.txt',
  `C_M (Mertens constant of prod_{p=1(8)}(1+p^-1)/(1-p^-1)) = ${CM.toPrecision(17)}\n` +
  `M(1,8) = ${M18.toPrecision(17)}\nK(chi4) = ${K4.toPrecision(17)}\nK(chi8) = ${K8.toPrecision(17)}\nK(chi48) = ${K48.toPrecision(17)}\nC3 = ${C3.toPrecision(17)}\nB1 = ${B1}\n`);

// ---------------- part B: Hurwitz zeta / L-values near s=1 ----------------
// Euler-Maclaurin Hurwitz zeta, real s > 0.
function hurwitz(s, alpha, N = 200, K = 8) {
  let sum = 0;
  for (let n = 0; n < N; n++) sum += Math.pow(n + alpha, -s);
  const w = N + alpha;
  sum += Math.pow(w, 1 - s) / (s - 1) + 0.5 * Math.pow(w, -s);
  const B2 = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510];
  let rf = 1;
  let fact = 1;
  for (let k = 1; k <= K; k++) {
    rf *= (k === 1) ? s : (s + 2 * k - 3) * (s + 2 * k - 2);
    fact *= (2 * k) * (2 * k - 1);
    sum += (B2[k - 1] / fact) * rf * Math.pow(w, -s - 2 * k + 1);
  }
  return sum;
}
function Lval(s, chi, q) {
  let a = 0;
  for (let i = 1; i < q; i += 2) { const c = chi(i); if (c !== 0) a += c * hurwitz(s, i / q); }
  return Math.pow(q, -s) * a;
}
function zetaEM(s) { return hurwitz(s, 1); }

// classical L(1) values via digamma (zeta(1,a) = -psi(a)).
function digamma(alpha, M = 1000000) {
  let h = 0;
  for (let n = 0; n < M; n++) h += 1 / (n + alpha);
  const x = alpha + M;
  return Math.log(x) - 1 / (2 * x) - 1 / (12 * x * x) + 1 / (120 * Math.pow(x, 4)) - 1 / (252 * Math.pow(x, 6)) - h;
}
function L1(chi, q) {
  let a = 0;
  for (let i = 1; i < q; i += 2) { const c = chi(i); if (c !== 0) a += c * (-digamma(i / q)); }
  return a / q;
}
log('\n[IIIa] classical L(1) values (digamma computation vs closed forms)');
log(`    L(1,chi4)   = ${L1(chi4, 4).toFixed(15)}  vs pi/4          = ${(Math.PI / 4).toFixed(15)}  diff=${(L1(chi4, 4) - Math.PI / 4).toExponential(3)}`);
log(`    L(1,chi8)   = ${L1(chi8, 8).toFixed(15)}  vs asinh(1)/rt2  = ${(asinh1 / Math.SQRT2).toFixed(15)}  diff=${(L1(chi8, 8) - asinh1 / Math.SQRT2).toExponential(3)}`);
log(`    L(1,chi48)  = ${L1(chi48, 8).toFixed(15)}  vs pi/(2 rt2)    = ${(Math.PI / (2 * Math.SQRT2)).toFixed(15)}  diff=${(L1(chi48, 8) - Math.PI / (2 * Math.SQRT2)).toExponential(3)}`);

// (III) C_G limit.
log('\n[III] C_G = lim_{s->1+} sqrt(s-1)*G(s) via closed form (Euler-Maclaurin L-values)');
log(`    target sqrt(2*asinh(1))/pi = ${CG.toFixed(15)}`);
for (const s of [1.1, 1.05, 1.02, 1.01, 1.005, 1.002, 1.001]) {
  const z = zetaEM(s), l4 = Lval(s, chi4, 4), l8 = Lval(s, chi8, 8), l48 = Lval(s, chi48, 8);
  const G = Math.exp(0.5 * (Math.log(1 - Math.pow(2, -s)) + Math.log(z) + Math.log(l4) + Math.log(l8) + Math.log(l48)) - Math.log(zetaEM(2 * s)) - Math.log(1 - Math.pow(2, -2 * s)));
  log(`    s=${s}: sqrt(s-1)*G(s) = ${(G * Math.sqrt(s - 1)).toFixed(12)}  (G(s)=${G.toPrecision(10)})`);
}

// ---------------- part C: Selberg-Delange partial sums ----------------
// g(n) = 2^Omega(n) * 1[all prime factors of n are 1 mod 8]; linear sieve.
log('\n[V] Selberg-Delange: sum_{n<=x} g(n) vs C_G * x / sqrt(pi log x)');
const X = 10000000;
t0 = Date.now();
{
  const compC = new Uint8Array(X + 1);
  const g = new Int32Array(X + 1);
  g[1] = 1;
  const pr = [];
  const marks = [100000, 300000, 1000000, 3000000, 10000000];
  let acc = 1; // g(1)
  let mi = 0;
  for (let i = 2; i <= X; i++) {
    if (!compC[i]) { pr.push(i); g[i] = (i % 8 === 1 ? 2 : 0); }
    for (let j = 0; j < pr.length; j++) {
      const p = pr[j];
      const n = i * p;
      if (n > X) break;
      compC[n] = 1;
      g[n] = (p % 8 === 1 && g[i] > 0) ? 2 * g[i] : 0;
      if (i % p === 0) break;
    }
    acc += g[i];
    while (mi < marks.length && i === marks[mi]) {
      const x = marks[mi];
      const pred = CG * x / Math.sqrt(Math.PI * Math.log(x));
      log(`    x=${x}: sum=${acc} pred=${pred.toFixed(4)} ratio=${(acc / pred).toFixed(6)}`);
      mi++;
    }
  }
  log(`    (linear sieve to ${X} in ${((Date.now() - t0) / 1000).toFixed(1)}s; ratio -> 1 is the SD prediction with O(1/log x) error)`);
}

fs.writeFileSync(__dirname + '/../output/cg_verify_report.txt', lines.join('\n') + '\n');
log('\nwrote output/cg_verify_report.txt');