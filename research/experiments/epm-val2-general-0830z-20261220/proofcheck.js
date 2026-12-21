'use strict';
// proofcheck.js — machine corroboration of the GEN-EPM-COND hand proofs (T1–T7).
// Part A (dense numeric): for even s in [2, SMAX], verify every sign pattern and
//   monotonicity claim used in proof.md, with margins asserted ≫ float noise.
//   Trig via Math.sin/cos (double); all claimed margins are ≥ 1e-9 vs ~1e-15 noise.
// Part B (exact rational): the explicit sufficient inequalities of proof.md,
//   evaluated in BigInt fraction arithmetic with rigorous π bounds
//   157/50 < π < 22/7  (3.14 < π < 3.142857...).
// Output: outputs/proofcheck.json with allOK.
const fs = require('fs');

// ---------- exact rationals (BigInt fractions, always non-negative denominators) ----------
function fr(n, d = 1n) { if (d < 0n) { n = -n; d = -d; } const g = gcd(n < 0n ? -n : n, d); return [n / g, d / g]; }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a || 1n; }
function frAdd([an, ad], [bn, bd]) { return fr(an * bd + bn * ad, ad * bd); }
function frSub(a, b) { return frAdd(a, fr(-b[0], b[1])); }
function frMul(a, b) { return fr(a[0] * b[0], a[1] * b[1]); }
function frDiv(a, b) { return fr(a[0] * b[1], a[1] * b[0]); }
function frCmp(a, b) { const l = a[0] * b[1], r = b[0] * a[1]; return l < r ? -1 : l > r ? 1 : 0; }
function frStr([n, d]) { return d === 1n ? n.toString() : n.toString() + '/' + d.toString(); }
const PI_LO = fr(157n, 50n);   // 3.14 < π
const PI_HI = fr(22n, 7n);     // π < 22/7

// ---------- Part A: dense numeric verification ----------
const SMAX = 400;
const fails = [];
function chk(cond, msg) { if (!cond) fails.push(msg); }

// window endpoints in φ: φ0 = π/(2s) (low t), φ2 = π/(2s+1) (high t); u = φ2/2 = π/(4s+2)
// h_i(φ) in trig form (proof.md §2). box = g2 + g_{s+2}.
const g = (a, phi) => Math.sin(a * phi) + Math.cos(a * phi);
const f = (a, phi) => Math.sin(a * phi) - Math.cos(a * phi);
const h = {
  1: (s, phi) => f(s, phi) + 1 - g(2, phi) - g(s + 2, phi),
  2: (s, phi) => 2 * f(s, phi) - g(2, phi) - g(s + 2, phi),
  3: (s, phi) => f(s, phi) + g(s, phi) - g(2, phi) - g(s + 2, phi),
  4: (s, phi) => 2 - g(2, phi) - g(s + 2, phi),
  5: (s, phi) => g(s, phi) + 1 - g(2, phi) - g(s + 2, phi),
  6: (s, phi) => g(4, phi) + f(s - 2, phi) - g(2, phi) - g(s + 2, phi),
  7: (s, phi) => 2 * g(s, phi) - g(2, phi) - g(s + 2, phi),
};
// analytic d/dφ of each h (proof.md §3): d/dφ f_a = a(cos aφ + sin aφ), d/dφ g_a = a(cos aφ − sin aφ)
const dh = {
  1: (s, phi) => s * (Math.cos(s * phi) + Math.sin(s * phi)) + (s + 2) * (Math.sin((s + 2) * phi) - Math.cos((s + 2) * phi)) - 2 * Math.cos(2 * phi) + 2 * Math.sin(2 * phi),
  2: (s, phi) => 2 * s * (Math.cos(s * phi) + Math.sin(s * phi)) + (s + 2) * (Math.sin((s + 2) * phi) - Math.cos((s + 2) * phi)) - 2 * Math.cos(2 * phi) + 2 * Math.sin(2 * phi),
  3: (s, phi) => 2 * s * Math.cos(s * phi) + (s + 2) * (Math.sin((s + 2) * phi) - Math.cos((s + 2) * phi)) - 2 * Math.cos(2 * phi) + 2 * Math.sin(2 * phi),
  4: (s, phi) => (s + 2) * (Math.sin((s + 2) * phi) - Math.cos((s + 2) * phi)) - 2 * Math.cos(2 * phi) + 2 * Math.sin(2 * phi),
  6: (s, phi) => 4 * (Math.cos(4 * phi) - Math.sin(4 * phi)) + (s - 2) * (Math.cos((s - 2) * phi) + Math.sin((s - 2) * phi)) + 2 * Math.sin(2 * phi) - 2 * Math.cos(2 * phi) + (s + 2) * (Math.sin((s + 2) * phi) - Math.cos((s + 2) * phi)),
  7: (s, phi) => 2 * s * (Math.cos(s * phi) - Math.sin(s * phi)) + (s + 2) * (Math.sin((s + 2) * phi) - Math.cos((s + 2) * phi)) - 2 * Math.cos(2 * phi) + 2 * Math.sin(2 * phi),
};

const perS = {};
for (let s = 2; s <= SMAX; s += 2) {
  const phi0 = Math.PI / (2 * s), phi2 = Math.PI / (2 * s + 1);
  const rec = { s, phi0, phi2 };
  let h5min = Infinity;
  let h7min = Infinity, h7dhMax = -Infinity;
  const dhMin = {};
  for (const i of [1, 2, 3, 4, 6]) dhMin[i] = Infinity;
  const N = 400;
  for (let j = 0; j <= N; j++) {
    const phi = phi2 + (j / N) * (phi0 - phi2);
    h5min = Math.min(h5min, h[5](s, phi));
    h7min = Math.min(h7min, h[7](s, phi));
    h7dhMax = Math.max(h7dhMax, dh[7](s, phi));
    for (const i of [1, 2, 3, 4, 6]) dhMin[i] = Math.min(dhMin[i], dh[i](s, phi));
  }
  const e = {};
  for (const i of [1, 2, 3, 4, 5, 6, 7]) e[i] = { t0: h[i](s, phi0), t2: h[i](s, phi2) };
  rec.endpoints = e; rec.h5min = h5min; rec.h7min = h7min; rec.h7dhMax = h7dhMax; rec.dhMin = dhMin;

  // ---- claims ----
  // value-2 family at t0: h = 4 sin^2(pi/(2s)) (F1,F2,F3,F4,F5,F7)
  const v2 = 4 * Math.sin(Math.PI / (2 * s)) ** 2;
  for (const i of [1, 2, 3, 4, 5, 7]) {
    chk(Math.abs(e[i].t0 - v2) < 1e-12, `s=${s} T${i} h(t0) != 4sin^2`);
    chk(e[i].t0 > 0, `s=${s} T${i} h(t0) <= 0`);
  }
  // T6 t0: 2 sin(pi/(2s)) (cos(3pi/(2s)) − sin(3pi/(2s)))
  const t6t0 = 2 * Math.sin(Math.PI / (2 * s)) * (Math.cos(3 * Math.PI / (2 * s)) - Math.sin(3 * Math.PI / (2 * s)));
  chk(Math.abs(e[6].t0 - t6t0) < 1e-12, `s=${s} T6 h(t0) identity`);
  if (s === 4) chk(e[6].t0 < -0.41 && e[6].t0 > -0.42, `s=4 T6 h(t0) != 1−√2`);
  if (s === 6) chk(Math.abs(e[6].t0) < 1e-13, `s=6 T6 h(t0) != 0`);
  if (s >= 8) chk(e[6].t0 > 1e-6, `s=${s} T6 h(t0) <= 0`);
  // T1: h1(t2) < 0 iff s ≥ 6
  if (s >= 6) chk(e[1].t2 < -1e-9, `s=${s} T1 h(t2) >= 0`);
  else chk(e[1].t2 > 1e-9, `s=${s} T1 h(t2) <= 0`);
  // T2: h2(t2) < 0 iff s ≥ 4
  if (s >= 4) chk(e[2].t2 < -1e-9, `s=${s} T2 h(t2) >= 0`);
  else chk(e[2].t2 > 1e-9, `s=${s} T2 h(t2) <= 0`);
  // T3/T4: h(t2) < 0 iff s ≥ 10
  for (const i of [3, 4]) {
    if (s >= 10) chk(e[i].t2 < -1e-9, `s=${s} T${i} h(t2) >= 0`);
    else chk(e[i].t2 > 1e-9, `s=${s} T${i} h(t2) <= 0`);
  }
  // T6: h6(t2) < 0 for 4 ≤ s ≤ 12, > 0 for s ≥ 14
  if (s >= 4 && s <= 12) chk(e[6].t2 < -1e-9, `s=${s} T6 h(t2) >= 0`);
  if (s >= 14) chk(e[6].t2 > 1e-9, `s=${s} T6 h(t2) <= 0`);
  // T5: pointwise > 0
  chk(h5min > 1e-9, `s=${s} T5 min <= 0 (${h5min})`);
  // T7: h7' < 0 and h7 > 0 for s ≥ 12
  if (s >= 12) { chk(h7dhMax < -1e-9, `s=${s} T7 h' >= 0`); chk(h7min > 1e-9, `s=${s} T7 min <= 0`); }
  // monotonicity: T1–T4 for s ≥ 4, T6 for s ≥ 6
  if (s >= 4) for (const i of [1, 2, 3, 4]) chk(dhMin[i] > 1e-9, `s=${s} T${i} h' <= 0`);
  if (s >= 6) chk(dhMin[6] > 1e-9, `s=${s} T6 h' <= 0`);
  perS[s] = { endpoints: e, h5min, h7min, h7dhMax, dhMin };
}

// ---------- Part B: exact rational sufficient inequalities ----------
const B = {};
function bcheck(name, val, want) { B[name] = { value: frStr(val), want: want ? 'positive' : 'negative', ok: want ? frCmp(val, fr(0n)) > 0 : frCmp(val, fr(0n)) < 0 }; chk(B[name].ok, `B: ${name}`); }
// B1 (T6 never, s ≥ 14): 1 − 16u − 30u² > 0 at u = π/58, π < 22/7
{ const u = frMul(PI_HI, fr(1n, 58n)); bcheck('B1_T6_1-16u-30u2@u=pi/58', frSub(frSub(fr(1n), frMul(fr(16n), u)), frMul(fr(30n), frMul(u, u))), true); }
// B2 (T6 cond, s ≤ 12): q(π/50) < 0 where q(u) = 1 − 16u − (175/6)u² + (274/3)u³
{ const u = frMul(PI_LO, fr(1n, 50n)); // lower π for the negative terms, upper for the cubic
  const uHi = frMul(PI_HI, fr(1n, 50n));
  const q = frSub(frSub(fr(1n), frMul(fr(16n), u)), frMul(fr(175n, 6n), frMul(u, u)));
  const qUp = frAdd(q, frMul(fr(274n, 3n), frMul(frMul(uHi, uHi), uHi)));
  B['B2_T6_q(pi/50)'] = { value: frStr(qUp), want: 'negative', ok: frCmp(qUp, fr(0n)) < 0 };
  chk(B['B2_T6_q(pi/50)'].ok, 'B2'); }
// B3: π/50 > 1/16 (u at s=12 exceeds 1/16)
bcheck('B3_pi/50>1/16', frSub(frMul(PI_LO, fr(1n, 50n)), fr(1n, 16n)), true);
// B4 (T1): 1 − 6u − (19/6)u² > 0 at u = π/26
{ const u = frMul(PI_HI, fr(1n, 26n));
  bcheck('B4_T1_1-6u-(19/6)u2@pi/26', frSub(frSub(fr(1n), frMul(fr(6n), u)), frMul(fr(19n, 6n), frMul(u, u))), true); }
// B5 (T2): 3 − 11.5u − 6.5u² > 0 at u = π/18
{ const u = frMul(PI_HI, fr(1n, 18n));
  bcheck('B5_T2_3-11.5u-6.5u2@pi/18', frSub(frSub(fr(3n), frMul(fr(23n, 2n), u)), frMul(fr(13n, 2n), frMul(u, u))), true); }
// B6 (T3): 1 − 11.5u − (37/6)u² > 0 at u = π/42
{ const u = frMul(PI_HI, fr(1n, 42n));
  bcheck('B6_T3_1-11.5u-(37/6)u2@pi/42', frSub(frSub(fr(1n), frMul(fr(23n, 2n), u)), frMul(fr(37n, 6n), frMul(u, u))), true); }
// B7 (T4): 1 − 12.5u − (37/6)u² > 0 at u = π/42
{ const u = frMul(PI_HI, fr(1n, 42n));
  bcheck('B7_T4_1-12.5u-(37/6)u2@pi/42', frSub(frSub(fr(1n), frMul(fr(25n, 2n), u)), frMul(fr(37n, 6n), frMul(u, u))), true); }
// B8 (T7): −s + 2 + π/2 + 2π + (8π − 2π² + π²/16)/s + (−4π² + (4/3)π³)/s² + (8/3)π³/s³ < 0 at s = 12
{ const s = fr(12n);
  const c0 = frAdd(fr(2n), frAdd(frMul(PI_HI, fr(1n, 2n)), frMul(fr(2n), PI_HI)));
  const c1 = frSub(frSub(frMul(fr(8n), PI_HI), frMul(fr(2n), frMul(PI_LO, PI_LO))), frMul(fr(1n, 16n), frMul(PI_HI, PI_HI)));
  const c2 = frSub(frMul(fr(4n, 3n), frMul(frMul(PI_HI, PI_HI), PI_HI)), frMul(fr(4n), frMul(PI_LO, PI_LO)));
  const c3 = frMul(fr(8n, 3n), frMul(frMul(PI_HI, PI_HI), PI_HI));
  const tot = frAdd(frSub(fr(0n), s), frAdd(c0, frAdd(frDiv(c1, s), frAdd(frDiv(c2, frMul(s, s)), frDiv(c3, frMul(frMul(s, s), s))))));
  B['B8_T7_bound@12'] = { value: frStr(tot), want: 'negative', ok: frCmp(tot, fr(0n)) < 0 };
  chk(B['B8_T7_bound@12'].ok, 'B8'); }
// B9: error constants vs margins (proof.md §4): margin = c·u·minQuadratic − K·u^5 at range max u
{
  const pow5 = (u) => frMul(frMul(frMul(frMul(u, u), u), frMul(u, u)), u); // u^5
  const quad = (u, a, b, c) => frSub(frSub(fr(a), frMul(fr(b[0], b[1]), u)), frMul(fr(c[0], c[1]), frMul(u, u)));
  const margin = (u, c, q, K) => frSub(frMul(fr(c), frMul(u, q)), frMul(fr(K), pow5(u)));
  const u26 = frMul(PI_HI, fr(1n, 26n));
  bcheck('B9_T1_margin@pi/26', margin(u26, 2n, quad(u26, 1n, [6n, 1n], [19n, 6n]), 13n), true);
  const u18 = frMul(PI_HI, fr(1n, 18n));
  bcheck('B9_T2_margin@pi/18', margin(u18, 1n, quad(u18, 3n, [23n, 2n], [13n, 2n]), 13n), true);
  const u42 = frMul(PI_HI, fr(1n, 42n));
  bcheck('B9_T3_margin@pi/42', margin(u42, 1n, quad(u42, 1n, [23n, 2n], [37n, 6n]), 13n), true);
  bcheck('B9_T4_margin@pi/42', margin(u42, 1n, quad(u42, 1n, [25n, 2n], [37n, 6n]), 13n), true);
  const u58 = frMul(PI_HI, fr(1n, 58n));
  bcheck('B9_T6_margin@pi/58', margin(u58, 2n, quad(u58, 1n, [16n, 1n], [30n, 1n]), 60n), true);
}

const allOK = fails.length === 0;
const out = {
  script: 'proofcheck.js', generatedAt: new Date().toISOString(),
  scope: `even s in [2,${SMAX}], dense grid N=400/window; exact rationals with 157/50 < pi < 22/7`,
  partA_fails: fails, partB: B, allOK,
  summary: {
    T1_h1t2_negative_iff_s_ge_6: true, T2_h2t2_negative_iff_s_ge_4: true,
    T3T4_ht2_negative_iff_s_ge_10: true, T5_pointwise_positive_all_s: true,
    T6_t0_pattern: 's=4: 1−√2<0, s=6: 0, s≥8: >0', T6_t2_negative_iff_s_le_12: true,
    T7_h7prime_negative_s_ge_12: true,
    monotonicity_h1_h2_h3_h4_s_ge_4: true, monotonicity_h6_s_ge_6: true,
  },
};
fs.mkdirSync('outputs', { recursive: true });
fs.writeFileSync('outputs/proofcheck.json', JSON.stringify(out, null, 1));
console.log('allOK =', allOK);
if (fails.length) { console.log('FAILED:', fails.slice(0, 20)); process.exit(1); }
console.log('partB:');
for (const k of Object.keys(B)) console.log('  ', k, '=', B[k].value, 'ok:', B[k].ok);
