#!/usr/bin/env node
// gauss-pattern.js — Gaussian origin pattern of class points for failures.
// For each failure (h,t,b) and each of its CLASS-CONIC points (c,y,o,ray):
//   gamma0 = o + 2hy*i (Norm M). For each split prime p | M:
//     e  = v_p(M), e_t = v_p(t^2+h^2), e_b = v_p(b^2+h^2)  (e = e_t + e_b)
//     f  = v_pi(gamma0)  (canonical pi from the roster build)
//     a_t = v_pi(t+hi), a_b = v_pi(b+hi)
//   Classification of gamma0 per prime:
//     one-sided (e_t=0 xor e_b=0): full iff f in {0,e}; PROPER iff 0<f<e
//     two-sided: full-assignable iff f in {0, e_t, e_b, e}
//   Overall: 'full' iff every prime full-assignable (gamma = unit*(t±hi)(b±hi));
//   'proper-forced' iff some one-sided prime has 0<f<e; else 'proper-amb'
//   (some two-sided prime not full-assignable).
// Baselines Z1 (c=0), Z2 (c=1), Z3 (c=k) are included for comparison.
// Usage: node gauss-pattern.js CENSUS.json OUT.json [maxFailures]
'use strict';
const fs = require('fs');
const { isqrtN } = require('./ksmall-lib.js');
const { factorBig } = require('./lib-extra.js');

function sqrtMinus1(p) {
  for (let g = 2n; ; g++) {
    let x = 1n, e = (p - 1n) / 4n, base = g % p;
    while (e > 0n) { if (e & 1n) x = x * base % p; base = base * base % p; e >>= 1n; }
    if ((x * x) % p === p - 1n) return x;
  }
}
function gaussianPrimeOf(p) {
  const x = sqrtMinus1(p);
  let r0 = [p, 0n], r1 = [x % p, 1n];
  let guard = 0;
  while (guard++ < 200) {
    const n1 = r1[0] * r1[0] + r1[1] * r1[1];
    if (n1 === p) return r1;
    const num0 = r0[0] * r1[0] + r0[1] * r1[1];
    const num1 = -r0[0] * r1[1] + r0[1] * r1[0];
    const q0 = num0 / n1, q1 = num1 / n1;
    const qq0 = num0 - q0 * n1 > n1 / 2n ? q0 + 1n : q0;
    const qq1 = num1 - q1 * n1 > n1 / 2n ? q1 + 1n : q1;
    const r2 = [r0[0] - qq0 * r1[0] + qq1 * r1[1], r0[1] - qq0 * r1[1] - qq1 * r1[0]];
    const n2 = r2[0] * r2[0] + r2[1] * r2[1];
    if (n2 >= n1 || n2 === 0n) break;
    r0 = r1; r1 = r2;
  }
  for (let a = 1n; a * a < p; a++) { const b2 = p - a * a; const b = isqrtN(b2); if (b * b === b2) return [a, b]; }
  throw new Error('gaussianPrime fail ' + p);
}
function piExp(z, pi, emax) { // exponent of pi in Gaussian integer z
  let cnt = 0, cur = z;
  for (let i = 0; i < emax; i++) {
    const n = pi[0] * pi[0] + pi[1] * pi[1];
    const re = cur[0] * pi[0] + cur[1] * pi[1];
    const im = cur[1] * pi[0] - cur[0] * pi[1];
    if (re % n !== 0n || im % n !== 0n) break;
    cur = [re / n, im / n]; cnt++;
  }
  return cnt;
}

const census = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const OUT = process.argv[3];
const MAXF = Number(process.argv[4] || 1e9);

const failures = census.failures.filter(f => f.ic > 3).slice(0, MAXF);
const results = [];
for (const f of failures) {
  const { h, t, b } = f;
  const facT = factorBig(BigInt(t) * BigInt(t) + BigInt(h * h));
  const facB = factorBig(BigInt(b) * BigInt(b) + BigInt(h * h));
  const facM = new Map();
  for (const [p, e] of facT) facM.set(p, (facM.get(p) || 0) + e);
  for (const [p, e] of facB) facM.set(p, (facM.get(p) || 0) + e);
  const split = [];
  for (const [p, e] of facM) {
    if (Number(p % 4n) === 1) split.push({ p: p.toString(), pi: gaussianPrimeOf(p), e });
  }
  const zt = [BigInt(t), BigInt(h)], zb = [BigInt(b), BigInt(h)];
  const primes = [], primesOut = [];
  for (const s of split) {
    const e_t = facT.get(BigInt(s.p)) || 0, e_b = facB.get(BigInt(s.p)) || 0;
    const a_t = piExp(zt, s.pi, e_t), a_b = piExp(zb, s.pi, e_b);
    primes.push({ p: s.p, e: s.e, e_t, e_b, a_t, a_b, pi: s.pi });
    primesOut.push({ p: s.p, e: s.e, e_t, e_b, a_t, a_b });
  }
  const k = h + 1;
  const rec = { h, t, b, ic: f.ic, primes: primesOut, pts: [] };
  for (const pt of f.pts) {
    const gamma0 = [BigInt(pt.o), BigInt(2 * h * pt.y)];
    const fv = {};
    let fullOK = true, properForced = false, properAmb = false;
    for (const pr of primes) {
      const fval = piExp(gamma0, pr.pi, pr.e);
      fv[pr.p] = fval;
      if (pr.e_t === 0 || pr.e_b === 0) {
        if (fval !== 0 && fval !== pr.e) properForced = true;
      } else {
        if (![0, pr.e_t, pr.e_b, pr.e].includes(fval)) { fullOK = false; properAmb = true; }
      }
      if (pr.e_t === 0 && pr.e_b === 0) throw new Error('prime not in M?');
    }
    // full also requires one-sided primes at 0 or e (already checked) and
    // two-sided full-assignable; but full assignment across primes must be
    // simultaneously consistent with (t±hi)(b±hi): the sign choice is global
    // per side. Check: exists s_t, s_b in {+,-} with f = (s_t=+ ? a_t : e_t-a_t) + (s_b=+ ? a_b : e_b-a_b) for all p.
    let fullConsistent = false;
    for (const st of [1, -1]) for (const sb of [1, -1]) {
      let ok = true;
      for (const pr of primes) {
        const want = (st > 0 ? pr.a_t : pr.e_t - pr.a_t) + (sb > 0 ? pr.a_b : pr.e_b - pr.a_b);
        if (fv[pr.p] !== want) { ok = false; break; }
      }
      if (ok) fullConsistent = true;
    }
    const cls = fullConsistent ? 'full(Z1/Z2-type)' : (properForced ? 'proper-forced' : (properAmb ? 'proper-amb' : 'proper-other'));
    rec.pts.push({ c: pt.c, y: pt.y, ray: pt.ray, f: fv, cls });
  }
  results.push(rec);
}
fs.writeFileSync(OUT, JSON.stringify(results, null, 1) + '\n');
console.error('done: ' + results.length + ' failures analyzed');
