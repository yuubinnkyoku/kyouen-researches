#!/usr/bin/env node
// crosscheck.js — INDEPENDENT verification of dmineq witnesses.
// Deliberately avoids the Gaussian-factorization path of ksolve.js.
// For each witness (h, t, b) from the mscan outputs it re-derives everything
// from scratch with plain BigInt arithmetic:
//   1. parity lemma: h even => t,b odd; h odd => t,b even
//   2. A1 = tb + h^2 odd, kx = A1 mod 2h, gcd(kx, 2h) = 1 (primitivity)
//   3. disc = [(t+h)(b+h)]^2 - 8h^2*tb is a perfect square s^2
//   4. y3 = (tb + h^2 - h(t+b) + s)/(4h) integral, distinct, ordered
//   5. circle membership: A_i^2 + (2h*y_i)^2 = M for all three points
//   6. master identity A1 - A3 = 2h(y2 + y3)
//   7. class congruence A1 = A2 = A3 (mod 2h)
//   8. shape recomputed with a fresh implementation of the repo's
//      D/Dx/Dy/z/Dpred/Dabs definitions => (z, Dx, Dy) = (-h, h, 0), D = h,
//      Dpred = Dabs = D
//   9. k=3 exactness by BRUTE good-pair enumeration for M <= 1e13
//      (independent of any factorization); for larger M the exactness
//      certificate is the factorization roster of ksolve.js.
'use strict';
const fs = require('fs');

function isqrt(n) { // BigInt integer sqrt
  if (n < 0n) throw new Error('neg');
  if (n < 2n) return n;
  let x = n, y = (n + 1n) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }

function crosscheck(h, t, b, claimed) {
  const errs = [];
  const q0 = 2 * h, H = BigInt(h), T = BigInt(t), B = BigInt(b), Q0 = BigInt(q0);
  if (t <= h || b <= t) errs.push('order');
  if ((t - b) % 2 !== 0) errs.push('parity-tb');
  // parity lemma
  if (h % 2 === 0 && (t % 2 !== 1 || b % 2 !== 1)) errs.push('parity-lemma');
  if (h % 2 === 1 && (t % 2 !== 0 || b % 2 !== 0)) errs.push('parity-lemma');
  const P = T * B;
  const A1 = P + H * H;
  if (A1 % 2n !== 1n) errs.push('A1-even');
  const kx = Number(A1 % Q0);
  if (kx === 0 || gcd(kx, q0) !== 1) errs.push('kx');
  const y1 = (B - T) / 2n, y2 = (B + T) / 2n;
  const U = (T + H) * (B + H);
  const disc = U * U - 8n * H * H * P;
  const s = isqrt(disc);
  if (s * s !== disc) errs.push('disc-not-square');
  // y3: try both signs, require the claimed y3
  let y3 = null, sign = null;
  for (const sg of [1n, -1n]) {
    const num = P + H * H - H * (B + T) + sg * s;
    if (num % (4n * H) !== 0n) continue;
    const cand = num / (4n * H);
    if (cand > y1 && cand !== y2 && cand !== y1) { y3 = cand; sign = sg; break; }
  }
  if (y3 === null) { errs.push('no-y3'); return { errs }; }
  const A2 = P - H * H;
  const A3 = A1 - 2n * H * (y2 + y3);
  if (A3 >= A2) errs.push('A3>=A2');
  // 5. circle membership
  const M = A1 * A1 + (2n * H * y1) ** 2n;
  if (A2 * A2 + (2n * H * y2) ** 2n !== M) errs.push('circle-P2');
  if (A3 * A3 + (2n * H * y3) ** 2n !== M) errs.push('circle-P3');
  // 6. master identity
  if (A1 - A3 !== 2n * H * (y2 + y3)) errs.push('master-id');
  // 7. class congruence
  const mmod = (x) => ((x % Q0) + Q0) % Q0;
  if (mmod(A1) !== mmod(A2) || mmod(A1) !== mmod(A3)) errs.push('congruence');
  // 8. shape, fresh implementation
  const w0x = BigInt((q0 - kx) % q0);
  const pts = [[A1, y1], [A2, y2], [A3, y3]].map(([A, y]) => {
    const An = (((A % Q0) + Q0) % Q0 === BigInt(kx)) ? A : -A; // normalize to +kx class (mathematical mod)
    return [(An + w0x) / Q0, y];
  });
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  let xmx = xs[0], xmn = xs[0];
  for (let i = 1; i < 3; i++) { if (xs[i] > xmx) xmx = xs[i]; if (xs[i] < xmn) xmn = xs[i]; }
  const X = xmx - xmn;
  const ysS = ys.slice().sort((a, b2) => (a < b2 ? 1 : a > b2 ? -1 : 0));
  const Tt = ysS[0] + ysS[1];
  const S = X > Tt ? X : Tt;
  const bb = xs.map((x, i) => x + ys[i]);
  const aa = xs.map((x, i) => x - ys[i]);
  let bmx = bb[0], amn = aa[0];
  for (let i = 1; i < 3; i++) { if (bb[i] > bmx) bmx = bb[i]; if (aa[i] < amn) amn = aa[i]; }
  const Ufull = bmx - amn;
  const D = 2n * S - Ufull;
  let pi = 0; for (let i = 1; i < 3; i++) if (bb[i] > bb[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (aa[i] < aa[qi]) qi = i;
  const Dx = X - (xs[pi] - xs[qi]);
  const Dy = Tt - (ys[pi] + ys[qi]);
  const z = aa[pi] - bb[qi];
  const Dpred = 2n * (Dy > Dx + z ? Dy : Dx + z) - z;
  const Dabs = (X > Tt ? X - Tt : Tt - X) + Dx + Dy;
  if (Dx !== BigInt(h) || Dy !== 0n || z !== BigInt(-h)) errs.push(`shape z=${z} Dx=${Dx} Dy=${Dy}`);
  if (D !== BigInt(h)) errs.push(`D=${D}`);
  if (Dpred !== D || Dabs !== D) errs.push(`Did Dpred=${Dpred} Dabs=${Dabs}`);
  // 9. brute k=3 exactness for moderate M
  let brute = null;
  if (M <= 10000000000000n) {
    const pairs = [];
    const r = isqrt(M);
    for (let o = 1n; o <= r; o += 2n) {
      const rem = M - o * o;
      if (rem <= 0n) break;
      if (rem % (4n * H * H) !== 0n) continue;
      const y2r = rem / (4n * H * H);
      const y = isqrt(y2r);
      if (y * y === y2r && y >= 1n) pairs.push([o, y]);
    }
    const inCl = pairs.filter(([o]) => {
      const rr = Number(o % Q0);
      return rr === kx || rr === (q0 - kx) % q0;
    });
    const want = new Set([`${A1}/${y1}`, `${A2}/${y2}`, `${A3 < 0n ? -A3 : A3}/${y3}`]);
    const got = new Set(inCl.map(([o, y]) => `${o}/${y}`));
    const ok3 = inCl.length === 3 && want.size === got.size && [...want].every(w => got.has(w));
    brute = { nGP: pairs.length, nClass: inCl.length, ok3 };
    if (!ok3) errs.push(`brute-class n=${inCl.length}`);
  }
  if (claimed && claimed.M !== M.toString()) errs.push("M-mismatch");
  return { errs, M, y3: y3.toString(), A1: A1.toString(), A2: A2.toString(), A3: A3.toString(),
    kx, sign: sign === 1n ? '+' : '-', brute, D: D.toString() };
}

function main() {
  const files = process.argv.slice(2);
  let nTot = 0, nErr = 0, nBrute = 0, nBruteOK = 0;
  const bad = [];
  for (const f of files) {
    const r = JSON.parse(fs.readFileSync(f, 'utf8'));
    for (const pH of r.perH) {
      for (const hit of pH.hits) {
        nTot++;
        const res = crosscheck(pH.h, hit.t, hit.b, hit);
        if (res.brute) { nBrute++; if (res.brute.ok3) nBruteOK++; }
        if (res.errs.length) { nErr++; bad.push({ h: pH.h, t: hit.t, b: hit.b, errs: res.errs }); }
      }
    }
  }
  console.log(JSON.stringify({ files, nTot, nErr, nBrute, nBruteOK, bad: bad.slice(0, 20) }, null, 1));
}
main();
