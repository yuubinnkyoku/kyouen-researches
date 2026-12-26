#!/usr/bin/env node
// ksmall.js — complete finite reduction of all k <= 11 to the divisor pairs of
// the kscan equation, using K-DIV-H (h | k-1 for primitive solutions).
//
// Theorem (K-DIV-H, hand-proved in this kit): every solution of the kscan
// equation ((k-1)t+kh)((k-1)b+kh) = k*h^2*(2k^2-2k+1) that passes the
// primitivity filter gcd(A1, 2h) = 1 (A1 = tb + h^2) satisfies h | k-1.
// Proof: expand the kscan equation, divide by (k-1), add (k-1)h^2:
//   (k-1)*A1 + kh*(t+b) = (2k^2-1)*h^2   (master linear identity)
// Reducing mod h: (k-1)*A1 = 0 (mod h), so h/gcd(h,k-1) | A1. Since also
// h/gcd(h,k-1) | h, primitivity forces h/gcd(h,k-1) = 1, i.e. h | k-1.
//
// Hence for k <= 11 only the finitely many h | (k-1) can host primitive
// solutions. For each such (h,k) pair we enumerate ALL solutions of the
// kscan equation via its positive divisor splits P'*Q' = k*h^2*C_k
// (P' = (k-1)t+kh, Q' = (k-1)b+kh) and run the FULL published ladder,
// including the class-size-3 witness check verifyTB (ksolve.js v2).
// If every pair dies, then NO k <= 11 witness exists at any h >= 1
// (universal, given the published universal prerequisites).
//
// Modes:
//   ksmall          - run all 27 pairs of k in {2..11}
//   ksmall KNIFE k h - dump all kscan solutions of one pair with stage detail
// Usage: node ksmall.js [k h]
'use strict';
const L = require('./ksmall-lib.js');
const gcd = L.gcd;

function divisors(n) {
  const ds = [];
  for (let d = 1; d * d <= n; d++) if (n % d === 0) { ds.push(d); if (d * d !== n) ds.push(n / d); }
  return ds.sort((a, b) => a - b);
}

// enumerate ALL (t,b) solving the kscan equation for fixed (h,k), window t>h, b>t
function kscanSolutions(h, k) {
  const C = 2 * k * k - 2 * k + 1;
  const N = k * h * h * C;
  const out = [];
  for (const P of divisors(N)) {
    const Q = N / P;
    if (Q <= P) continue;                       // b > t
    const r = k * h % (k - 1);
    if (P % (k - 1) !== r || Q % (k - 1) !== r) continue;
    const t = (P - k * h) / (k - 1);
    const b = (Q - k * h) / (k - 1);
    if (t <= h || b <= t) continue;              // window
    out.push({ t, b, P, Q, N });
  }
  return out;
}

function stages(h, k, cand) {
  const { t, b } = cand;
  if ((t - b) % 2 !== 0) return { stage: 'parity', t, b };
  const A1 = t * b + h * h;
  if (A1 % 2 !== 1) return { stage: 'A1odd', t, b, A1 };
  const q0 = 2 * h, kx = ((A1 % q0) + q0) % q0;
  if (kx === 0 || gcd(kx, q0) !== 1) return { stage: 'primitivity', t, b, A1, kx };
  const tb = t * b;
  if (tb % k !== 0) return { stage: 'kdiv-tb', t, b, A1, kx };
  const m = tb / k, n = 2 * k * h * h;
  const U = (t + h) * (b + h);
  if (m + n !== U) return { stage: 'MN-sum', t, b, m, n, U };
  if (n * n - U * U + 2 * U * m - m * m !== 0) { /* disc check below */ }
  const disc = (n - m) * (n - m);
  const s2 = U * U - 8 * h * h * tb;
  if (disc !== s2) return { stage: 'disc', t, b };
  const wit = L.verifyTB(h, t, b);
  if (!wit.length) {
    const why = L.whyTB(h, t, b);
    return { stage: 'classSize:' + (why && why.stage ? why.stage : 'verifyTB'), t, b, A1, kx, m, n };
  }
  return { stage: 'WITNESS', t, b, A1, kx, m, n, wit: wit[0] };
}

function runPair(h, k) {
  const cands = kscanSolutions(h, k);
  const res = { h, k, nCands: cands.length, stageCounts: {}, witnesses: [], deepest: [] };
  for (const c of cands) {
    const r = stages(h, k, c);
    res.stageCounts[r.stage] = (res.stageCounts[r.stage] || 0) + 1;
    if (r.stage === 'WITNESS') res.witnesses.push({ t: r.t, b: r.b, kx: r.kx, m: r.m, n: r.n });
    else if (r.stage.startsWith('classSize')) res.deepest.push({ t: r.t, b: r.b, kx: r.kx, m: r.m, n: r.n, why: r.stage });
  }
  return res;
}

function main() {
  if (process.argv[2]) {
    const k = +process.argv[2], h = +process.argv[3];
    const cands = kscanSolutions(h, k);
    const detail = cands.map(c => ({ ...c, ...stages(h, k, c) }));
    console.log(JSON.stringify({ mode: 'ksmall-pair', h, k, nCands: cands.length, detail }, null, 1));
    return;
  }
  const pairs = [];
  for (let k = 2; k <= 11; k++) for (let h = 1; h <= k - 1; h++) if ((k - 1) % h === 0) pairs.push([h, k]);
  const perPair = pairs.map(([h, k]) => runPair(h, k));
  const allKilled = perPair.every(r => r.witnesses.length === 0);
  console.log(JSON.stringify({
    mode: 'ksmall', theorem: 'K-DIV-H: h | k-1 for primitive kscan solutions',
    nPairs: pairs.length, pairs: pairs.map(([h, k]) => `${h}|k=${k}`).join(' '),
    perPair, allKilled,
    verdict: allKilled ? 'NO k<=11 witness exists at ANY h>=1 (universal given published prerequisites)' : 'WITNESS FOUND - k>=12 observation BROKEN',
  }, null, 1));
}
main();
