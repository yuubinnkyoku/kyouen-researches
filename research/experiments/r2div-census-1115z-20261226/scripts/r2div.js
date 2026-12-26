#!/usr/bin/env node
// r2div.js — DIVISOR-CENSUS verification kit (fastlane 1115z session).
//
// Universal theorem being verified (hand-proved separately):
//   DIVISOR-CENSUS: Case-A (m = h*sig < 2h^2, sig even, 2 <= sig <= 2h-2)
//   root-2-integral MN-solutions (m+n=(t+h)(b+h), mn=2h^2*tb, b>t>h,
//   t===b mod 2) are in bijection with divisor pairs (d1<d2) of
//   N(h,sig) = h*sig*((sig-h)^2 + h^2) satisfying
//     d1 = (2h-sig)*t - sig*h,  d2 = (2h-sig)*b - sig*h,
//     d_i === -sig*h (mod 2h-sig),  t === b (mod 2).
//   For the canonical population (t > h) positivity of d1 is automatic.
//
//   M-H2-COUNT: the m = h^2 subfamily (sig = h, h even) has exactly
//     N(h) = 0                      (h odd; sig=h odd never integral)
//     N(h) = (d((h/2)^2) - 1) / 2   (h even; d = divisor count)
//   members, in bijection with divisors u' of (h/2)^2 with u' < h/2 via
//   (t,b) = (h+2u', h+2v'), u'v' = (h/2)^2.
//
// Layers:
//   L1: divisor census (this file, new algebraic route) — P1 (scan population,
//       d1>0, b>t>=1), P2 (canonical, t>h), Pneg (sig>h, t<sig-h region, d1<0).
//   L2: independent sigma-formula scan with EXACT t-bounds (no heuristic breaks)
//       — must equal P1 row-for-row.
//   L3: canonical m-scan via CASEA-WINDOW (K3432 route) — must equal P2
//       row-for-row; also collects root-1-integral rows for scaling stats.
//   L5: M-H2-COUNT formula vs census (h even 2..50) + formula self-consistency
//       (two divisor-count implementations, h even 2..1000).
//   L6: scaling structure on P2 and on the root-1 integral canonical census.
// All row-level verifications use BigInt.
'use strict';
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
function divisorCount(n) { // trial division
  let c = 0; for (let i = 1; i * i <= n; i++) if (n % i === 0) c += (i * i === n) ? 1 : 2; return c;
}
function divisors(n) { const ds = []; for (let i = 1; i * i <= n; i++) if (n % i === 0) { ds.push(i); if (i !== n / i) ds.push(n / i); } return ds.sort((a, b) => a - b); }

// ---------- L1: divisor census ----------
function censusDiv(HMIN, HMAX) {
  const rows = []; // {h,sig,t,b,m,n,d1,d2,pop:'P1'/'P1tH'(also P2)}
  let checked = 0;
  for (let h = HMIN; h <= HMAX; h++) {
    for (let sig = 2; sig <= 2 * h - 2; sig += 2) {
      const w = 2 * h - sig;
      const r = ((-sig * h) % w + w) % w;
      const N = h * sig * ((sig - h) * (sig - h) + h * h);
      for (const d1 of divisors(N)) {
        if (d1 % w !== r) continue;
        const d2 = N / d1;
        if (d2 <= d1) continue;
        if (d2 % w !== r) continue;
        const t = (d1 + sig * h) / w;
        const b = (d2 + sig * h) / w;
        if ((b - t) % 2 !== 0) continue;
        const m = h * sig;
        // BigInt verification of MN + integrality (guards against any algebra slip)
        const B = (x) => BigInt(x);
        const tb = B(t) * B(b);
        const n = (B(h) * 2n * tb) / B(sig); // must be integer by theory
        if ((B(h) * 2n * tb) % B(sig) !== 0n) throw new Error('n not integer! ' + JSON.stringify({ h, sig, t, b }));
        if (B(m) + n !== B(t + h) * B(b + h)) throw new Error('m+n mismatch ' + JSON.stringify({ h, sig, t, b }));
        if (B(m) * n !== 2n * B(h * h) * tb) throw new Error('mn mismatch ' + JSON.stringify({ h, sig, t, b }));
        if ((B(m) - B(h) * (B(t) + B(b))) % B(2 * h) !== 0n) throw new Error('r2 integrality mismatch ' + JSON.stringify({ h, sig, t, b }));
        checked++;
        rows.push({ h, sig, t, b, m, n: Number(n), d1, d2, tGtH: t > h });
      }
    }
  }
  return { rows, checked };
}

// ---------- L2: independent sigma-formula scan with exact t bounds ----------
function censusSigmaExact(HMIN, HMAX) {
  const rows = [];
  for (let h = HMIN; h <= HMAX; h++) {
    for (let sig = 2; sig <= 2 * h - 2; sig += 2) {
      const w = 2 * h - sig;
      const pole = sig * h / w;
      const tStart = Math.floor(pole) + 1;
      // b>t <=> w*t^2 - 2*h*sig*t - h*sig*(h-sig) < 0  (valid for t>pole, den>0)
      // t+ = [h*sig + sqrt(h^2*sig^2 + w*h*sig*(h-sig))] / w
      const disc = h * h * sig * sig + w * h * sig * (h - sig);
      const tPlus = (h * sig + Math.sqrt(disc)) / w;
      const tMax = Math.floor(tPlus) + 1; // +1 slack; b>t checked explicitly
      for (let t = tStart; t <= tMax; t++) {
        const den = w * t - sig * h;
        if (den <= 0) continue;
        const num = h * sig * (t + h - sig);
        if (num <= 0) continue;
        if (num % den !== 0) continue;
        const b = num / den;
        if (b <= t) continue;
        if ((b - t) % 2 !== 0) continue;
        if ((sig - t - b) % 2 !== 0) continue;
        rows.push({ h, sig, t, b, m: h * sig });
      }
    }
  }
  return rows;
}

// ---------- Pneg: sig>h, t<sig-h region (d1<0 side, outside both scans) ----------
function censusNeg(HMIN, HMAX) {
  const rows = [];
  for (let h = HMIN; h <= HMAX; h++) {
    for (let sig = h + 1 + ((h + 1) % 2 === 0 ? 0 : 1); sig <= 2 * h - 2; sig += 2) { // sig even, sig>h
      for (let t = 1; t <= sig - h - 1; t++) {
        const den = sig * h - (2 * h - sig) * t; // = -(d1) > 0 in this region
        const num = h * sig * (sig - h - t);      // = -(orig num) > 0
        if (den <= 0 || num <= 0) continue;
        if (num % den !== 0) continue;
        const b = num / den;
        if (b <= t) continue;
        if ((b - t) % 2 !== 0) continue;
        if ((sig - t - b) % 2 !== 0) continue;
        // verify MN with BigInt
        const B = (x) => BigInt(x);
        const m = h * sig;
        const tb = B(t) * B(b);
        const n = (2n * B(h) * tb) / B(sig);
        if (B(m) + n !== B(t + h) * B(b + h) || B(m) * n !== 2n * B(h * h) * tb) throw new Error('Pneg MN mismatch');
        if ((B(m) - B(h) * (B(t) + B(b))) % B(2 * h) !== 0n) throw new Error('Pneg r2 mismatch');
        rows.push({ h, sig, t, b, m });
      }
    }
  }
  return rows;
}

// ---------- L3: canonical m-scan (CASEA-WINDOW route, K3432) ----------
function censusM(HMIN, HMAX, collectR1) {
  const r2rows = [];
  const r1rows = collectR1 ? [] : null;
  let nSys = 0, nInt = 0, acceptAutoViol = 0, y3posViol = 0;
  for (let h = HMIN; h <= HMAX; h++) {
    const H2 = h * h;
    for (let m = 1; m < 2 * H2; m++) {
      const den0 = 2 * H2 - m;
      const rad = Math.sqrt(m * ((m - H2) * (m - H2) + H2 * H2));
      const tp = (m * h + rad) / den0, tm = (m * h - rad) / den0;
      const tlo = Math.max(h + 1, Math.floor(m * h / den0) + 1, Math.floor(tm) + 1);
      const thi = Math.ceil(tp) - 1;
      const Mb = BigInt(m), den0b = BigInt(den0), mhb = BigInt(m * h), Bh = BigInt(h), H2b = BigInt(H2);
      for (let t = tlo; t <= thi; t++) {
        const den = den0b * BigInt(t) - mhb;
        if (den <= 0n) continue;
        const num = Mb * (Bh * BigInt(t + h) - Mb);
        if (num <= 0n) continue;
        if (num % den !== 0n) continue;
        const b = num / den;
        if (b <= BigInt(t)) continue;
        if ((b - BigInt(t)) % 2n !== 0n) continue;
        nSys++;
        const tb = BigInt(t) * b;
        // ACCEPT-AUTO check: canonical Case-A must always have m < tb (=> n > 2h^2 => acceptance)
        if (m >= Number(tb)) acceptAutoViol++;
        // Y3-POS check: canonical Case-A must always have m < tb + h^2 (=> root-1 y3 > 0)
        if (m >= Number(tb) + h * h) y3posViol++;
        const r1 = (tb + H2b - Mb) % (2n * Bh) === 0n;
        const r2 = (Mb - Bh * (BigInt(t) + b)) % (2n * Bh) === 0n;
        if (!r1 && !r2) continue;
        nInt++;
        const rec = { h, m, t, b: Number(b), sig: (m % h === 0) ? m / h : null };
        if (r2) r2rows.push(rec);
        if (r1 && collectR1) {
          // witness-acceptance flags: A3 = m - h(t+b) < A2 = tb - h^2
          const A3 = m - h * (t + Number(b)), A2 = Number(tb) - H2;
          const accept = A3 < A2;
          const kx = Number((tb + H2b) % (2n * Bh));
          const kxPrim = kx !== 0 && gcd(kx, 2 * h) === 1;
          const mDiv = tb % Mb === 0n;
          r1rows.push({ ...rec, accept, kx, kxPrim, mDiv });
        }
      }
    }
  }
  return { r2rows, r1rows, nSys, nInt, acceptAutoViol, y3posViol };
}

// ---------- main ----------
const HMIN = +(process.argv[2] || 2), HMAX = +(process.argv[3] || 50);
if (process.argv[4] === 'pneg') { // standalone Pneg sweep
  const rows = censusNeg(HMIN, HMAX);
  console.log(JSON.stringify({ HMIN, HMAX, n: rows.length, rows: rows.slice(0, 400) }, null, 1));
  process.exit(0);
}
if (process.argv[4] === 'witdump') { // dump witness set (r1 & accept & kxPrim & canonical & CaseA)
  const L = censusM(HMIN, HMAX, true);
  const witRows = L.r1rows.filter(r => r.accept && r.kxPrim).map(r => [r.h, r.m, r.t, r.b]);
  console.log(JSON.stringify({ HMIN, HMAX, n: witRows.length, rows: witRows }));
  process.exit(0);
}
const out = { HMIN, HMAX };

// L1
const L1 = censusDiv(HMIN, HMAX);
const P1 = L1.rows.filter(r => true);                 // scan population (d1>0, b>t>=1)
const P2 = L1.rows.filter(r => r.tGtH);               // canonical (b>t>h)
out.L1 = {
  checked: L1.checked,
  P1: P1.length, P2: P2.length,
  P1_minus_P2: P1.length - P2.length, // rows with t <= h (in scan population, outside canonical)
  primR2_P1: 0, primR2_P2: 0,
  mIsH2_P1: 0, mIsH2FamOk_P1: 0, mIsH2_P2: 0,
  gcdTbH_ge_h_P1: 0, gcdTbH_eq_h_P1: 0,
};
for (const r of P1) {
  const tb = r.t * r.b;
  const kx = (tb + r.h * r.h) % (2 * r.h);
  const prim = kx !== 0 && gcd(kx, 2 * r.h) === 1;
  if (prim) out.L1.primR2_P1++;
  const g = gcd(tb, r.h);
  if (g >= r.h) { out.L1.gcdTbH_ge_h_P1++; if (g === r.h) out.L1.gcdTbH_eq_h_P1++; }
  if (r.m === r.h * r.h) {
    out.L1.mIsH2_P1++;
    if ((r.t - r.h) * (r.b - r.h) === r.h * r.h && tb === r.h * (r.t + r.b)) out.L1.mIsH2FamOk_P1++;
  }
}
for (const r of P2) {
  const tb = r.t * r.b;
  const kx = (tb + r.h * r.h) % (2 * r.h);
  if (kx !== 0 && gcd(kx, 2 * r.h) === 1) out.L1.primR2_P2++;
  if (r.m === r.h * r.h) out.L1.mIsH2_P2++;
}

// L2: exact-bound sigma scan == P1?
const L2 = censusSigmaExact(HMIN, HMAX);
const key = (r) => `${r.h}|${r.sig}|${r.t}|${r.b}`;
const setP1 = new Set(P1.map(key));
const setL2 = new Set(L2.map(key));
let l2miss = 0, l2extra = 0;
for (const k of setP1) if (!setL2.has(k)) l2miss++;
for (const k of setL2) if (!setP1.has(k)) l2extra++;
out.L2 = { n: L2.length, setEqualP1: l2miss === 0 && l2extra === 0 && L2.length === P1.length, l2miss, l2extra };

// Pneg
const Pneg = censusNeg(HMIN, HMAX);
out.Pneg = { n: Pneg.length, rows: Pneg.slice(0, 20) };

// GCD-REFINE check: for every root-2-integral solution (P1 + Pneg),
// h | sigma*gcd(tb,h)  (equivalently h/gcd(tb,h) | sigma; m is a multiple of h^2/d)
let gcdRefineOk = 0, gcdRefineBad = [];
for (const r of [...P1, ...Pneg]) {
  const d = gcd(r.t * r.b, r.h);
  if ((r.sig * d) % r.h !== 0) gcdRefineBad.push({ h: r.h, sig: r.sig, t: r.t, b: r.b, d });
  else gcdRefineOk++;
}
out.GCDREFINE = { checked: P1.length + Pneg.length, ok: gcdRefineOk, bad: gcdRefineBad.slice(0, 5) };

// L3: canonical m-scan == P2? (r2 side)  + r1 collection
const L3 = censusM(HMIN, HMAX, true);
const setP2 = new Set(P2.map(key));
const setL3 = new Set(L3.r2rows.map(key));
let l3miss = 0, l3extra = 0;
for (const k of setP2) if (!setL3.has(k)) l3miss++;
for (const k of setL3) if (!setP2.has(k)) l3extra++;
out.L3 = { nSys: L3.nSys, nInt: L3.nInt, acceptAutoViol: L3.acceptAutoViol, y3posViol: L3.y3posViol, r2: L3.r2rows.length, setEqualP2: l3miss === 0 && l3extra === 0 && L3.r2rows.length === P2.length, l3miss, l3extra, r1: L3.r1rows.length };

// L5: M-H2-COUNT formula vs census (h even in range)
const mh2 = [];
let mh2census = 0, mh2formula = 0, mh2ok = true;
for (let h = HMIN; h <= HMAX; h++) {
  const cens = P2.filter(r => r.h === h && r.m === h * h).length; // sigma=h forces t>h, so P2==P1 here
  const form = h % 2 === 0 ? (divisorCount((h / 2) * (h / 2)) - 1) / 2 : 0;
  if (h % 2 === 0) { mh2.push({ h, cens, form, ok: cens === form }); if (cens !== form) mh2ok = false; mh2census += cens; mh2formula += form; }
}
out.L5 = { mh2ok, mh2census, mh2formula, perH: mh2 };

// L5b: formula self-consistency + direct family verification, h even 2..1000
let famOk = true, famTotal = 0, famBad = [];
for (let h = 2; h <= 1000; h += 2) {
  const q = (h / 2) * (h / 2);
  // method 1: divisor count formula
  const f1 = (divisorCount(q) - 1) / 2;
  // method 2: direct enumeration of u' | q with u' < h/2, verify each family member
  let cnt = 0;
  for (const up of divisors(q)) {
    if (up >= h / 2) continue;
    const vp = q / up;
    const t = h + 2 * up, b = h + 2 * vp;
    // verify family + MN + integrality directly (BigInt)
    const B = (x) => BigInt(x);
    const m = B(h * h), tb = B(t) * B(b), n = 2n * tb;
    if ((B(t - h) * B(b - h)) !== B(h * h)) { famOk = false; famBad.push({ h, up, kind: 'uv' }); }
    if (tb !== B(h) * B(t + b)) { famOk = false; famBad.push({ h, up, kind: 'tb' }); }
    if (m + n !== B(t + h) * B(b + h) || m * n !== 2n * B(h * h) * tb) { famOk = false; famBad.push({ h, up, kind: 'mn' }); }
    if ((tb + B(h * h) - m) % B(2 * h) !== 0n) { famOk = false; famBad.push({ h, up, kind: 'r1' }); }
    if ((m - B(h) * B(t + b)) % B(2 * h) !== 0n) { famOk = false; famBad.push({ h, up, kind: 'r2' }); }
    const kx = Number((tb + B(h * h)) % B(2 * h));
    if (kx !== 0) { famOk = false; famBad.push({ h, up, kind: 'kx' }); }
    if (gcd(t * b, h) !== h) { famOk = false; famBad.push({ h, up, kind: 'gcd' }); }
    cnt++;
  }
  if (cnt !== f1) { famOk = false; famBad.push({ h, kind: 'count', cnt, f1 }); }
  famTotal += cnt;
}
out.L5b = { hMax: 1000, famOk, famTotal, famBad: famBad.slice(0, 10) };

// L6: scaling structure on P2 (root-2 side)
const scaleR2 = { n: 0, gGe2: 0, g1: 0, descentOk: 0, coreR2int: 0, coreR2not: 0, coreParityOk: 0, coreParityBad: 0, ascentPrimOk: 0, gDist: {} };
for (const r of P2) {
  scaleR2.n++;
  const g = gcd(gcd(r.t, r.b), r.h);
  scaleR2.gDist[g] = (scaleR2.gDist[g] || 0) + 1;
  if (g === 1) { scaleR2.g1++; continue; }
  scaleR2.gGe2++;
  const B = (x) => BigInt(x);
  const m = B(r.m), n = B(r.n), t = B(r.t), b = B(r.b), h = B(r.h), G = B(g);
  if (m % (G * G) !== 0n || n % (G * G) !== 0n) throw new Error('descent divisibility fail ' + JSON.stringify(r));
  const mc = m / (G * G), nc = n / (G * G), tc = t / G, bc = b / G, hc = h / G;
  if (mc + nc !== (tc + hc) * (bc + hc) || mc * nc !== 2n * hc * hc * tc * bc) throw new Error('core MN fail');
  scaleR2.descentOk++;
  const X2 = mc - hc * (tc + bc);
  if (X2 % (2n * hc) === 0n) scaleR2.coreR2int++; else scaleR2.coreR2not++;
  if ((bc - tc) % 2n === 0n) scaleR2.coreParityOk++; else scaleR2.coreParityBad++;
  const kx = (r.t * r.b + r.h * r.h) % (2 * r.h);
  if (kx % g !== 0) throw new Error('ascent-prim fail ' + JSON.stringify(r));
  scaleR2.ascentPrimOk++;
}

// L6b: scaling structure on root-1-integral canonical census (r1rows)
const scaleR1 = { n: L3.r1rows.length, gGe2: 0, g1: 0, coreR1int: 0, coreR1not: 0, coreParityOk: 0, coreParityBad: 0, exCoreNotInt: [], exCoreInt: [] };
for (const r of L3.r1rows) {
  const g = gcd(gcd(r.t, r.b), r.h);
  if (g === 1) { scaleR1.g1++; continue; }
  scaleR1.gGe2++;
  const B = (x) => BigInt(x);
  // n = U - m
  const m = B(r.m), t = B(r.t), b = B(r.b), h = B(r.h), G = B(g);
  const n = (t + h) * (b + h) - m;
  const mc = m / (G * G), nc = n / (G * G), tc = t / G, bc = b / G, hc = h / G;
  const X1 = tc * bc + hc * hc - mc;
  const coreInt = X1 % (2n * hc) === 0n;
  if (coreInt) scaleR1.coreR1int++; else {
    scaleR1.coreR1not++;
    if (scaleR1.exCoreNotInt.length < 8) scaleR1.exCoreNotInt.push({ h: r.h, m: r.m, t: r.t, b: r.b, g });
  }
  if ((bc - tc) % 2n === 0n) scaleR1.coreParityOk++; else scaleR1.coreParityBad++;
  if (coreInt && scaleR1.exCoreInt.length < 8) scaleR1.exCoreInt.push({ h: r.h, m: r.m, t: r.t, b: r.b, g });
}
out.L6 = { scaleR2, scaleR1 };

// L7: witness-side structure (root-1 integral, canonical, Case A):
//     witness-like = accept (A3 < A2); witness proper = accept && kxPrim.
//     Q(OQ2): is every kx-imprimitive witness-like solution a g-scaling of a
//     witness (integral core)?  Classify by core root-1 integrality.
const wit = { r1: L3.r1rows.length, accept: 0, witness: 0, imprWitness: 0, mDivWitness: 0,
  imprWitness_g1: 0, imprWitness_gGe2: 0, imprWitness_coreInt: 0, imprWitness_coreNotInt: 0, imprWitness_corePrim: 0, imprWitness_coreImpr: 0,
  imprWitness_corePrimParityOk: 0, imprWitness_corePrimParityBad: 0,
  exImprCoreNotInt: [], exImprCoreInt: [], exImprG1: [] };
for (const r of L3.r1rows) {
  if (!r.accept) continue;
  wit.accept++;
  if (r.kxPrim) { wit.witness++; if (r.mDiv) wit.mDivWitness++; continue; }
  wit.imprWitness++;
  const g = gcd(gcd(r.t, r.b), r.h);
  if (g === 1) { wit.imprWitness_g1++; if (wit.exImprG1.length < 8) wit.exImprG1.push({ h: r.h, m: r.m, t: r.t, b: r.b, kx: r.kx }); continue; }
  wit.imprWitness_gGe2++;
  const B = (x) => BigInt(x);
  const m = B(r.m), t = B(r.t), b = B(r.b), h = B(r.h), G = B(g);
  const n = (t + h) * (b + h) - m;
  const mc = m / (G * G), tc = t / G, bc = b / G, hc = h / G;
  const X1 = tc * bc + hc * hc - mc;
  const coreInt = X1 % (2n * hc) === 0n;
  if (coreInt) {
    wit.imprWitness_coreInt++;
    // is the core itself kx-primitive? (then this row is a true scaling of a primitive witness)
    const tc = r.t / g, bc = r.b / g, hc = r.h / g, mc = r.m / (g * g);
    const kxC = (tc * bc + hc * hc) % (2 * hc);
    if (kxC !== 0 && gcd(kxC, 2 * hc) === 1) {
      wit.imprWitness_corePrim++;
      // strict "constant multiple of a primitive witness" also needs the core
      // to be canonical (t' = b' mod 2); cross-tab it.
      if ((bc - tc) % 2 === 0) wit.imprWitness_corePrimParityOk++; else wit.imprWitness_corePrimParityBad++;
    } else wit.imprWitness_coreImpr++;
    if (wit.exImprCoreInt.length < 6) wit.exImprCoreInt.push({ h: r.h, m: r.m, t: r.t, b: r.b, g, coreKxPrim: kxC !== 0 && gcd(kxC, 2 * hc) === 1 });
  } else { wit.imprWitness_coreNotInt++; if (wit.exImprCoreNotInt.length < 6) wit.exImprCoreNotInt.push({ h: r.h, m: r.m, t: r.t, b: r.b, g }); }
}
out.L7 = wit;

// L8a: root-2-only counts (r2 integral, r1 not) under P1 and P2 populations
let r2onlyP1 = 0, r2onlyP2 = 0, bothP2 = 0;
for (const r of P1) {
  const r1 = ((r.t - r.h) * (r.b - r.h)) % (2 * r.h) === 0;
  if (!r1) { r2onlyP1++; if (r.tGtH) r2onlyP2++; } else if (r.tGtH) bothP2++;
}
out.L8a = { r2onlyP1, r2onlyP2, bothP2, r2onlyP1_scan3_expect_618: 618 };

// L8: gcd(tb,h) exact distribution on P2
const gcdDist = { eqH: 0, ltH: 0, ex: [] };
for (const r of P2) {
  const g = gcd(r.t * r.b, r.h);
  if (g === r.h) gcdDist.eqH++; else { gcdDist.ltH++; if (gcdDist.ex.length < 10) gcdDist.ex.push({ h: r.h, sig: r.sig, t: r.t, b: r.b, g }); }
}
out.L8 = gcdDist;

console.log(JSON.stringify(out, null, 1));
