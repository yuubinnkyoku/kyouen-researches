// k63inc1.js - machine verification of the K63-I-NC1 closed form (non-C1 family).
// THEORY (derived from K3337 C2; hand-proved):
//   Non-C1 = every I-type prime (x_p odd) has an EVEN exponent. Then all local
//   factors are real and L(2) = L(6), L(4)-product = P, so the 4-term Euler form
//   collapses to
//     G(M) = (P + delta*Q) / 2,   delta = +1 if flavor F = 1, -1 if F = i,
//     P = prod_p (e_p + 1),
//     Q = (prod_{x even} (e_p+1)) * (-1)^{sum_{Ri} e + sum_{I} x_p e_p / 2}
//   (R1: x in {0,4}; Ri: x in {2,6}; I-type: x odd; sum_I only over I-type
//    primes, whose e is even so x e / 2 is an integer).
//   Then k(M) = (G - sigma)/2, sigma = [M square] (K3336).
//   Examples: 8125 = 5^4*13 (F=i, P=10, Q=2) -> G=4 -> k=2;
//             23125 = 5^4*37 (F=1, P=10, Q=2) -> G=6 -> k=3.
// Mode:
//   verify BOUND   kNC1 vs kDirect for all non-C1 I-type M <= BOUND
//   check M        print details for one M
const fs = require('fs');
const path = require('path');
const OUT = path.join(__dirname, '..', 'outputs');

function repOf(p) {
  for (let a = 1; a * a < p; a++) { const b2 = p - a * a, b = Math.sqrt(b2); if (Number.isInteger(b) && b > 0) return [a, b]; }
  throw new Error('no rep ' + p);
}
function factorize(M) {
  const out = []; let m = M;
  for (let p = 2; p * p <= m; p++) if (m % p === 0) { let e = 0; while (m % p === 0) { m /= p; e++; } out.push({ p, e }); }
  if (m > 1) out.push({ p: m, e: 1 });
  return out;
}

// dlog in F_9^x = <1+i>
const g3 = [1, 1];
function gmul3(a, b) { return [(a[0] * b[0] - a[1] * b[1]) % 3, (a[0] * b[1] + a[1] * b[0]) % 3]; }
const DLOG = new Map();
{
  let cur = [1, 0];
  for (let k = 0; k < 8; k++) { DLOG.set(((cur[0] % 3) + 3) % 3 + ',' + ((cur[1] % 3) + 3) % 3, k); cur = gmul3(cur, g3); }
}
function dlog(u) {
  const k = DLOG.get(((u[0] % 3) + 3) % 3 + ',' + ((u[1] % 3) + 3) % 3);
  if (k === undefined) throw new Error('not a unit ' + u);
  return k;
}

const gmulG = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
function flavorOf(factors) {
  let F = [1, 0];
  for (const { e, rep } of factors) {
    const r2 = [rep[0] % 2, rep[1] % 2];
    let pw = r2;
    for (let i = 1; i < e; i++) pw = gmulG(pw, r2).map(v => ((v % 2) + 2) % 2);
    F = gmulG(F, pw).map(v => ((v % 2) + 2) % 2);
  }
  return F;
}

function nc1G(M, detail) {
  const fac = factorize(M);
  const factors = fac.map(({ p, e }) => ({ p, e, rep: repOf(p), x: dlog(repOf(p)) }));
  // non-C1 check: every I-type (x odd) prime has even e
  const nonC1 = factors.every(f => f.x % 2 === 0 || f.e % 2 === 0);
  if (!nonC1) return { nonC1: false };
  let P = 1, Qprod = 1, sgn = 0;
  for (const f of factors) {
    P *= f.e + 1;
    if (f.x % 2 === 0) {
      Qprod *= f.e + 1;
      if (f.x === 2 || f.x === 6) sgn += f.e; // Ri
    } else {
      sgn += (f.x * f.e) / 2; // I-type, e even
    }
  }
  const Q = sgn % 2 === 0 ? Qprod : -Qprod;
  const F = flavorOf(factors);
  const delta = (F[0] === 1) ? 1 : -1;
  const G = (P + delta * Q) / 2;
  const square = fac.every(({ e }) => e % 2 === 0);
  const sigma = square ? 1 : 0;
  const k = (G - sigma) / 2;
  if (!Number.isInteger(G) || !Number.isInteger(k)) throw new Error('non-integer ' + M + ' G=' + G);
  if (!detail) return { nonC1: true, k };
  return {
    nonC1: true, M, P, Q, delta, G, sigma, k,
    factors: factors.map(f => ({ p: f.p, e: f.e, x: f.x, t: f.x % 2 === 1 ? 'D' : (f.x === 0 || f.x === 4 ? 'R1' : 'Ri') })),
  };
}

// ground truth
const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const gconj = a => [a[0], -a[1]];
function directK(M) {
  const fac = factorize(M);
  const factors = fac.map(({ p, e }) => ({ p, e, rep: repOf(p) }));
  let ws = [[1, 0]];
  for (const { e, rep } of factors) {
    const next = [];
    let pow = [[1, 0]], powc = [[1, 0]];
    for (let i = 1; i <= e; i++) { pow[i] = gmul(pow[i - 1], rep); powc[i] = gmul(powc[i - 1], gconj(rep)); }
    for (const w of ws) for (let a = 0; a <= e; a++) next.push(gmul(w, gmul(pow[a], powc[e - a])));
    ws = next;
  }
  const kx = 5;
  const seen = new Set(); let k = 0;
  for (const w of ws) for (const base of [w, gconj(w)]) {
    let z = base;
    for (let u = 0; u < 4; u++) {
      const A = z[0], S = z[1];
      if (S > 0 && S % 6 === 0 && ((A % 6) + 6) % 6 === kx) { const key = A + ',' + S; if (!seen.has(key)) { seen.add(key); k++; } }
      z = [-z[1], z[0]];
    }
  }
  return k;
}

function main() {
  const mode = process.argv[2] || 'verify';
  const bound = parseInt(process.argv[3] || '200000', 10);
  const t0 = Date.now();
  if (mode === 'check') {
    const M = parseInt(process.argv[3], 10);
    const d = nc1G(M, true);
    console.log(JSON.stringify({ ...d, directK: directK(M) }, null, 1));
    return;
  }
  let scanned = 0, nc1Cases = 0;
  const mismatches = [];
  for (let M = 5; M <= bound; M += 2) {
    if (M % 3 === 0) continue;
    const fac = factorize(M);
    let ok = true, hasI = false;
    for (const { p } of fac) { if (p % 4 !== 1) { ok = false; break; } if (p % 12 === 5) hasI = true; }
    if (!ok || !hasI) continue;
    scanned++;
    const d = nc1G(M, false);
    if (!d.nonC1) continue;
    nc1Cases++;
    const kd = directK(M);
    if (d.k !== kd) mismatches.push({ M, kNC1: d.k, kDirect: kd });
  }
  const res = {
    mode: 'verify', bound, scanned, nc1Cases,
    mismatches: mismatches.length, samples: mismatches.slice(0, 10),
    elapsedSec: Math.round((Date.now() - t0) / 100) / 10,
  };
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, `k63inc1-${mode}-${bound}.json`), JSON.stringify(res, null, 1) + '\n');
  console.log(JSON.stringify(res).slice(0, 800));
}
main();
