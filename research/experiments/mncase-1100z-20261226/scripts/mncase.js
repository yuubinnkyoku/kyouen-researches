#!/usr/bin/env node
// mncase.js — CASEB-EMPTY + K-DIV (K-PARAM resolution) verifier. v1 (BigInt-exact)
//
// Theorems under verification (full proofs in the kit README):
//
//   CASEB-EMPTY (universal, elementary):
//     For h >= 1, t > h, b > 0 and positive (m, n) with m <= n solving
//       m + n = (t+h)(b+h),  m*n = 2h^2*tb,
//     necessarily m < 2h^2*t/(t+h) < 2h^2.
//     (Case B: m > h(t+h) is empty; the middle band is excluded by the
//      sign of the b-formula b*(2h^2*t - m(t+h)) = m*(h(t+h) - m).)
//
//   K-DIV (universal, resolves the K3432 K-PARAM conjecture):
//     Every primitive (-h,h,0)-shaped triple (standard config, any class size)
//     with third point y3 >= 1 satisfies
//       k := (y2+y3)/h  is an integer, k >= 2   (k = X/h = T/h, x-gap law)
//       y3 = k*h - y2
//       n = 2*k*h^2,  m*k = tb  (so m | tb, k = tb/m)
//       ((k-1)t + kh)((k-1)b + kh) = k*h^2*(2k^2-2k+1)
//     and the master quadratic's other root (m - h(t+b))/(2h) is negative.
//
// Modes:
//   wit <dir>            — verify all published mscan witnesses (3 JSONs)
//   box [H T B]          — direct finite-box check of CASEB-EMPTY
//   ident                — identity spot-checks on all witnesses (Vieta, circle)
'use strict';

function isqrtN(n) {
  if (n < 0n) return -1n;
  if (n < 2n) return n;
  let x = n, y = (n + 1n) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}

// ---- load published witnesses ---------------------------------------------
function loadWitnesses(dir) {
  const fs = require('fs');
  const files = ['mscan-4-60.json', 'mscan-61-90.json', 'mscan-91-120.json'];
  const wits = [];
  for (const f of files) {
    const j = JSON.parse(fs.readFileSync(dir + '/' + f, 'utf8'));
    for (const per of j.perH) {
      for (const hit of per.hits) wits.push({ file: f, h: per.h, ...hit });
    }
  }
  return wits;
}

// ---- recompute the (m,n,k,y3) structure from (h,t,b); all BigInt -----------
function mnStructure(h, t, b) {
  const H = BigInt(h), T = BigInt(t), B = BigInt(b);
  const P = T * B;                       // tb
  const U = (T + H) * (B + H);           // (t+h)(b+h)
  const disc = U * U - 8n * H * H * P;
  if (disc < 0n) return { disc, ok: false };
  const s = isqrtN(disc);
  if (s * s !== disc) return { disc, ok: false };
  const m = (U - s) / 2n, n = (U + s) / 2n;
  return { disc, s, m, n, U, P, ok: true };
}

// ---- wit mode ---------------------------------------------------------------
function cmdWit(dir) {
  const wits = loadWitnesses(dir);
  const res = { mode: 'wit', nWits: wits.length, fails: [], stats: {}, perFile: {} };
  let kmin = null, kmax = null;
  for (const w of wits) {
    const H = BigInt(w.h), T = BigInt(w.t), B = BigInt(w.b);
    const P = T * B;
    const st = mnStructure(w.h, w.t, w.b);
    const bad = [];
    if (!st.ok) { bad.push('disc not square'); }
    else {
      const { m, n, s } = st;
      // MN system
      if (m + n !== st.U) bad.push('m+n');
      if (m * n !== 2n * H * H * P) bad.push('mn=2h^2tb');
      if (m < 1n || m > n) bad.push('m range');
      // y3 roots
      const T0 = P + H * H - H * (T + B);
      if ((T0 + s) % (4n * H) !== 0n) bad.push('4h | T0+s');
      const y3 = (T0 + s) / (4n * H);
      if (y3 < 1n) bad.push('y3>=1');
      if (T0 - s >= 0n) bad.push('T0-s>=0 (other root not negative)');
      const y2 = (B + T) / 2n, y1 = (B - T) / 2n;
      if (2n * (B + T) % 4n !== 0n) bad.push('parity t,b');
      // K-DIV claims
      if ((y2 + y3) % H !== 0n) bad.push('h | y2+y3');
      const k = (y2 + y3) / H;
      if (k < 2n) bad.push('k>=2');
      if (y3 !== k * H - y2) bad.push('y3=kh-y2');
      if (P % m !== 0n) bad.push('m | tb');
      const kByTb = P / m;
      if (kByTb !== k) bad.push('k = tb/m');
      if (n !== 2n * k * H * H) bad.push('n = 2kh^2');
      // published k string
      if (w.k !== undefined && BigInt(w.k) !== k) bad.push('published k mismatch');
      // CASE A (exact rational inequality: m(t+h) < 2h^2 t)
      if (m * (T + H) >= 2n * H * H * T) bad.push('Case A violated');
      // master quadratic (Vieta spot check)
      const mq = 2n * H * y3 * y3 + (H * (T + B) - P - H * H) * y3 + H * P - y2 * (P + H * H);
      if (mq !== 0n) bad.push('master quadratic');
      // circle equation for the third point + master identity
      const A1 = P + H * H;
      const A3 = A1 - 2n * H * (y2 + y3);
      if (A1 - A3 !== 2n * H * (y2 + y3)) bad.push('master identity');
      const M = (T * T + H * H) * (B * B + H * H);
      if (BigInt(w.M) !== M) bad.push('M recomputation');
      if (A3 * A3 + (2n * H * y3) * (2n * H * y3) !== M) bad.push('circle eq point3');
      if (kmin === null || k < kmin) kmin = k;
      if (kmax === null || k > kmax) kmax = k;
    }
    if (bad.length) res.fails.push({ w, bad });
    const fk = w.file;
    res.perFile[fk] = (res.perFile[fk] || 0) + 1;
  }
  res.stats.kmin = kmin ? kmin.toString() : null;
  res.stats.kmax = kmax ? kmax.toString() : null;
  res.allPass = res.fails.length === 0;
  res.nFails = res.fails.length;
  res.nWits = wits.length;
  delete res.fails; // keep output compact; failures are fatal anyway
  return res;
}

// ---- box mode (direct CASEB-EMPTY finite check) ------------------------------
function cmdBox(HMAX, TMAX, BMAX) {
  let cand = 0, squareDisc = 0, caseA = 0, viol = 0;
  const fails = [];
  for (let h = 1; h <= HMAX; h++) {
    const H = BigInt(h), H2 = BigInt(h * h);
    for (let t = h + 1; t <= TMAX; t++) {
      const T = BigInt(t);
      for (let b = t + 2; b <= BMAX; b += 2) {
        cand++;
        const B = BigInt(b), P = T * B;
        const U = (T + H) * (B + H);
        const disc = U * U - 8n * H * H * P;
        if (disc < 0n) continue;
        const s = isqrtN(disc);
        if (s * s !== disc) continue;
        squareDisc++;
        const m = (U - s) / 2n, n = (U + s) / 2n;
        // verify MN system exactness
        if (m * n !== 2n * H * H * P || m + n !== U) { viol++; fails.push({ h, t, b, why: 'MN' }); continue; }
        // CASEB-EMPTY claim: m(t+h) < 2h^2 t  (exact integers)
        if (m * (T + H) < 2n * H2 * T) caseA++;
        else { viol++; fails.push({ h, t, b, m: m.toString(), why: 'caseB/middle' }); }
      }
    }
  }
  return { mode: 'box', HMAX, TMAX, BMAX, cand, squareDisc, caseA, viol, fails: fails.slice(0, 20), allPass: viol === 0 };
}

function main() {
  const mode = process.argv[2] || 'wit';
  if (mode === 'wit') {
    const dir = process.argv[3];
    console.log(JSON.stringify(cmdWit(dir)));
  } else if (mode === 'box') {
    const HMAX = +process.argv[3] || 12, TMAX = +process.argv[4] || 120, BMAX = +process.argv[5] || 2000;
    console.log(JSON.stringify(cmdBox(HMAX, TMAX, BMAX)));
  } else { console.error('unknown mode'); process.exit(1); }
}
main();
