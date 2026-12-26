#!/usr/bin/env node
// probe.js — K-PARAM case analysis: enumerate ALL integer solutions of the
// (m,n) system (Case A) with y3-integrality (either root), WITHOUT witness/
// roster/primitivity filtering, and record whether m | tb, which root is
// integral, and primitivity status. Goal: determine exactly which cases a
// proof of K-PARAM must handle.
//
// System: m + n = (t+h)(b+h), mn = 2h^2*tb, 1 <= m < 2h^2, b > t > h, t === b (mod 2)
// b = m(h(t+h) - m) / ((2h^2 - m)t - mh)   [integer required]
// root1 integral <=> 2h | tb + h^2 - m        (y3 = (tb+h^2-m)/(2h))
// root2 integral <=> 2h | m - h(t+b)          (y3' = (m-h(t+b))/(2h))
'use strict';

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }

function probe(HMIN, HMAX) {
  const out = { HMIN, HMAX, perH: [], totals: { sysSol: 0, intSol: 0, mDiv: 0, mNotDiv: 0, mNotDivPrim: 0 } };
  for (let h = HMIN; h <= HMAX; h++) {
    const H2 = h * h;
    const Bh = BigInt(h), H2b = BigInt(H2);
    let sysSol = 0, intSol = 0, mDiv = 0, mNotDiv = 0;
    const bad = [];
    const badPrim = [];
    for (let m = 1; m < 2 * H2; m++) {
      const den0 = 2 * H2 - m;
      const rad = Math.sqrt(m * ((m - H2) * (m - H2) + H2 * H2));
      const tp = (m * h + rad) / den0, tm = (m * h - rad) / den0;
      let tlo = Math.max(h + 1, Math.floor(m * h / den0) + 1, Math.floor(tm) + 1);
      let thi = Math.ceil(tp) - 1;
      const Mb = BigInt(m), den0b = BigInt(den0), mhb = BigInt(m * h);
      for (let t = tlo; t <= thi; t++) {
        const den = den0b * BigInt(t) - mhb;
        if (den <= 0n) continue;
        const num = Mb * (Bh * BigInt(t + h) - Mb);
        if (num <= 0n) continue;
        if (num % den !== 0n) continue;
        const b = num / den;
        if (b <= BigInt(t)) continue;
        if ((b - BigInt(t)) % 2n !== 0n) continue;
        sysSol++;
        const tb = BigInt(t) * b;
        const r1 = (tb + H2b - Mb) % (2n * Bh) === 0n;
        const r2 = (Mb - Bh * (BigInt(t) + b)) % (2n * Bh) === 0n;
        if (!r1 && !r2) continue;
        intSol++;
        const mdiv = tb % Mb === 0n;
        if (mdiv) { mDiv++; continue; }
        mNotDiv++;
        const A1 = tb + H2b;
        const kx = Number(A1 % (2n * Bh));
        const prim = kx !== 0 && gcd(kx, 2 * h) === 1;
        const rec = { h, m, t, b: b.toString(), r1, r2, kx, prim, A1odd: A1 % 2n === 1n };
        bad.push(rec);
        if (prim) badPrim.push(rec);
      }
    }
    out.perH.push({ h, sysSol, intSol, mDiv, mNotDiv });
    out.totals.sysSol += sysSol; out.totals.intSol += intSol;
    out.totals.mDiv += mDiv; out.totals.mNotDiv += mNotDiv;
    out.totals.mNotDivPrim += badPrim.length;
    if (bad.length) out.perH[out.perH.length - 1].bad = bad.slice(0, 8);
    if (h % 10 === 0 || mNotDiv > 0) console.error(`h=${h}: sys=${sysSol} int=${intSol} mDiv=${mDiv} mNotDiv=${mNotDiv}${badPrim.length ? " PRIM_BAD=" + badPrim.length : ""}`);
  }
  return out;
}

const HMIN = +process.argv[2] || 2, HMAX = +process.argv[3] || 120;
const res = probe(HMIN, HMAX);
console.log(JSON.stringify(res));
