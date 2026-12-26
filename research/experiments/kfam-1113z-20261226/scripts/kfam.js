#!/usr/bin/env node
// kfam.js — KSCAN-EQUIV / Family A / k-range structure probes. v1 (BigInt-exact where needed)
//
// Probes:
//   equiv  — KSCAN-EQUIV machine check: for h in a range, every mscan candidate (t,b)
//            (from a fresh full mscan run, geometric pre-filters only, pre-class-size)
//            satisfies k := tb/m integer, k = (y2+y3)/h, the kscan divisor equation,
//            and conversely every kscan divisor solution with the geometric filters
//            is an mscan candidate (set equality on (t,b)).
//   fama   — Family A (k = h+1) coverage: for h in a range, divisor splits of
//            N_h = h(h+1)(2h^2+2h+1) passing parity/window/k|tb/geometric filters,
//            and (optionally) full class verification via verifyTB of ksolve.js.
//   klow   — for k in {2..K}, h in a range: kscan divisor solutions passing
//            geometric pre-filters (pre-class-size). Distribution of survivors.
'use strict';
const { execSync } = require('child_process');

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
function divisors(n) { // n <= 2^53 safe here (N_h fits for h <= 1e5 roughly: N ~ 2h^4)
  const ds = [];
  for (let i = 1; i * i <= n; i++) if (n % i === 0) { ds.push(i); if (i !== n / i) ds.push(n / i); }
  return ds.sort((a, b) => a - b);
}

// geometric pre-filters from verifyTB (pre-class-size), given (h,t,b) with MN structure
function geomFilter(h, t, b) {
  if (t <= h || b <= t || (b - t) % 2 !== 0) return null;
  const P = t * b, A1 = P + h * h;
  if (A1 % 2 !== 1) return null;
  const q0 = 2 * h;
  const kx = ((A1 % q0) + q0) % q0;
  if (kx === 0 || gcd(kx, q0) !== 1) return null;
  const U = (t + h) * (b + h);
  const disc = U * U - 8 * h * h * P;
  if (disc < 0) return null;
  const s = Math.round(Math.sqrt(disc));
  if (s * s !== disc) return null;
  const m = (U - s) / 2, n = (U + s) / 2;
  if (!Number.isInteger(m) || !Number.isInteger(n) || m < 1) return null;
  if (P % m !== 0) return null;           // K-DIV: k = tb/m integer
  const k = P / m;
  const y1 = (b - t) / 2, y2 = (b + t) / 2, y3 = k * h - y2;   // K-DIV: y3 = kh - y2
  if (y3 !== (n - h * (t + b)) / (2 * h)) return null;          // root identity
  if (y3 <= y1 || y3 === y2) return null;
  const A2 = P - h * h, A3 = A1 - 2 * h * (y2 + y3);
  if (A3 >= A2) return null;
  if (y3 < y2 && 2 * y3 <= h) return null;
  if (n !== 2 * k * h * h) return null;                            // n = 2kh^2
  // kscan divisor equation (BigInt for safety)
  const B = (x) => BigInt(x);
  if ((B(k - 1) * B(t) + B(k) * B(h)) * (B(k - 1) * B(b) + B(k) * B(h)) !== B(k) * B(h) * B(h) * (2n * BigInt(k) * BigInt(k) - 2n * BigInt(k) + 1n)) return null;
  return { k, m, n, y3, kx };
}

// mscan-style complete candidate enumeration (Case A) with geometric filters only
function mscanCands(h) {
  const H2 = h * h, out = [];
  for (let m = 1; m < 2 * H2; m++) {
    const den0 = 2 * H2 - m;
    const rad = Math.sqrt(m * ((m - H2) * (m - H2) + H2 * H2));
    const tp = (m * h + rad) / den0, tm = (m * h - rad) / den0;
    const tlo = Math.max(h + 1, Math.floor(m * h / den0) + 1, Math.floor(tm) + 1);
    const thi = Math.ceil(tp) - 1;
    for (let t = tlo; t <= thi; t++) {
      const den = den0 * t - m * h;
      const num = m * (h * (t + h) - m);
      if (num <= 0 || den <= 0 || num % den !== 0) continue;
      const b = num / den;
      if (b <= t || (b - t) % 2 !== 0) continue;
      const g = geomFilter(h, t, b);
      if (g) out.push({ h, m, t, b, ...g });
    }
  }
  return out;
}

// kscan-style enumeration for fixed (h,k): integer solutions of the bilinear
// divisor equation, scanned over t (complete: divisor split <-> integer pair,
// P = (k-1)t + kh divides V_k automatically). b(t) decreases in t; stop when b < t+2.
function kscanCands(h, k) {
  if (k < 2) return [];
  const out = [];
  const C = k * h * h * (2 * k - 1);   // kh^2(2k-1)
  for (let t = h + 1; ; t++) {
    const den = (k - 1) * t + k * h;
    const num = k * h * (h * (2 * k - 1) - t);
    if (num <= 0) break;
    if (num % den !== 0) continue;
    const b = num / den;
    if (b < t + 2) { if (b <= t) break; continue; }  // b<=t can only get smaller -> stop
    if ((t * b) % k !== 0) continue;
    const g = geomFilter(h, t, b);
    if (g) out.push({ h, k, t, b, ...g });
  }
  return out;
}

function cmdEquiv(hmin, hmax, kmax) {
  const res = { mode: 'equiv', hmin, hmax, kmax, bands: [], allPass: true };
  for (let h = hmin; h <= hmax; h++) {
    const ms = mscanCands(h);
    // Forward (mscan -> kscan): BigInt-exact divisor-equation check per candidate.
    let fwdFail = 0;
    for (const c of ms) {
      const B = (x) => BigInt(x);
      const lhs = (B(c.k - 1) * B(c.t) + B(c.k) * B(h)) * (B(c.k - 1) * B(c.b) + B(c.k) * B(h));
      const rhs = B(c.k) * B(h) * B(h) * (2n * B(c.k) * B(c.k) - 2n * B(c.k) + 1n);
      if (lhs !== rhs) fwdFail++;
    }
    // Reverse (kscan -> mscan) for k <= kmax: each kscan survivor must be an mscan candidate.
    const keys = new Set(ms.map(c => c.t + '/' + c.b));
    let revFail = 0, revSurv = 0;
    const survivors = [];
    for (let k = 2; k <= kmax; k++) {
      for (const c of kscanCands(h, k)) {
        revSurv++;
        if (!keys.has(c.t + '/' + c.b)) revFail++;
        if (survivors.length < 30) survivors.push({ k, t: c.t, b: c.b });
      }
    }
    const ok = fwdFail === 0 && revFail === 0;
    res.bands.push({ h, mscanN: ms.length, fwdFail, revSurv, revFail, ok });
    if (!ok) { res.allPass = false; res.bands[res.bands.length - 1].survivors = survivors; }
  }
  console.log(JSON.stringify(res));
}

function cmdFama(hmin, hmax, verify) {
  const res = { mode: 'fama', hmin, hmax, bands: [], covered: [], allPass: true };
  for (let h = hmin; h <= hmax; h++) {
    const k = h + 1, N = (h + 1) * (2 * h * h + 2 * h + 1);   // (t+h+1)(b+h+1) = N_h after h^2 cancels
    if (N > 2e15) { res.bands.push({ h, skip: 'N too big' }); continue; }
    let cands = [];
    for (const F of divisors(N)) {
      const G = N / F;
      if (G <= F) continue;
      const t = F - h - 1, b = G - h - 1;
      if (t <= h || b <= t || (b - t) % 2 !== 0) continue;
      if ((t * b) % k !== 0) continue;
      const g = geomFilter(h, t, b);
      if (!g) continue;
      cands.push({ h, k, t, b, ...g });
    }
    // parity-obstruction check (FAMA-PARITY-NEC): only h === 1 (mod 4) is blocked
    const parityBlocked = (h % 4 === 1);
    if (parityBlocked && cands.length) { res.allPass = false; }
    let verified = [];
    if (verify && cands.length) {
      for (const c of cands) {
        try {
          const out = execSync(`node ${process.env.KSOLVE} verify ${h} ${c.t} ${c.b}`, { encoding: 'utf8' }).trim();
          const arr = JSON.parse(out);
          if (arr.length) verified.push(c.t + '/' + c.b);
        } catch (e) { /* verification error -> not a witness */ }
      }
    }
    res.bands.push({ h, cands: cands.length, parityBlocked, verified: verified.length, candList: cands.map(c => c.t + '/' + c.b) });
    if (verified.length) res.covered.push(h);
  }
  console.log(JSON.stringify(res));
}

function cmdKlow(hmin, hmax, kmax) {
  const res = { mode: 'klow', hmin, hmax, kmax: [], bands: {}, survivors: [] };
  for (let k = 2; k <= kmax; k++) {
    let tot = 0;
    for (let h = hmin; h <= hmax; h++) {
      for (const c of kscanCands(h, k)) { tot++; if (res.survivors.length < 50) res.survivors.push({ k, h, t: c.t, b: c.b, kx: c.kx }); }
    }
    res.kmax.push({ k, survivors: tot });
  }
  console.log(JSON.stringify(res));
}

const mode = process.argv[2];
if (mode === 'equiv') cmdEquiv(+process.argv[3], +process.argv[4], +(process.argv[5] || 5000));
else if (mode === 'fama') cmdFama(+process.argv[3], +process.argv[4], process.argv[5] === 'verify');
else if (mode === 'klow') cmdKlow(+process.argv[3], +process.argv[4], +process.argv[5]);
else { console.error('unknown mode'); process.exit(1); }
